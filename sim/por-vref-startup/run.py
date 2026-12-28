#!/usr/bin/env python3
"""Startup and DC characterization of design/por_vref (issue #24), via `klt sim`.

    python3 sim/por-vref-startup/run.py generate     # testbench/ circuit bodies
    python3 sim/por-vref-startup/run.py submit OUT   # whole grid as one batch job
    python3 sim/por-vref-startup/run.py attach OUT JOB_ID  # collect it if submit was cut off
    python3 sim/por-vref-startup/run.py retry OUT   # rerun the units that aborted, next setting
    python3 sim/por-vref-startup/run.py resume ID OUT   # an archived record, to continue it
    python3 sim/por-vref-startup/run.py record OUT ID [PREVIOUS]  # append records/ID*

The grid is one `klt sim` deck-list request (one fleet launch for all units).
``submit`` waits for the fleet to admit the launch and then for the job; a
caller stopped inside that wait collects the same job with ``attach`` and the
id ``submit`` printed to stderr.
``submit`` and ``attach`` take ``--capacity on-demand``: the job then runs
outside the Spot vCPU budget, on capacity Spot cannot reclaim, at the fleet's
on-demand rates. Attach in the original job directory (OUT/retryN for a
retry) to reuse the submitted request, capacity and decks. To collect a
full-grid job in a fresh directory, use the original generator and capacity.
The initial transient decks carry the ``.options`` line of SOLVERS[0].
``retry`` reruns unfinished units at the next setting in OUT/retryN, and a
unit that has only a Q3 model-variant result; ``--compare
variant[:kind[:temperature]]`` adds units that already have a result, to
measure what the setting changes. The
record reads each unit from the first attempt that passed and reports any
Q3 self-heating overrides separately. ``--dry-run`` writes to OUT/preview and
uses no attempt. A retry that launched no job (NOT_LAUNCHED) is removed, so
the same setting runs next time. ``resume`` writes an archived record's own
reports back as run directories if their deck hashes match this generator.
Both ``resume`` and ``retry`` require the generator used for the earlier runs. With
``PREVIOUS`` (an earlier record ID), the record compares measurements at
matching points.
Characterization against proposed spec rows: no pass/fail limit is applied.
Standard library only; PVT sections come from sim/harness/corners.py.
"""

from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import TYPE_CHECKING

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "sim"))
from harness.corners import FAMILIES, resolve_corners  # noqa: E402

if TYPE_CHECKING:
    from record import Campaign

NETLIST = ROOT / "design" / "por_vref.spice"
BENCH = HERE / "testbench"
CORNER_SET = "spec"
TEMPS = [-40, 27, 125]
SUPPLIES = [1.08, 1.2, 1.32]

# The written-down criteria of the record.
ACTIVE_IC_A = 0.2e-6      # Q1 collector current that counts as "active"
TOLERANCE = 0.02          # fraction of the nominal reference voltage
VBE_FLOOR_V = 0.65        # npn13G2 model card validity floor
DC_TOP, DC_BOTTOM, DC_STEP = 1.32, 0.60, 0.005

#: Instances that make up the startup circuit (removed in the negative control).
STARTUP = ("XQ3", "XMSP1", "XMSP2", "XMSPD1", "XMSPD2", "XMSPD3", "XMSPD4",
           "XMSPD5", "XMSPD6", "XMSIP", "XMSIN", "XMSUSW")

VARIANTS = ("full", "nostartup", "disabled")
#: name -> (ramp time s, tran args, end time s)
RAMPS = {
    "slow100ms": (0.1, "100u 0.2 0 20u uic", 0.2),
    "fast10us": (10e-6, "10n 100u 0 50n uic", 100e-6),
}
#: attempt -> (transient ``.options`` line or None, Q3 simulated without self-heating,
#: largest transient step as a fraction of the bench's own).
#: Attempts 3 and 4 use backward Euler (`maxord=1`): with the trapezoidal rule the
#: engine stops with "Timestep too small" after its VBIC temperature limiter
#: receives NaN, at every step it retries, where a fast startup event begins.
SOLVERS = (("cshunt=1e-14", False, 1.0), (None, False, 1.0), (None, True, 1.0),
           ("cshunt=1e-14 maxord=1", False, 0.05),
           ("cshunt=1e-14 maxord=1", False, 0.025))
RAMP_END = (("vbe_q1_ramp", "v(xdut.na)"), ("ic1_ramp", "ic1"),
            ("vbe_q2_ramp", "v(xdut.ne)"), ("ic2_ramp", "ic2"))
FAMILY_LIBS = {"mos_lv": "cornerMOSlv.lib", "hbt": "cornerHBT.lib",
               "res": "cornerRES.lib", "cap": "cornerCAP.lib"}
#: `klt sim` error codes that mean no job was launched.
NOT_LAUNCHED = ("batch_no_capacity", "batch_concurrency_cap", "batch_capacity_invalid")
#: One simulator thread per deck worker. In the request, not in a deck, so
#: deck hashes do not depend on it (the brown-out bench pins the same line).
NGSPICE_INIT = ["set num_threads=1"]
Q1 = "@q.xdut.xq1.qnpn13g2[ic]"
Q2 = "@q.xdut.xq2.qnpn13g2[ic]"


def variant_netlist(variant: str, text: str, cold_q3: bool = False) -> str:
    """The DUT netlist of one variant, derived from the exported netlist."""
    lines = [ln for ln in text.splitlines() if not ln.startswith(("**", "*."))]
    if cold_q3:
        lines = [f"{ln} selft=0" if ln.split()[:1] == ["XQ3"] else ln for ln in lines]
    if variant == "nostartup":
        names = [ln.split()[0] for ln in lines if ln.strip()]
        missing = [n for n in STARTUP if n not in names]
        if missing:
            raise SystemExit(f"startup instance(s) not in netlist: {missing}")
        lines = [ln for ln in lines if not (ln.strip() and ln.split()[0] in STARTUP)]
    elif variant == "disabled":
        end = lines.index(".ends")
        lines.insert(end, "RDIS vg vdd 1")
    elif variant != "full":
        raise ValueError(variant)
    return "\n".join(lines) + "\n"


def body(variant: str, kind: str, cold_q3: bool = False, netlist: str | None = None) -> str:
    """The bench of one ``kind`` around the DUT ``variant``, rendered from ``netlist``,
    the exported netlist text (read here when absent)."""
    head = f"* por_vref {kind} bench, DUT variant '{variant}' (generated by run.py)\n"
    if kind == "dc":
        source = f"Vdd vdd 0 {DC_TOP}"
    else:
        tramp = RAMPS[kind][0]
        source = f".param vddf=1.2\nVdd vdd 0 PWL(0 0 {tramp:g} {{vddf}})"
    # `nbias` (issue #85) is the reference's bias output; this bench leaves it open.
    return (head + source + "\nXdut vdd 0 vref nbias por_vref\n"
            + variant_netlist(variant, NETLIST.read_text() if netlist is None else netlist,
                              cold_q3))


def netlist_text(raw: bytes) -> str:
    """The exported netlist's ``raw`` bytes as the decks carry them, decoded and
    newline-normalized exactly as ``NETLIST.read_text()`` returns the file."""
    return io.TextIOWrapper(io.BytesIO(raw), encoding=io.text_encoding(None)).read()


def hold_sample_time(kind: str) -> float:
    """Time in seconds for the transient measurements near the end of the hold."""
    return RAMPS[kind][2] * 0.999


def ramp_end_time(kind: str) -> float:
    """Time in seconds at which the rail reaches its final value."""
    return RAMPS[kind][0]


def spice_time(seconds: float) -> str:
    """Seconds as ngspice writes them below one millisecond (``20u``, ``2.5n``)."""
    for suffix, size in (("u", 1e-6), ("n", 1e-9)):
        if seconds >= size:
            return f"{seconds / size:g}{suffix}"
    return f"{seconds:g}"


def max_step(kind: str, attempt: int = 0) -> str:
    """The ``tran`` statement's largest step of one bench at one solver attempt."""
    tstep, tstop, tstart, tmax, uic = RAMPS[kind][1].split()
    return spice_time(float(tmax.rstrip("mun")) * {"u": 1e-6, "n": 1e-9, "m": 1e-3}[tmax[-1]]
                      * SOLVERS[attempt][2])


def tran_args(kind: str, attempt: int = 0) -> str:
    """The ``tran`` statement's arguments of one bench at one solver attempt."""
    tstep, tstop, tstart, _, uic = RAMPS[kind][1].split()
    return f"{tstep} {tstop} {tstart} {max_step(kind, attempt)} {uic}"


def measurements(variant: str, kind: str) -> list[str]:
    """ngspice control-block commands that produce one unit's numbers."""
    cmds = [f"let ic1 = {Q1}", f"let ic2 = {Q2}"]
    if kind == "dc":
        for v in (0.92, 1.08, 1.2, 1.32):
            cmds.append(f"meas dc vref_{round(v * 100)} FIND v(vref) AT={v}")
        nom = round((DC_TOP - 1.2) / DC_STEP)
        cmds += ["meas dc idd_120 FIND i(vdd) AT=1.2", "meas dc ic1_120 FIND ic1 AT=1.2",
                 # Highest swept supply that is out of tolerance (0 when none is).
                 f"let vdd_out_max = vecmax(v(vdd) * (abs(v(vref) / v(vref)[{nom}] - 1) "
                 f"gt {TOLERANCE}))",
                 "print vdd_out_max"]
        return cmds
    at = f"{hold_sample_time(kind):g}"
    for name, vec in (("vref_end", "v(vref)"), ("vbe_q1", "v(xdut.na)"),
                      ("vbe_q2", "v(xdut.ne)"), ("ic1_end", "ic1"), ("ic2_end", "ic2"),
                      ("idd_end", "i(vdd)"), ("vg_end", "v(xdut.vg)")):
        cmds.append(f"meas tran {name} FIND {vec} AT={at}")
    for name, vec in RAMP_END:
        cmds.append(f"meas tran {name} FIND {vec} AT={ramp_end_time(kind):g}")
    cmds += ["meas tran vref_peak MAX v(vref)", "meas tran ic1_peak MAX ic1"]
    if variant == "full":
        cmds.append(f"meas tran t_active WHEN ic1={ACTIVE_IC_A:g} RISE=1")
    return cmds


def deck(variant: str, kind: str, corner, temp: int, vdd: float | None, attempt: int = 0,
         netlist: str | None = None) -> str:
    """One complete ngspice deck; PDK paths resolve on the executing host.
    ``netlist`` is the exported netlist text the DUT is rendered from."""
    pdk = "$PDK_ROOT/ihp-sg13g2/libs.tech/ngspice"
    options, cold_q3, _ = SOLVERS[attempt]
    sections = dict(zip(FAMILIES, corner.sections))
    lines = [f"* por_vref {variant} {kind} {corner.name} {temp}C"]
    lines += [f".lib {pdk}/models/{lib} {sections[fam]}" for fam, lib in FAMILY_LIBS.items()]
    lines.append(f".temp {temp}")
    if kind != "dc" and options:
        lines.append(f".options {options}")
    circuit = body(variant, kind, cold_q3, netlist)
    if vdd is not None:
        circuit = circuit.replace(".param vddf=1.2\n", f".param vddf={vdd}\n")
    lines.append(circuit.rstrip("\n"))
    lines += [".control", "set numdgt=10", "set measureprec=10"]
    lines += [f"pre_osdi {pdk}/osdi/{n}.osdi" for n in ("psp103", "psp103_nqs", "r3_cmc")]
    lines.append(f"save v(vdd) v(vref) v(xdut.na) v(xdut.ne) v(xdut.vg) i(vdd) {Q1} {Q2}")
    if kind == "dc":
        lines.append(f"dc Vdd {DC_TOP} {DC_BOTTOM} -{DC_STEP}")
    else:
        lines.append(f"tran {tran_args(kind, attempt)}")
    lines += measurements(variant, kind) + [".endc", ".end", ""]
    return "\n".join(lines)


def plan() -> list[tuple[str, str]]:
    return [(v, k) for v in VARIANTS for k in RAMPS] + [("full", "dc")]


def units():
    """(unit id, variant, kind, corner, temperature, final supply or None)."""
    for variant, kind in plan():
        for corner in resolve_corners([CORNER_SET]):
            for temp in TEMPS:
                for vdd in ([None] if kind == "dc" else SUPPLIES):
                    tail = "" if vdd is None else f"_{round(vdd * 100)}"
                    uid = f"{variant}_{kind}_{corner.name}_{str(temp).replace('-', 'm')}{tail}"
                    yield uid, variant, kind, corner, temp, vdd


def generated() -> dict[str, str]:
    """File name -> content of everything under testbench/."""
    netlist = NETLIST.read_text()
    return {f"{v}_{k}.spice": body(v, k, netlist=netlist) for v, k in plan()}


def write_campaign(out: Path, capacity: str = "spot", attempt: int = 0,
                   only: set[str] | None = None, netlist: str | None = None) -> Path:
    """Write the unit decks and the one deck-list request into ``out``.

    Every deck is rendered from one read of the exported netlist, so a request
    holds one revision of the design. ``capacity`` is the purchase model the
    fleet is asked for. The default writes no ``batch`` key, which the fleet
    reads as Spot. ``only`` limits the request to those unit ids. The request
    pins one simulator thread per deck worker (``options.ngspice_init``).
    """
    (out / "decks").mkdir(parents=True, exist_ok=True)
    if netlist is None:
        netlist = NETLIST.read_text()
    entries = []
    for uid, variant, kind, corner, temp, vdd in units():
        if only is not None and uid not in only:
            continue
        (out / "decks" / f"{uid}.spice").write_text(
            deck(variant, kind, corner, temp, vdd, attempt, netlist))
        entries.append({"id": uid, "deck": f"decks/{uid}.spice", "timeout_s": 300})
    spec = {"models": {"pdk": "ihp-sg13g2"}, "decks": entries,
            "options": {"ngspice_init": NGSPICE_INIT}}
    if capacity != "spot":
        spec["batch"] = {"capacity": capacity}
    request = out / "request.json"
    request.write_text(json.dumps(spec, indent=1) + "\n")
    return request


def capacity_of(args: list[str]) -> tuple[str, list[str]]:
    """(--capacity VALUE) and the arguments left for `klt sim`."""
    args = list(args)
    if "--capacity" not in args:
        return "spot", args
    at = args.index("--capacity")
    value = args[at + 1:at + 2]
    if value not in (["on-demand"], ["spot"]):
        raise SystemExit("--capacity takes `spot` or `on-demand`")
    del args[at:at + 2]
    return value[0], args


def klt_sim(request: Path, args: list[str]) -> int:
    out = request.parent
    cmd = ["klt", "sim", str(request), "--backend", "batch", *args,
           "-o", str(out / "artifacts"), "--report-out", str(out / "report.json"),
           "--format", "json"]
    with open(out / "stdout.json", "w") as fh:
        return subprocess.run(cmd, stdout=fh, check=False).returncode


def submit(out: Path, extra: list[str], capacity: str = "spot", attempt: int = 0,
           only: set[str] | None = None, netlist: str | None = None) -> int:
    """Launch one attempt and wait for it. The job id is printed at launch.
    A dry run goes to ``out``/preview, outside the executed attempts."""
    if is_dry_run(extra):
        out = out / "preview"
    request = write_campaign(out, capacity, attempt, only, netlist)
    wait = os.environ.get("KLT_BATCH_CAPACITY_WAIT_S", "600")
    return klt_sim(request, ["--wait-for-capacity", wait, *extra])


def is_dry_run(args: list[str]) -> bool:
    """Whether `klt sim` reads one of ``args`` as ``--dry-run``."""
    return any(a.startswith("--dr") and "--dry-run".startswith(a) for a in args)


def launched_nothing(directory: Path) -> bool:
    """Whether `klt sim` confirmed that the run in ``directory`` has no job."""
    if (directory / "report.json").exists():
        return False
    try:
        code = json.loads((directory / "stdout.json").read_text())["error"]["code"]
    except (OSError, ValueError, KeyError, TypeError):
        return False
    return code in NOT_LAUNCHED


def campaign_runs(out: Path) -> list[Path]:
    """The campaign directory and its retries, in attempt order."""
    retries = sorted((p for p in out.glob("retry*") if p.is_dir() and p.name.removeprefix("retry").isdigit()),
                     key=lambda p: int(p.name.removeprefix("retry")))
    runs = [out, *retries]
    for attempt, directory in enumerate(runs):
        if attempt and directory.name != f"retry{attempt}":
            raise SystemExit(f"expected retry{attempt} before {directory.name}")
        if not (directory / "report.json").is_file():
            raise SystemExit(f"Missing {directory}/report.json. Collect the job with "
                             f"run.py attach {directory} JOB_ID. If `klt sim` reported "
                             "that no job was launched, delete that directory.")
    return runs


def compare_ids(spec: str) -> set[str]:
    """Ids of the units a ``--compare`` selection names, ``variant[:kind[:temperature]]``."""
    fields = spec.split(":")
    if len(fields) > 3 or (len(fields) == 3 and not fields[2].lstrip("-").isdigit()):
        raise SystemExit(f"--compare takes variant[:kind[:temperature]], not {spec!r}")
    kind = fields[1] if len(fields) > 1 else None
    temperature = int(fields[2]) if len(fields) == 3 else None
    return {uid for uid, variant, bench, _, temp, _ in units()
            if variant == fields[0] and kind in (None, bench) and temperature in (None, temp)}


def compare_of(args: list[str]) -> tuple[set[str], list[str]]:
    """(units named by --compare) and the arguments left for `klt sim`."""
    args = list(args)
    ids: set[str] = set()
    while "--compare" in args:
        at = args.index("--compare")
        ids |= compare_ids(args[at + 1])
        del args[at:at + 2]
    return ids, args


def pending_ids(campaign: Campaign) -> set[str]:
    """Ids of the units of ``campaign`` that have no schematic-model result: not
    passing at the last attempt, or measured only as a Q3 model variant. Read from
    the last attempt's report, not ``campaign.unfinished``, which keeps the first
    pass of a unit that failed when run again and the last failure of a unit the
    last attempt did not run."""
    last = campaign.runs[-1][1]["units"]
    return {unit["id"] for unit in last if unit.get("status") != "pass"} | campaign.model_variants


def retry(out: Path, extra: list[str], capacity: str = "spot", compare: set[str] = frozenset()) -> int:
    """Rerun at the next setting every unit of the campaign under ``out`` that has
    no schematic-model result, and the units of ``compare``, which have one."""
    from record import Campaign
    campaign = Campaign.of_run(out)
    netlist = NETLIST.read_text()
    campaign.verify_decks(netlist)
    pending = pending_ids(campaign)
    if not pending and not compare:
        print("All units passed. Nothing to compare. No retry needed.")
        return 0
    only = pending | set(compare)
    attempt = len(campaign.runs)
    if attempt >= len(SOLVERS):
        raise SystemExit(f"solver ladder exhausted after {len(SOLVERS)} attempts")
    if is_dry_run(extra):
        return submit(out, extra, capacity, attempt, only, netlist)
    directory = out / f"retry{attempt}"
    directory.mkdir()  # Reserve the attempt before writing its request.
    status = submit(directory, extra, capacity, attempt, only, netlist)
    if launched_nothing(directory):
        print((directory / "stdout.json").read_text(), file=sys.stderr)
        shutil.rmtree(directory)
        print(f"No job was launched; attempt {attempt} is still available.", file=sys.stderr)
    return status


def attach(out: Path, job_id: str, extra: list[str], capacity: str = "spot") -> int:
    """Collect a job using the request and decks saved when it was launched."""
    if is_dry_run(extra):
        raise SystemExit("attach takes no --dry-run: it would replace the collected report")
    request = out / "request.json"
    if not request.is_file():
        retry_dir = out.name.startswith("retry") and out.name.removeprefix("retry").isdigit()
        if retry_dir or (out / "decks").exists():
            raise SystemExit(f"Missing saved request {request}. Attach in the original job directory.")
        request = write_campaign(out, capacity)
    return klt_sim(request, ["--attach", job_id, *extra])


def resume(record_id: str, out: Path) -> None:
    """Write the archived campaign ``record_id`` under ``out`` as run directories,
    so that ``retry`` continues it at the next setting."""
    from record import Campaign
    if out.exists() and any(out.iterdir()):
        raise SystemExit(f"{out} is not empty; resume needs a fresh directory")
    archived = Campaign.of_record(record_id)
    archived.verify_decks(NETLIST.read_text())
    (out / "resumed-from").parent.mkdir(parents=True, exist_ok=True)
    (out / "resumed-from").write_text(record_id + "\n")
    for attempt, raw in sorted(archived.report_bytes.items()):
        directory = out if attempt == 0 else out / f"retry{attempt}"
        (directory / "decks").mkdir(parents=True)
        (directory / "report.json").write_bytes(raw)
        for entry in json.loads(raw)["units"]:
            uid = entry["id"]
            selected = archived.attempts.get(uid) == attempt
            # The bundle keeps each unit's stdout and stderr for the attempt it is read from.
            stdout = archived.streams.get(uid, "") if selected else ""
            stderr = (archived.errors.get(uid, "") if selected else "") \
                or archived.failures.get(uid, {}).get(attempt, (None, ""))[1]
            artifact = directory / "artifacts" / uid
            artifact.mkdir(parents=True)
            (artifact / "stdout.bin").write_text(stdout)
            (artifact / "stderr.bin").write_text(stderr)
    print(f"{record_id} written to {out} for continuation at attempt {len(archived.runs)}")


def main(argv: list[str]) -> int:
    if argv[:1] == ["generate"]:
        BENCH.mkdir(exist_ok=True)
        for name, text in generated().items():
            (BENCH / name).write_text(text)
        return 0
    if argv[:1] == ["submit"] and len(argv) >= 2:
        capacity, extra = capacity_of(argv[2:])
        return submit(Path(argv[1]).resolve(), extra, capacity)
    if argv[:1] == ["attach"] and len(argv) >= 3:
        capacity, extra = capacity_of(argv[3:])
        return attach(Path(argv[1]).resolve(), argv[2], extra, capacity)
    if argv[:1] == ["retry"] and len(argv) >= 2:
        compare, rest = compare_of(argv[2:])
        capacity, extra = capacity_of(rest)
        return retry(Path(argv[1]).resolve(), extra, capacity, compare)
    if argv[:1] == ["resume"] and len(argv) == 3:
        resume(argv[1], Path(argv[2]).resolve())
        return 0
    if argv[:1] == ["record"] and len(argv) in (3, 4):
        from record import write_record
        write_record(Path(argv[1]).resolve(), argv[2], argv[3] if len(argv) == 4 else None)
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
