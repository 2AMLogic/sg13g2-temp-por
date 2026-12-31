"""Turn the `klt sim` reports of one campaign into an append-only record.

Writes records/<ID>.md plus reports, stdout and selected decks under records/<ID>
and refuses to overwrite either. A unit with a missing value stays visible as
"not run" or "failed"; nothing here grades a result against a ratified bound.
"""

from __future__ import annotations

import functools
import gzip
import hashlib
import json
import re
from pathlib import Path

import breakdown
import run
from harness.measurements import read_measurements

HERE = Path(__file__).resolve().parent
SETTLE_BAND_K = 0.3          # sequence mean within this of the final value
LOOP_CLOSED_V = 5e-3         # |V(a) - V(b)| that counts as a closed loop
HEADROOM_V = 0.10
SLOPE_MIN = 1.0e-3
FIRST_RECORD = "2026-12-25-tt-local"   # the first cut's recorded tt values
RATIO = 11.0                            # R2 / R1, the PTAT gain
GAIN_RESIDUAL_MAX = 0.2   # |ab| with the boost over |ab| without it, to count
IQ_BUDGET_A = 10e-6                     # proposed row 6 (whole macro)
IQ_OTHER_A = (("reset path, released, ideal reference", 6.35e-6),
              ("oscillator and phase divider, budget only", 1.0e-6))
MIM_F_PER_M2 = 1.5e-15 * 1e12           # spec row 7: 1.5 fF/um2
DECK_MISMATCH = "simulated deck differs from the current one"
NO_DECK_HASH = "no deck hash recorded"
UNSUCCESSFUL = "no stdout hash, and the runner does not report a successful run"
WRONG_TITLE = "the transcript does not uniquely identify this circuit"
UNBOUND = "no stdout hash, and the deck's title does not identify its revision"

parse = functools.partial(read_measurements, prefix="m_")


def first_cut_tt() -> dict:
    """{uid: values} of the first cut's recorded tt units (fast10us)."""
    path = HERE / "records" / FIRST_RECORD / "stdout.json.gz"
    streams = json.loads(gzip.decompress(path.read_bytes()))
    out = {}
    for u in run.units():
        if u.corner == "tt" and u.group in run.WAVES + ("controls",):
            text = streams.get(u.uid, "")
            if text and completed(text, u):
                out[u] = parse(text)
    return out


def aborted(text: str, diagnostics: str = "") -> str:
    """The solver's reason a transient stopped early, or "not run"."""
    for source in (text, diagnostics):
        match = re.search(r"(?:timestep too small|Timestep too small); time = (\S+), "
                          r"timestep = \S+: (trouble with [^\n]*)", source)
        if match:
            return f"timestep too small at {float(match.group(1)):.3g} s, {match.group(2).strip()}"
    match = re.search(r"^(?:Error|\*\*.*(?:rror|NaN))[^\n]*", text, re.M)
    if match:
        return match.group(0).strip()
    return "stopped without a message" if text else "not run"


def attempt_dir(out_dir: Path, attempt: int) -> Path:
    return out_dir / f"retry{attempt}" if attempt else out_dir


def attempt_dirs(out_dir: Path, attempt: int) -> list[Path]:
    """Every directory one attempt wrote to: its own, then its resumptions in
    order (retryN/resume1, resume2, ...)."""
    return with_resumes(attempt_dir(out_dir, attempt))


def with_resumes(base: Path) -> list[Path]:
    """``base``, then its resumption directories in order."""
    resumed = sorted((p for p in base.glob("resume*") if p.name[6:].isdigit()),
                     key=lambda p: int(p.name[6:]))
    return [base, *resumed]


def runs(out_dir: Path):
    """(attempt, directory) of everything a campaign may have written, in order."""
    for attempt in range(len(run.SOLVERS)):
        for directory in attempt_dirs(out_dir, attempt):
            yield attempt, directory


def fresh_dir(out_dir: Path, attempt: int) -> Path:
    """A directory for one submission at ``attempt`` that overwrites nothing."""
    return unused(attempt_dir(out_dir, attempt))


def unused(base: Path) -> Path:
    """``base``, or its first resumption directory that does not exist yet."""
    if not base.exists():
        return base
    k = 1
    while (base / f"resume{k}").exists():
        k += 1
    return base / f"resume{k}"


def ran(deck: str, rows: list[dict]) -> bool:
    """Whether the simulator reports having run this deck. A refused submission
    leaves no row, and an interrupted unit's row has no deck hash."""
    deck_sha = hashlib.sha256(deck.encode()).hexdigest()
    return any(e.get("deck_sha256") == deck_sha and e.get("status") != "interrupted"
               for e in rows)


def entries(directory: Path, u) -> list[dict]:
    """What `klt sim` wrote about one unit under one attempt's directory: its
    unit.json and its row in any group's report (none if neither exists)."""
    found = []
    path = directory / u.group / "artifacts" / u.uid / "unit.json"
    if path.is_file():
        try:
            result = json.loads(path.read_text())["result"]
            if result.get("id") == u.uid:
                found.append(result)
        except (AttributeError, KeyError, TypeError, ValueError):
            pass
    for path in sorted(directory.glob("*/report.json")):
        try:
            found += [e for e in json.loads(path.read_text()).get("units", [])
                      if e.get("id") == u.uid]
        except ValueError:
            pass
    return found


def circuit_titles(data: bytes) -> set[bytes]:
    # The measurement reader keeps the last value for each name. A matching
    # title earlier in a concatenated transcript cannot qualify later values.
    return {line.removeprefix(b"Circuit:").strip() for line in data.splitlines()
            if line.startswith(b"Circuit:")}


def verify_output(deck: str, data: bytes, rows: list[dict]) -> tuple[dict, str | None]:
    """Hash the expected deck and stdout and match both to one simulator entry."""
    deck_sha = hashlib.sha256(deck.encode()).hexdigest()
    stdout_sha = hashlib.sha256(data).hexdigest()
    evidence = {"deck": deck, "deck_sha256": deck_sha, "stdout_sha256": stdout_sha}
    if any(e.get("deck_sha256") == deck_sha and e.get("stdout_sha256") == stdout_sha
           for e in rows):
        titles = circuit_titles(data)
        if titles and titles != {deck.partition("\n")[0].encode()}:
            return evidence, WRONG_TITLE
        return evidence, None
    hashes = {e["deck_sha256"] for e in rows if e.get("deck_sha256")}
    if not hashes:
        return evidence, NO_DECK_HASH
    if deck_sha not in hashes:
        return evidence, DECK_MISMATCH
    return evidence, "stdout differs from the reported hash"


def verify_allowing_no_stdout_hash(deck: str, data: bytes,
                                   rows: list[dict]) -> tuple[dict, str | None]:
    """`verify_output`, but a run whose report gives no stdout hash at all
    (klayout-tools#11902) is accepted and marked so if the runner reports that
    this deck passed and the transcript carries the deck's title, which holds a
    digest of the deck (`run.title`): the deck hash in the report says which
    deck ran, not which transcript came back. A reported hash that differs is
    still refused."""
    evidence, reason = verify_output(deck, data, rows)
    mine = [e for e in rows if e.get("deck_sha256") == evidence["deck_sha256"]]
    if not reason or not mine or any(e.get("stdout_sha256") for e in mine):
        return evidence, reason
    first, _, rest = deck.partition("\n")
    words = first.split()
    if len(words) < 3 or first != run.title(words[2], rest):
        return evidence, UNBOUND
    if circuit_titles(data) != {first.encode()}:
        return evidence, WRONG_TITLE
    evidence = {**evidence, "stdout_hash_reported": False}
    if not all(e.get("status") == "pass" for e in mine):
        return evidence, UNSUCCESSFUL
    return evidence, None


def reported(out_dir: Path, u) -> tuple[str, str]:
    """(status, solver diagnostics) of the last attempt `klt sim` reported."""
    status = message = ""
    for _, directory in runs(out_dir):
        for e in entries(directory, u):
            status = e.get("status", status)
            message = " ".join(d.get("message", "") for d in e.get("diagnostics", []))
    return status, message


def disposition(out_dir: Path, u, v: dict, streams: dict) -> str:
    """Why one unit has no result."""
    text = streams.get(u.uid, "").encode(errors="surrogateescape").decode(errors="replace")
    status, message = reported(out_dir, u)
    solver = aborted(text, message)
    parts = []
    if status:
        parts.append(f"attempt status `{status}`" + (
            f", {solver}" if solver not in ("not run", "stopped without a message")
            else f", {' '.join(message.split())}" if message else ""))
    elif solver != "not run":
        parts.append(solver)
    if v.get("rejected"):
        parts.append(f"output not accepted ({v['rejected']})")
    return "; ".join(parts) or "not run"


def si(value: str) -> float:
    """A netlist number with an SI suffix (1530u, 0.5e-6)."""
    scale = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3}
    suffix = value[-1].lower()
    return float(value[:-1]) * scale[suffix] if suffix in scale else float(value)


def passive_area(text: str) -> tuple[float, float]:
    """(MIM area, resistor body area) in um2 of an exported netlist."""
    mim = res = 0.0
    for ln in text.splitlines():
        parts = ln.split()
        if len(parts) > 3 and parts[0].startswith("X"):
            params = dict(p.split("=") for p in parts[1:] if "=" in p)
            if {"cap_cmim", "rppd", "rhigh"}.intersection(parts[1:6]):
                area = si(params["w"]) * si(params["l"]) * 1e12
                if "cap_cmim" in parts[1:6]:
                    mim += area
                else:
                    res += area
    return mim, res


def completed(text: str, u: run.Unit) -> bool:
    """Whether the transient reached its stop time. An aborted ngspice run still
    evaluates every `meas`, over a truncated window, and prints zeros."""
    match = re.search(r"^m_ptat[ \t]*=[ \t]*(\S+)[ \t]+.*\bto=[ \t]*(\S+)", text, re.M)
    if not match:
        return False
    try:
        value, end = map(float, match.groups())
    except ValueError:
        return False
    return (abs(value) < float("inf")
            and run.stop_time(u.wave, u.vdd) * (1 - 1e-6) <= end < float("inf"))


def find_stdout(out_dir: Path, u: run.Unit) -> bytes:
    path = out_dir / u.group / "artifacts" / u.uid / "stdout.bin"
    return path.read_bytes() if path.is_file() else b""


def find_stderr(out_dir: Path, u: run.Unit) -> bytes:
    """One unit's ngspice stderr; the report's diagnostics for it when the
    file is empty (a unit killed at its time limit writes nothing there)."""
    path = out_dir / u.group / "artifacts" / u.uid / "stderr.bin"
    text = path.read_bytes() if path.is_file() else b""
    if text.strip():
        return text
    report = out_dir / u.group / "report.json"
    if not report.is_file():
        return b""
    for entry in json.loads(report.read_text() or "{}").get("units", []):
        if entry.get("id") == u.uid:
            return "\n".join(d.get("message", "") for d in entry.get("diagnostics", [])).encode()
    return b""


#: what an ngspice stderr or a unit's diagnostics say when it stopped early
ABORT_RE = re.compile(r"timestep too small|aborted|error|did not complete|killed|timed out", re.I)


def solver_message(stderr: str) -> str:
    """The first line of one unit's ngspice stderr that says why it stopped."""
    line = next((ln.strip() for ln in stderr.splitlines() if ABORT_RE.search(ln)), "")
    return line or "no solver message in stderr"


def unfinished_state(out_dir: Path, u: run.Unit) -> tuple[str, str]:
    """(state, solver message) of a unit without a result, from the last
    solver attempt that produced a stdout."""
    directory = None
    for _, candidate in runs(out_dir):
        if find_stdout(candidate, u):
            directory = candidate
    if directory is None:
        return "not run", "-"
    stderr = find_stderr(directory, u).decode("utf-8", errors="replace")
    return "ran, did not finish", solver_message(stderr)


def collect(out_dir: Path, campaign: list[run.Unit] | None = None,
            verify=None) -> tuple[dict, dict]:
    """({unit: values}, {unit id: selected stdout}) over ``campaign``, the
    nine-corner grid by default.

    Only verified completions are selected. The first schematic-model result
    replaces a diagnostic result. Keep the last verified transcript for a
    unit that never finishes, for its failure diagnostic.
    """
    values, streams = {}, {}
    verify = verify or verify_output
    for u in run.units() if campaign is None else campaign:
        values[u] = {}
        rejected = []
        for attempt, directory in runs(out_dir):
            data = find_stdout(directory, u)
            if not data:
                continue
            evidence, reason = verify(run.deck(u, attempt), data, entries(directory, u))
            if reason == UNSUCCESSFUL:
                # not a completion, but this unit's transcript says why it stopped
                if not values[u]:
                    streams[u.uid] = data.decode("utf-8", errors="surrogateescape")
                continue
            if reason:
                rejected.append(f"attempt {attempt}: {reason}")
                continue
            text = data.decode("utf-8", errors="surrogateescape")
            if completed(text, u):
                diagnostic = run.diagnostic_reference(u, attempt)
                if values[u] and diagnostic:
                    continue  # Keep the first verified result of either model.
                previous = values[u]
                values[u] = {**parse(text), "attempt": attempt, "diagnostic": diagnostic,
                             "evidence": evidence}
                if previous:
                    values[u]["diagnostic_result"] = {"attempt": previous["attempt"],
                                                      **previous["evidence"],
                                                      "stdout": streams[u.uid]}
                streams[u.uid] = text
                if not diagnostic:
                    break
            elif not values[u]:
                streams[u.uid] = text
        if not values[u] and rejected:
            values[u] = {"rejected": ", ".join(rejected)}
    return values, streams


def needed_controls(values: dict) -> list[tuple[run.Unit, int]]:
    """(nominal-clock unit, solver attempt) pairs a sweep needs so that every
    frequency shift compares two runs on one solver setting."""
    nominal = {u.temp: (u, v) for u, v in values.items() if u.chop_s == run.CHOP_S}
    need = []
    for u, v in values.items():
        ref, ref_v = nominal.get(u.temp, (None, {}))
        if ("attempt" in v and "attempt" in ref_v and v["attempt"] != ref_v["attempt"]
                and (ref, v["attempt"]) not in need):
            need.append((ref, v["attempt"]))
    return need


def collect_controls(out_dir: Path, values: dict) -> tuple[dict, dict]:
    """({(temp, attempt): values}, {stream name: stdout}) of the matched
    nominal-clock controls under ``out_dir``/control<attempt>. A control is
    accepted on the same deck and stdout evidence as a campaign unit."""
    controls, streams = {}, {}
    for u, attempt in needed_controls(values):
        key, name = (u.temp, attempt), f"control{attempt}/{u.uid}"
        for directory in with_resumes(out_dir / f"control{attempt}"):
            data = find_stdout(directory, u)
            if not data:
                continue
            evidence, reason = verify_output(run.deck(u, attempt), data, entries(directory, u))
            if reason:
                controls.setdefault(key, {"rejected": reason})
                continue
            text = data.decode("utf-8", errors="surrogateescape")
            streams[name] = text
            if completed(text, u):
                controls[key] = {**parse(text), "evidence": evidence,
                                 "diagnostic": run.diagnostic_reference(u, attempt)}
                break
    return controls, streams


def fmt(value, scale: float = 1.0, digits: int = 3) -> str:
    return "n/a" if value is None else f"{value * scale:.{digits}f}"


def span(items, scale: float = 1.0, digits: int = 3) -> str:
    items = [i for i in items if i is not None]
    if not items:
        return "n/a"
    return f"{min(items) * scale:.{digits}f} to {max(items) * scale:.{digits}f}"


def model(v: dict) -> str:
    if v.get("ptat") is None:
        return "—"
    return "D" if v.get("diagnostic") else "S"


def marked(text: str, *rows: dict) -> str:
    """Mark numbers or conclusions that depend on a diagnostic result."""
    return f"{text} [D]" if text != "n/a" and any(v.get("diagnostic") for v in rows) else text


def error_k(v_t, v_trim, temp) -> float | None:
    """Spec row 5 error with one ideal continuous gain trim at 27 C / 1.20 V."""
    if v_t is None or not v_trim:
        return None
    return run.T0 * v_t / v_trim - (temp + 273.15)


def diff(a, b):
    return None if a is None or b is None else a - b


def active(v: dict) -> bool:
    return (v.get("iq1") is not None and v["iq1"] >= run.ACTIVE_A
            and abs(v.get("ab", 1.0)) <= LOOP_CLOSED_V)


def settle_us(v: dict, chop_s: float = run.CHOP_S) -> float | None:
    """Time after the supply settles until every later sequence mean of PTAT
    stays within SETTLE_BAND_K of the final window (None: not within the
    observed sequences), in sequences of the unit's own chop period."""
    cycles = [v.get(f"cyc{k}") for k in range(run.SETTLE_CYCLES)]
    final = v.get("ptat")
    if final is None or None in cycles:
        return None
    band = SETTLE_BAND_K * final / run.T0
    last_bad = max((k for k, c in enumerate(cycles) if abs(c - final) > band), default=-1)
    if last_bad == run.SETTLE_CYCLES - 1:
        return None
    return (last_bad + 1) * 3 * chop_s * 1e6


class Grid:
    def __init__(self, values: dict):
        self.by = {(u.variant, u.wave, u.corner, u.temp, u.vdd, u.chop_s): v
                   for u, v in values.items()}

    def get(self, variant, wave, corner, temp, vdd, chop_s=run.CHOP_S) -> dict:
        return self.by.get((variant, wave, corner, temp, vdd, chop_s), {})


def markdown(out_dir: Path, values: dict, record_id: str, streams: dict | None = None) -> str:
    streams = streams or {}
    g = Grid(values)
    corners = [c.name for c in run.resolve_corners([run.CORNER_SET])]
    full = {u: v for u, v in values.items() if u.variant == "full"}
    # the first cut: its recorded tt units, and this campaign's reruns (ss, ff)
    recorded = first_cut_tt()
    reruns = {u: v for u, v in values.items()
              if u.variant == "fc" and v.get("ptat") is not None}
    fc = {**reruns, **recorded}
    # Unmodified first cut only; a recorded tt value wins over a rerun.
    base = {(u.corner, u.temp, u.vdd): v
            for source in (reruns, recorded) for u, v in source.items()
            if u.variant in ("fc", "full") and u.wave == "fast10us"}
    fc_trim = {c: base.get((c, 27, 1.2), {}).get("ptat") for c in ("tt", "ss", "ff")}
    done = sum(v.get("ptat") is not None for v in values.values())
    schematic_count = sum(model(v) == "S" for u, v in values.items()
                          if not breakdown.is_first_cut(u.variant))
    diagnostic_count = sum(model(v) == "D" for v in values.values())
    out = [f"# Record {record_id}: ptat_ctat_core characterization", ""]
    if done < len(values):
        out += [f"> **PARTIAL RECORD: {done} of {len(values)} units have results.** "
                "`n/a` means no result (not run, or the run did not finish), not a "
                "measured failure. All of them are listed under \"Units that did "
                "not finish\".", ""]
    note = out_dir / "NOTE.md"
    if note.is_file():
        out += [note.read_text().rstrip(), ""]
    sha = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
    jobs = []
    for path in sorted(out_dir.glob("**/report.json")):
        report = json.loads(path.read_text() or "{}")
        jobs.append(f"{path.parent.relative_to(out_dir)}: `{report.get('backend', 'unknown')}`")
    out += [
        "Reported against **proposed** rows 5 and 6; no ratified pass or fail.",
        "Schematic level. **Junction (`pnpMPA`) mismatch is not modelled** (spec "
        "section 5), no device mismatch is sampled, and there are no layout "
        "parasitics, so this record states no 3-sigma accuracy.",
        "",
        f"**Second-cut reference model:** {schematic_count} schematic-model results (S), "
        f"{diagnostic_count} diagnostic results (D). "
        "D uses `selft=0` on all three reference junctions. A number tagged [D] uses "
        "at least one diagnostic input, including the trim where applicable. "
        "The diagnostic units remain open for schematic-model retries. "
        "First-cut decks run without the reference.",
        "",
        f"- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `{sha}`",
        f"- Bias: `design/por_vref.spice`, sha256 "
        f"`{hashlib.sha256(run.REF_NETLIST.read_bytes()).hexdigest()}`, simulated with the "
        "core in every unit (`Xref` and `Xdut` share `nbias`); the first-cut units "
        f"(`fc*`) simulate the frozen `a72ccdf` core alone, sha256 `{breakdown.SHA256}`",
        f"- Corner set `{run.CORNER_SET}` (spec section 4 nine corners); temperatures "
        f"{list(run.TEMPS)} C; supplies {list(run.SUPPLIES)} V",
        "- `klt sim` deck-list runs and backend: " + ("; ".join(jobs) or "none"),
        "- Start state: transient `uic` from 0 V; no `.ic`, `.nodeset` or forced "
        "bias. Selected results by solver attempt: " + "; ".join(
            f"{k}: `{o[0]}`{' + selft=0 where a reference is present' if o[2] else ''}, "
            f"{sum(v.get('attempt') == k for v in values.values())}"
            for k, o in enumerate(run.SOLVERS)) + ". With the reference in the deck a "
        "unit can stop on the reference's `npn13G2` startup junction (\"The temperature "
        "limiting function received NaN\", the VBIC self-heating limiter), as "
        "`sim/por-vref-startup` recorded; those units are listed below with the "
        "solver's message.",
        f"- Clocks: ideal, rail-referenced; chop {1 / run.CHOP_S / 1e3:.0f} kHz, DEM "
        f"sequence {run.SEQ_S * 1e6:.0f} us. **The on-die oscillator is budgeted in "
        "the design note and not simulated.**",
        "- Ramps: `fast10us` (0.12 V/us) and `slow100ms` (12 V/s), 2 ms hold. "
        "**In `slow100ms` the clocks are held static (chop 0, DEM state 1) during "
        "the ramp and start when the supply arrives**; a clocked 100 ms ramp is "
        "not covered. `brownout`: released 300 us, 100 ns fall to 0.30 V, 100 us, "
        "return at 0.12 V/us, 2 ms hold. These are startup checks, not the spec "
        "section 3 dip grid (no dip-window step bound).",
        f"- Averages are over {run.AVG_SEQS} whole cancellation sequences at the end "
        "of the hold (more than 1 ms after the ramp).",
        "- **Gain trim: ideal continuous gain** (not a finite code), one per corner "
        "at 27 C / 1.20 V from the `fast10us` unit, held for every temperature "
        "and supply: `E(T) = 300.15 * V(T) / V(27 C, 1.20 V) - T`. Code "
        "quantisation and saturation are not included.",
        "",
        "## Startup",
        "",
        f"Active: |I_E(Q1)| >= {run.ACTIVE_A * 1e6:g} uA and |V(a) - V(b)| <= "
        f"{LOOP_CLOSED_V * 1e3:g} mV in the final window.",
        "",
        "| waveform | units | S results | S bias active | D results | D bias active | bias inactive (model) |",
        "|---|---|---|---|---|---|---|",
    ]
    for wave in run.WAVES:
        units = {u: v for u, v in full.items() if u.group == wave}
        schematic = [v for v in units.values() if model(v) == "S"]
        diagnostic = [v for v in units.values() if model(v) == "D"]
        bad = [f"{u.corner}/{u.temp}C/{u.vdd}V ({model(v)})" for u, v in units.items()
               if v.get("ptat") is not None and not active(v)]
        out.append(f"| {wave} | {len(units)} | {len(schematic)} | {sum(map(active, schematic))} "
                   f"| {len(diagnostic)} | {sum(map(active, diagnostic))} | {', '.join(bad) or 'none'} |")
    out += unfinished(out_dir, values, streams)
    dips = [v for u, v in full.items() if u.group == "brownout" and v.get("iq1_before") is not None]
    out += ["", "Brown-out detail over the units that ran: I_E(Q1) before the dip "
            f"{marked(span([v.get('iq1_before') for v in dips], 1e6), *dips)} uA, at the 0.30 V bottom "
            f"{marked(span([v.get('iq1_dip') for v in dips], 1e6, 4), *dips)} uA.", "",
            "## PTAT, CTAT and temperature error at every point", "",
            "Values from `fast10us`. Slope is (V(125) - V(-40)) / 165 K at that supply. "
            "`curv` is PTAT at 27 C minus the straight line through the -40 and "
            "125 C points (CTAT likewise). Headroom is min(V, VDD - V) less half "
            "the peak-to-peak ripple.", "",
            "The first-cut table uses its own 27 C / 1.20 V trim "
            "(recorded tt values or reruns of the frozen netlist at ss and ff). "
            "At +125 C, the second-cut table gives the `pt`-branch "
            "cascode's drain-source voltage `sp - pt` (mV): below about 0.1 V at 125 C "
            "the cascode no longer pins the output mirror's drain to the other two.",
            "", "Second cut:", "",
            "| corner | VDD | PTAT -40/27/125 (V) | slope (mV/K) | PTAT curv (mV) "
            "| E -40 (K) | E 27 (K) | E 125 (K) | CTAT -40/27/125 (V) "
            "| CTAT slope (mV/K) | CTAT curv (mV) | PTAT headroom (V) | CTAT headroom (V) "
            "| cascode sp-pt at 125 C (mV) | model -40/27/125 (trim) |",
            "|" + "---|" * 15]
    errors, heads = [], {"ptat": [], "ctat": []}
    slopes, slope_inputs = [], []
    for corner in corners:
        trim = g.get("full", "fast10us", corner, 27, 1.2)
        for vdd in run.SUPPLIES:
            pts = {t: g.get("full", "fast10us", corner, t, vdd) for t in run.TEMPS}
            cells, extra = [corner, f"{vdd}"], {}
            for name in ("ptat", "ctat"):
                v = [pts[t].get(name) for t in run.TEMPS]
                slope = curv = None
                if None not in v:
                    slope = (v[2] - v[0]) / 165
                    curv = v[1] - (v[0] + slope * 67)
                room = []
                for t in run.TEMPS:
                    x, pp = pts[t].get(name), pts[t].get(f"{name}_pp")
                    if x is not None and pp is not None:
                        h = min(x, vdd - x) - pp / 2
                        room.append(h)
                        heads[name].append((h, corner, t, vdd, (pts[t],)))
                extra[name] = ("/".join(fmt(x) for x in v), slope, curv,
                               min(room) if len(room) == 3 else None)
            errs = [error_k(pts[t].get("ptat"), trim.get("ptat"), t) for t in run.TEMPS]
            errors += [(e, corner, t, vdd, (pts[t], trim))
                       for e, t in zip(errs, run.TEMPS) if e is not None]
            p, c = extra["ptat"], extra["ctat"]
            if p[1] is not None:
                slopes.append(p[1])
                slope_inputs.extend(pts.values())
            cells += [p[0], fmt(p[1], 1e3), fmt(p[2], 1e3, 2)]
            cells += [fmt(e, 1, 2) for e in errs]
            cells += [c[0], fmt(c[1], 1e3), fmt(c[2], 1e3, 2), fmt(p[3]), fmt(c[3])]
            hot = pts[125]
            cells += [fmt(None if None in (hot.get("sp"), hot.get("pt"))
                          else hot["sp"] - hot["pt"], 1e3, 0)]
            cells.append("/".join(model(pts[t]) for t in run.TEMPS) + f" ({model(trim)})")
            out.append("| " + " | ".join(cells) + " |")

    def worst(items, key):
        if not items:
            return "n/a"
        v, corner, t, vdd, rows = key(items, key=lambda item: item[:4])
        return marked(f"{v:.3f} at {corner} / {t} C / {vdd} V", *rows)

    out += ["", "First cut beside it, error after its own 27 C / 1.20 V trim (K):", "",
            "| corner | VDD | E -40 (K) | E 27 (K) | E 125 (K) | source |", "|---|---|---|---|---|---|"]
    for corner in ("tt", "ss", "ff"):
        for vdd in run.SUPPLIES:
            errs = [error_k(base.get((corner, temp, vdd), {}).get("ptat"), fc_trim[corner], temp)
                    for temp in run.TEMPS]
            src = "recorded" if any(u.corner == corner for u in recorded) else "rerun"
            out.append(f"| {corner} | {vdd} | " + " | ".join(fmt(e, 1, 2) for e in errs)
                       + f" | {src} |" if fc_trim[corner] else
                       f"| {corner} | {vdd} | n/a | n/a | n/a | no 27 C / 1.20 V value |")

    def named_points(pin, temp):
        points = []
        for corner in corners:
            v = g.get("full", "fast10us", corner, temp, 1.08)
            points.append(f"{corner} {marked(fmt(v.get(pin)), v)}")
        return ", ".join(points)

    out += ["", f"- Error range: {worst(errors, min)} to {worst(errors, max)} (K)",
            f"- PTAT slope: {marked(span(slopes, 1e3), *slope_inputs)} mV/K (proposed row 5: >= "
            f"{SLOPE_MIN * 1e3:g})",
            f"- Smallest PTAT headroom: {worst(heads['ptat'], min)}; smallest CTAT "
            f"headroom: {worst(heads['ctat'], min)}; values are volts (proposed: >= {HEADROOM_V} V)",
            f"- Named points at 1.08 V, PTAT at +125 C: {named_points('ptat', 125)}",
            f"- Named points at 1.08 V, CTAT at -40 C: {named_points('ctat', -40)}",
            "", "## Signed error at tt, 1.20 V", "",
            "| T (C) | PTAT (V) | CTAT (V) | E (K) | model (trim) |", "|---|---|---|---|---|"]
    trim = g.get("full", "fast10us", "tt", 27, 1.2)
    for t in (-40, 0, 27, 50, 85, 125):
        v = g.get("full", "fast10us", "tt", t, 1.2)
        out.append(f"| {t} | {fmt(v.get('ptat'), 1, 4)} | {fmt(v.get('ctat'), 1, 4)} "
                   f"| {fmt(error_k(v.get('ptat'), trim.get('ptat'), t), 1, 2)} "
                   f"| {model(v)} ({model(trim)}) |")

    def control(variant, t):
        if variant == "full":
            return g.get("full", "fast10us", "tt", t, 1.2)
        return g.get(variant, "ctrl", "tt", t, 1.2)

    def ctrl_error(variant, t):
        # Each die is trimmed at 27 C with its own inserted error present.
        return error_k(control(variant, t).get("ptat"), control(variant, 27).get("ptat"), t)

    def ctrl_mark(text, t, *variants):
        return marked(text, *(control(v, temp) for v in variants for temp in (t, 27)))

    for vos, off_v, on_v, agree_k in ((run.VOS_V, "off_vos", "on_vos", run.AGREE_K),
                                      (run.VOS5_V, "off_vos5", "on_vos5", run.AGREE5_K)):
        out += ["", f"## Inserted-offset control: {vos * 1e3:+g} mV (tt, 1.20 V)", "",
                f"`{vos * 1e3:+g} mV` in series with the core amplifier input, inside "
                "the input chopper. Each die is trimmed at 27 C with the offset present. "
                "Hand calculation, written before the runs: the loop forces "
                "`I*R1 = dVBE + Vos`, so `E(T) = Vos*(T0 - T)/(s*T0 + Vos)` with `s = "
                f"{run.DVBE_PER_K * 1e6:g} uV/K`, which gives {run.hand_error(vos, -40):+.2f} K "
                f"at -40 C and {run.hand_error(vos, 125):+.2f} K at +125 C. Offset-induced "
                "error = error with the offset minus error without it, same clock state. "
                f"**Agreement tolerance, set before the runs: +/-{agree_k} K.**", "",
                "| T (C) | hand (K) | off, no offset E (K) | off, offset E (K) | off: induced (K) "
                "| within tolerance | on, no offset E (K) | on, offset E (K) | on: remaining (K) |",
                "|" + "---|" * 9]
        for t in (-40, 125):
            hand = run.hand_error(vos, t)
            off0, off1 = ctrl_error("off", t), ctrl_error(off_v, t)
            on0, on1 = ctrl_error("full", t), ctrl_error(on_v, t)
            induced = diff(off1, off0)
            agree = "n/a" if induced is None else ("yes" if abs(induced - hand) <= agree_k else "**no**")
            out.append(f"| {t} | {hand:.2f} | {ctrl_mark(fmt(off0, 1, 2), t, 'off')} "
                       f"| {ctrl_mark(fmt(off1, 1, 2), t, off_v)} "
                       f"| {ctrl_mark(fmt(induced, 1, 2), t, 'off', off_v)} "
                       f"| {ctrl_mark(agree, t, 'off', off_v)} "
                       f"| {ctrl_mark(fmt(on0, 1, 2), t, 'full')} "
                       f"| {ctrl_mark(fmt(on1, 1, 2), t, on_v)} "
                       f"| {ctrl_mark(fmt(diff(on1, on0), 1, 2), t, 'full', on_v)} |")
    out += ["", "## Buffer-offset and mirror-mismatch controls (tt, 1.20 V)", "",
            f"`bvos`: {run.BUF_VOS_V * 1e3:+g} mV at the PTAT buffer input. `mm`: output "
            f"mirror `M3` {run.MIRROR_MISMATCH:.0%} wider. A mirror error that is a "
            "pure current ratio is mostly removed by the 27 C gain trim, so the "
            "untrimmed shift of PTAT at 27 C is listed as well.", "",
            "| case | untrimmed PTAT shift at 27 C (mV) | induced E at -40 C (K) "
            "| induced E at 125 C (K) |", "|---|---|---|---|"]
    for label, variant, base in (
            ("buffer offset, cancellation off", "off_bvos", "off"),
            ("buffer offset, cancellation on", "on_bvos", "full"),
            ("mirror mismatch, cancellation off", "off_mm", "off"),
            ("mirror mismatch, cancellation on", "on_mm", "full")):
        point, baseline = control(variant, 27), control(base, 27)
        shift = diff(point.get("ptat"), baseline.get("ptat"))
        induced = [diff(ctrl_error(variant, t), ctrl_error(base, t)) for t in (-40, 125)]
        out.append(f"| {label} | {marked(fmt(shift, 1e3, 2), point, baseline)} "
                   f"| {ctrl_mark(fmt(induced[0], 1, 2), -40, variant, base)} "
                   f"| {ctrl_mark(fmt(induced[1], 1, 2), 125, variant, base)} |")
    out += ["", "## Supply current, ripple and settling", "",
            "`IDD` includes the reference, core, buffers, startup and clock-driven switches, with the "
            "section 1 analog loads; it excludes the oscillator. Settling: time after "
            "the supply arrives until every later sequence mean of PTAT stays within "
            f"+/-{SETTLE_BAND_K} K of the final value (observed for "
            f"{run.SETTLE_CYCLES * run.SEQ_S * 1e6:.0f} us).", "",
            "| waveform | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) "
            "| settling (us) | units not settled | S/D results |", "|" + "---|" * 8]
    for wave in run.WAVES:
        for t in run.TEMPS:
            rows = [(u, v) for u, v in full.items()
                    if u.group == wave and u.temp == t and v.get("ptat") is not None]
            settle = [settle_us(v, u.chop_s) for u, v in rows]
            out.append(f"| {wave} | {t} | {span([v.get('idd') for _, v in rows], 1e6, 2)} "
                       f"| {span([v.get('ptat_pp') for _, v in rows], 1e3, 2)} "
                       f"| {span([v.get('ctat_pp') for _, v in rows], 1e3, 2)} "
                       f"| {span(settle, 1, 0)} | {sum(s is None for s in settle)} "
                       f"| {sum(model(v) == 'S' for _, v in rows)}/{sum(model(v) == 'D' for _, v in rows)} |")
    q = g.get("full", "fast10us", "tt", 27, 1.2)
    q25 = g.get("full", "fast10us", "tt", run.QUOTED_TEMP, 1.2)
    drift = [abs(v[f"{n}_x2"] / v[n] - 1) for v in full.values() for n in ("ptat", "idd")
             if v.get(n) and v.get(f"{n}_x2") is not None]
    out += ["", f"Quoted row 6 point (`tt`, 25 C, 1.20 V; nearest run 27 C where 25 C "
            f"is missing): **{marked(fmt(q25.get('idd'), 1e6, 2), q25)} uA** (27 C: "
            f"{marked(fmt(q.get('idd'), 1e6, 2), q)} uA) over {run.AVG_SEQS * run.SEQ_S * 1e6:.0f} us. "
            "Largest change of a mean (PTAT or IDD) when the window is doubled, over "
            f"all full-circuit units: {marked(f'{max(drift):.3%}', *full.values()) if drift else 'n/a'}."]
    out += current_table(g)
    out += breakdown_table(g, fc)
    out += area_table()
    out += ["", "No unit is graded. `stdout.json.gz` has each unit's transcript "
            "in reversible UTF-8 (Python `surrogateescape`). `selected.json.gz` "
            "has each selected unit's solver attempt, deck text and reported SHA-256 "
            "hashes of the deck and stdout. A superseded diagnostic run is retained "
            "as `diagnostic_result` with its own transcript and hashes. "
            f"Both files are in `{record_id}/`.", ""]
    return "\n".join(out)


def unfinished(out_dir: Path, values: dict, streams: dict) -> list[str]:
    """Every unit without a result, with the solver's message."""
    rows = [(u, disposition(out_dir, u, v, streams))
            for u, v in values.items() if v.get("ptat") is None]
    out = ["", "## Units that did not finish", "",
           f"{len(rows)} of {len(values)} units have no result. A unit that stopped is "
           "not a measured failure and is not a pass. Each is listed with the attempt "
           "status and solver diagnostic where one was recorded. An output is used "
           "only if its recorded deck and stdout hashes match.", ""]
    by_msg: dict[str, list[str]] = {}
    for u, msg in rows:
        by_msg.setdefault(msg, []).append(u.uid)
    for msg, uids in sorted(by_msg.items(), key=lambda kv: -len(kv[1])):
        out.append(f"- **{msg}** ({len(uids)}): " + ", ".join(f"`{x}`" for x in sorted(uids)))
    return out


def current_table(g: Grid) -> list[str]:
    """Total VDD current of reference + core against the proposed row 6 budget."""
    rows = {t: g.get("full", "fast10us", "tt", t, 1.2) for t in (25, 27, 125)}
    out = ["", "## Supply current against the budget", "",
           "`IDD` is the total into the VDD pin of the reference (`por_vref`) and the "
           "core with both buffers, startup and the section 1 analog loads, averaged over "
           f"{run.AVG_SEQS} whole cancellation sequences; the oscillator is not in the deck. "
           "The first cut's core alone drew 6.49 uA at 27 C and 8.44 uA at 125 C "
           f"({FIRST_RECORD}). The reference alone drew 5.8 to 7.4 uA over its grid "
           "(2026-12-26-pvt-spec).", "",
           "| T (C) | reference + core (uA) | vref (V) | proposed row 6 (uA) | model |",
           "|---|---|---|---|---|"]
    for t, v in rows.items():
        out.append(f"| {t} | {fmt(v.get('idd'), 1e6, 2)} | {fmt(v.get('vref'), 1, 3)} "
                   f"| {IQ_BUDGET_A * 1e6:g} | {model(v)} |")
    quoted, nearest = rows[25], rows[27]
    diagnostic = (quoted if quoted.get("idd") is not None else nearest).get("diagnostic", False)
    others = sum(i for _, i in IQ_OTHER_A)
    out += ["", "Other consumers of the proposed row 6 (recorded or budgeted elsewhere, "
            "not simulated here): " + "; ".join(f"{name} {i * 1e6:.2f} uA" for name, i in IQ_OTHER_A)
            + ".", "", budget_conclusion(quoted.get("idd"), nearest.get("idd"), others, diagnostic), ""]
    return out


def budget_conclusion(i25: float | None, i27: float | None, others: float,
                      diagnostic: bool = False) -> str:
    """What the measured reference + core current says about row 6."""
    limit = f"{IQ_BUDGET_A * 1e6:g} uA"
    quoted = "The 25 C quoted point is not available."
    if i25 is not None:
        quoted = ("The 25 C quoted point has a diagnostic result [D]." if diagnostic else
                  "The 25 C quoted point was measured.")
    t, i = (25, i25) if i25 is not None else (27, i27)
    if i is None:
        return (f"{quoted} Reference + core was not measured at 25 or 27 C, so this "
                "record draws no conclusion about row 6.")
    total = i + others
    label = " [D]" if diagnostic else ""
    text = (f"{quoted} Measured subtotal (reference + core, {t} C): {i * 1e6:.2f} uA{label}. "
            f"Macro estimate (that subtotal plus the figures above, not a measurement): "
            f"{total * 1e6:.2f} uA{label}. ")
    if diagnostic:
        relation = "exceeds" if i > IQ_BUDGET_A else "is within"
        estimate = "exceeds" if total > IQ_BUDGET_A else "is within"
        return (text + f"The diagnostic subtotal {relation} {limit} and the estimate {estimate} it. "
                "The schematic-model subtotal is still open at this point.")
    if i > IQ_BUDGET_A:
        return text + (f"**The measured subtotal alone exceeds {limit}: row 6 is not met "
                       "by this design.**")
    if total > IQ_BUDGET_A:
        return text + (f"The subtotal is within {limit}; the estimate exceeds it, so row 6 "
                       "is not expected to be met.")
    return text + (f"Subtotal and estimate are within {limit}; the estimate does not "
                   "demonstrate that row 6 is met.")


def breakdown_table(g: Grid, fc: dict) -> list[str]:
    """Paired-supply effects and single-supply observations at 125 C."""
    def e(variant, vdd, trim):
        v = g.get(variant, "fast10us", "tt", 125, vdd).get("ptat")
        return error_k(v, trim, 125)
    trim = next((v.get("ptat") for u, v in fc.items() if u.uid == "full_fast10us_tt_27_120"), None)
    first = {vdd: e("fc", vdd, trim) for vdd in (1.08, 1.2)}
    if None in first.values():
        # no rerun of the frozen core at tt: its recorded tt values
        first = {vdd: error_k(next((v.get("ptat") for u, v in fc.items()
                                    if u.uid == f"full_fast10us_tt_125_{round(vdd * 100)}"), None), trim, 125)
                 for vdd in (1.08, 1.2)}
    recorded = {1.08: -1.363, 1.2: 0.283}
    out = ["", "## First cut: the 1.08 V error at 125 C by term", "",
           f"The frozen first cut (`a72ccdf`, sha256 `{breakdown.SHA256[:12]}`) at `tt`, "
           "125 C, with the trim of its recorded 27 C / 1.20 V point "
           f"({fmt(trim, 1, 4)} V). The paired effect is [E(1.08 V) - E(1.20 V)] "
           "of the first cut minus the same difference of the variant. "
           "`fc_cascode` raises the mirror, cascodes, bias copy, startup and amplifier "
           "PMOS rail by 0.24 V. The paired effect of that intervention covers all of "
           "those changes and is not counted as a share; `fc_hr` is the isolated "
           "cascode-headroom control.", "",
           "| variant | experiment | E 125 C, 1.08 V (K) | E 125 C, 1.20 V (K) | supply-induced (K) | paired effect (K) |",
           "|---|---|---|---|---|---|"]
    ab = {(v, vdd): g.get(v, "fast10us", "tt", 125, vdd).get("ab")
          for v in ("fc", "fc_gain") for vdd in (1.08, 1.2)}
    # The boost has to shrink the residual before a share is put on loop gain.
    gain_verified = None not in ab.values() and all(
        abs(ab["fc_gain", vdd]) <= GAIN_RESIDUAL_MAX * abs(ab["fc", vdd])
        for vdd in (1.08, 1.2))
    shares, single, no_share = {}, [], []
    rail_effect = None
    for v in breakdown.VARIANTS:
        e1, e2 = e(v, 1.08, trim), e(v, 1.2, trim)
        effect = None
        if v != "fc" and None not in (e1, e2, first[1.08], first[1.2]):
            effect = (first[1.08] - first[1.2]) - (e1 - e2)
        if v == "fc_cascode":
            rail_effect = effect
        elif v != "fc":
            if effect is None or (v == "fc_gain" and not gain_verified):
                no_share.append(v)
            else:
                shares[v] = effect
        if v != "fc":
            for vdd, mine, other in ((1.08, e1, e2), (1.2, e2, e1)):
                if other is None and None not in (mine, first[vdd]):
                    single.append(f"`{v}` changes E at {vdd:.2f} V by {mine - first[vdd]:+.2f} K")
        out.append(f"| `{v}` | {breakdown.idealisation(v)} | {fmt(e1, 1, 2)} | {fmt(e2, 1, 2)} "
                   f"| {fmt(None if None in (e1, e2) else e1 - e2, 1, 2)} "
                   f"| {fmt(effect, 1, 2)} |")
    if single:
        out += ["", "At a single supply: " + "; ".join(single) + "."]
    if not gain_verified:
        out += ["", "No share is attributed to loop gain: `fc_gain` adds "
                f"{breakdown.GAIN_BOOST} V/V to the amplifier's transfer, and no run shows "
                f"it cutting |V(a) - V(b)| to {GAIN_RESIDUAL_MAX:g} of the unmodified value "
                "at both supplies."]
    for variant, label in (("fc", "unmodified first cut"), ("fc_cascode", "combined rail lift")):
        a1 = g.get(variant, "fast10us", "tt", 125, 1.08).get("ab")
        a2 = g.get(variant, "fast10us", "tt", 125, 1.2).get("ab")
        if None not in (a1, a2) and trim:
            delta = a1 - a2
            residual_k = -RATIO * delta * run.T0 / trim
            out += ["", f"Loop residual change, {label}: d(V(a) - V(b)) = {delta * 1e6:+.2f} uV "
                    f"from 1.20 V to 1.08 V. Via -{RATIO:g} x d(ab), this contributes "
                    f"{residual_k:+.2f} K to the supply-induced error."]
    if None not in first.values():
        total = first[1.08] - first[1.2]
        known = list(shares.values())
        head = (f"Total supply-induced error of the first cut at 125 C: {total:+.2f} K "
                f"(recorded: {recorded[1.08] - recorded[1.2]:+.2f} K). ")
        out += ["", head +
                f"Sum of isolated shares ({len(known)}): {sum(known):+.2f} K. "
                f"**Unassigned to individual terms: {total - sum(known):+.2f} K.**"]
        if rail_effect is not None:
            out += [f"The combined rail lift accounts for {rail_effect:+.2f} K as one intervention, "
                    f"leaving {total - rail_effect:+.2f} K after subtracting that effect alone."]
        if no_share:
            out += ["Individual shares are also unavailable for "
                    + ", ".join(f"`{v}`" for v in no_share) + "."]
    return out


def area_table() -> list[str]:
    out = ["", "## Area of the passive devices (not laid out)", "",
           "| | MIM (um2) | resistor bodies (um2) | MIM capacitance (pF) |", "|---|---|---|---|"]
    for label, text in (("first cut", breakdown.NETLIST.read_text()),
                        ("second cut", run.NETLIST.read_text())):
        mim, res = passive_area(text)
        out.append(f"| {label} | {mim:.0f} | {res:.0f} | {mim * MIM_F_PER_M2:.1f} |")
    out += ["", "The first cut's note put its MIM at about 18 000 um2, close to half of the "
            "proposed 0.04 mm2 for the whole macro (row 7). The MIM capacitance uses the "
            "row 7 density of 1.5 fF/um2; the resistor bodies are w x l before heads and "
            "spacing.", ""]
    return out


BASELINE = HERE / "records" / "2026-12-25-tt-local"   # nominal-clock tt, 1.20 V run


def baseline_values() -> dict:
    """{temp: values} of the nominal-clock `fast10us` tt, 1.20 V units in the
    baseline record's stdout bundle; empty if that bundle is not there."""
    path = BASELINE / "stdout.json.gz"
    if not path.is_file():
        return {}
    streams = json.loads(gzip.decompress(path.read_bytes()))
    out = {}
    for t in run.TEMPS:
        uid = run.unit("fast10us", "full", "fast10us", "tt", t, 1.2).uid
        if uid in streams:
            out[t] = parse(streams[uid])
    return out


def sweep_markdown(out_dir: Path, values: dict, record_id: str) -> str:
    """The ideal-clock frequency sweep (issue #89): half, nominal and twice the
    chop frequency side by side at each temperature, one nominal-clock trim."""
    chops, k = run.SWEEP_CHOPS, run.SWEEP_CHOPS.index(run.CHOP_S)
    hz = {c: 1 / c / 1e3 for c in chops}
    names = {c: ("half" if c > run.CHOP_S else "twice" if c < run.CHOP_S else "nominal")
             for c in chops}
    by = {(u.chop_s, u.temp): v for u, v in values.items()}
    done = [u for u, v in values.items() if v.get("ptat") is not None]
    out = [f"# Record {record_id}: ptat_ctat_core at half, nominal and twice the chop frequency", ""]
    if len(done) < len(values):
        out += [f"> **PARTIAL RECORD: {len(done)} of {len(values)} units have results.** "
                "`n/a` means no result (not run, or the run did not finish), not a "
                "measured failure. Units without a result are listed below.", ""]
    note = out_dir / "NOTE.md"
    if note.is_file():
        out += [note.read_text().rstrip(), ""]
    diagnostic = sum(model(v) == "D" for v in values.values())
    if diagnostic:
        out += [f"> **{diagnostic} of {len(done)} results are diagnostic (D):** they use "
                "`selft=0` on all three reference junctions. A number tagged [D], and every "
                "error or shift taken against a D trim or nominal value, depends on one. "
                "Those units remain open for schematic-model retries.", ""]
    unhashed = sorted(u.uid for u, v in values.items()
                      if v.get("evidence", {}).get("stdout_hash_reported") is False)
    if unhashed:
        out += [f"The batch runner reported no stdout hash for {len(unhashed)} of these units "
                "(klayout-tools#11902). Each had a matching deck hash, a passing runner status "
                "and only the expected circuit title, which carries the deck digest. "
                "`selected.json.gz` marks each as `stdout_hash_reported: false` and gives the "
                "stdout hash taken at collection. Affected units are "
                + ", ".join(f"`{x}`" for x in unhashed) + ".", ""]
    sha = hashlib.sha256(run.NETLIST.read_bytes()).hexdigest()
    base = baseline_values()
    record = BASELINE.parent / f"{BASELINE.name}.md"
    same = bool(base) and record.is_file() and sha in record.read_text()
    jobs = []
    for path in sorted(out_dir.glob("**/report.json")):
        report = json.loads(path.read_text() or "{}")
        jobs.append(f"{path.parent.relative_to(out_dir)}: `{report.get('backend', 'unknown')}`")
    if all(by.get((run.CHOP_S, t), {}).get("ptat") is not None for t in run.TEMPS):
        later = sorted(u.uid for u, v in values.items() if v.get("attempt"))
        provenance = ("nominal is rerun in the same job as half and twice, so all "
                      "three columns describe one run.")
        if later:
            provenance = ("nominal is submitted in the same job as half and twice. The "
                          "columns are not all of that one run: these values come from "
                          "later retries on another solver setting: "
                          + ", ".join(f"`{x}`" for x in later) + ".")
    elif not same:
        provenance = ("nominal is submitted in the same job as half and twice; a missing "
                      f"nominal value is not borrowed, `{BASELINE.name}` being of another "
                      "netlist.")
    else:
        provenance = ("nominal is submitted in the same job as half and twice, but "
                      "not every nominal unit has a result: a nominal cell marked `*` "
                      f"is borrowed from `{BASELINE.name}` and is not from this run.")
    out += [
        "A comparison, not a spec check: no unit is graded and no bound is applied.",
        "Schematic level, `fast10us` ramp (0.12 V/us, 2 ms hold), `tt`, 1.20 V. "
        "**Junction (`pnpMPA`) mismatch is not modelled**, no device mismatch is "
        "sampled, and there are no layout parasitics.",
        "",
        f"- DUT netlist: `design/ptat_ctat_core.spice`, sha256 `{sha}`",
        f"- Bias: `design/por_vref.spice`, sha256 "
        f"`{hashlib.sha256(run.REF_NETLIST.read_bytes()).hexdigest()}`, simulated with the "
        "core in every unit",
        f"- Temperatures {list(run.TEMPS)} C; {provenance}",
        "- `klt sim` deck-list runs and backend: " + ("; ".join(jobs) or "none"),
        "- Solver options, tried in order until the transient finishes; units "
        "finished per setting: " + "; ".join(
            f"{i}: `{o[0]}`, {o[1]} step{' + selft=0' if o[2] else ''}, "
            f"{sum(v.get('attempt') == i for v in values.values())}"
            for i, o in enumerate(run.SOLVERS)) + ". The step cap below is the coarse "
        "one; a fine-step attempt uses a tenth of it.",
        "",
        "| clock | chop frequency | chop period (us) | cancellation sequence (us) "
        "| step cap (ns) | averaging window (us) | settling observed for (us) |",
        "|---|---|---|---|---|---|---|"]
    for c in chops:
        seq = 3 * c
        out.append(f"| {names[c]} | {hz[c]:.0f} kHz | {c * 1e6:g} | {seq * 1e6:g} "
                   f"| {c / 10 * 1e9:.7g} | {run.AVG_SEQS * seq * 1e6:g} "
                   f"| {run.SETTLE_CYCLES * seq * 1e6:g} |")
    trim = by.get((run.CHOP_S, 27), {}).get("ptat")
    trim_from = "this run"
    if trim is None and same:
        # The baseline is this netlist on this waveform at the nominal clock,
        # so its 27 C PTAT is the nominal-clock trim when the rerun has none.
        trim, trim_from = base.get(27, {}).get("ptat"), f"`{BASELINE.name}`, whose record " \
            "states this netlist sha256 (the rerun's nominal-clock 27 C unit has no result)"
    out += [
        "",
        f"Ideal, rail-referenced clocks; the three DEM rotation phases scale with "
        f"the chop period, the {run.EDGE_S * 1e9:g} ns edges do not. Averages are over "
        f"{run.AVG_SEQS} whole cancellation sequences at each clock, at the end of "
        "the hold.",
        "",
        "## PTAT error and CTAT at each temperature",
        "",
        f"**Gain trim: the nominal-clock ({hz[run.CHOP_S]:.0f} kHz) 27 C PTAT, "
        f"`{fmt(trim, 1, 4)} V` from {trim_from}"
        f"{' [D]' if by.get((run.CHOP_S, 27), {}).get('diagnostic') else ''}, held at every "
        "frequency**: `E(T) = 300.15 * V(T) / V_nom(27 C) - T`. Redoing the trim at "
        "each frequency would make the 27 C error zero by construction, so the "
        "nominal column's 27 C error is the reference. *E shift* is the error at "
        "that frequency less the nominal-clock error at the same temperature; "
        "*CTAT shift* is the same difference in mV. The spec defines no `CTAT` "
        "temperature error, so `CTAT` is given as a voltage.",
        "",
        "| T (C) | PTAT half / nominal / twice (V) | E half / nominal / twice (K) "
        "| E shift half / twice (K) | CTAT half / nominal / twice (V) "
        "| CTAT shift half / twice (mV) | model half / nominal / twice |",
        "|---|---|---|---|---|---|---|"]

    borrowed = set()
    controls, _ = collect_controls(out_dir, values)
    attempts = {(u.chop_s, u.temp): v.get("attempt") for u, v in values.items()}
    notes = []

    def shifts(e, ct, t):
        """The E and CTAT shift cells. A frequency whose unit ran on another
        solver setting than the nominal-clock one is compared with the matched
        control, or not at all."""
        cells_e, cells_ct = [], []
        for i, c in enumerate(chops):
            if i == k:
                continue
            own, ref = attempts.get((c, t)), attempts.get((run.CHOP_S, t))
            ref_e, ref_ct, mark = e[k], ct[k], ""
            if own is not None and ref is not None and own != ref:
                control = controls.get((t, own), {})
                ref_e = error_k(control.get("ptat"), trim, t)
                ref_ct = control.get("ctat")
                mark = "†" * (len(notes) + 1)
                if control.get("ptat") is None:
                    why = control.get("rejected")
                    result = (("has no accepted result" + (f" ({why})" if why else ""))
                              + ", so no shift is stated")
                else:
                    result = marked(f"gives PTAT `{control['ptat']:.6f} V` and CTAT "
                                    f"`{fmt(ref_ct, 1, 6)} V`", control)
                notes.append(f"{mark} {t} C, {names[c]}: the {hz[c]:.0f} kHz unit ran on "
                             f"`{run.SOLVERS[own]}`, the nominal column on "
                             f"`{run.SOLVERS[ref]}`. Both shifts are taken against a "
                             f"matched control, the {hz[run.CHOP_S]:.0f} kHz unit rerun "
                             f"on `{run.SOLVERS[own]}`, which {result}.")
            cells_e.append(fmt(diff(e[i], ref_e), 1, 2) + mark)
            cells_ct.append(fmt(diff(ct[i], ref_ct), 1e3, 2) + mark)
        return "/".join(cells_e), "/".join(cells_ct)

    def column(c, t, name):
        """One cell; the nominal column may borrow the baseline's value."""
        x = by.get((c, t), {}).get(name)
        if x is None and c == run.CHOP_S and same:
            x = base.get(t, {}).get(name)
            if x is not None:
                borrowed.add((t, name))
        return x

    def cells(items, t, name, digits):
        return "/".join(fmt(x, 1, digits) + ("*" if i == k and (t, name) in borrowed else "")
                       for i, x in enumerate(items))

    for t in run.TEMPS:
        pt = [column(c, t, "ptat") for c in chops]
        ct = [column(c, t, "ctat") for c in chops]
        e = [error_k(x, trim, t) for x in pt]
        e_shift, ct_shift = shifts(e, ct, t)
        out.append(f"| {t} | {cells(pt, t, 'ptat', 4)} | {cells(e, t, 'ptat', 2)} "
                   f"| {e_shift} | {cells(ct, t, 'ctat', 4)} | {ct_shift} "
                   f"| {'/'.join(model(by.get((c, t), {})) for c in chops)} |")
    for note_line in notes:
        out += ["", note_line]
    if borrowed:
        out += ["", f"`*` nominal-clock value from `{BASELINE.name}`, the rerun having none."]
    if base and not same:
        out += ["", f"No nominal-clock comparison with an earlier run: `{BASELINE.name}` "
                "is of another netlist."]
    elif base:
        out += ["", f"Nominal rerun against `{BASELINE.name}` (its record states this "
                "netlist sha256):", "",
                "| T (C) | PTAT rerun (V) | PTAT baseline (V) | difference (mV) "
                "| CTAT rerun (V) | CTAT baseline (V) | difference (mV) | rerun model |",
                "|---|---|---|---|---|---|---|---|"]
        for t in run.TEMPS:
            b, n = base.get(t, {}), by.get((run.CHOP_S, t), {})
            out.append(f"| {t} | {fmt(n.get('ptat'), 1, 4)} | {fmt(b.get('ptat'), 1, 4)} "
                       f"| {fmt(diff(n.get('ptat'), b.get('ptat')), 1e3, 2)} "
                       f"| {fmt(n.get('ctat'), 1, 4)} | {fmt(b.get('ctat'), 1, 4)} "
                       f"| {fmt(diff(n.get('ctat'), b.get('ctat')), 1e3, 2)} | {model(n)} |")
    missing = [u for u, v in values.items() if v.get("ptat") is None]
    out += ["", "## Units without a result", "",
            "A unit that did not finish is named with its solver message and is "
            "not a pass." if missing else "Every unit finished.", ""]
    if missing:
        out += ["| unit | state | solver message |", "|---|---|---|"]
        for u in missing:
            state, message = unfinished_state(out_dir, u)
            if values[u].get("rejected"):
                state, message = "output not accepted", values[u]["rejected"]
            quoted = f"`{message}`" if message != "-" else "-"
            out.append(f"| `{u.uid}` | {state} | {quoted} |")
    out += ["", "## Supply current, ripple and settling", "",
            "| clock | T (C) | IDD (uA) | PTAT ripple p-p (mV) | CTAT ripple p-p (mV) "
            "| settling (us) | model |", "|---|---|---|---|---|---|---|"]
    for c in chops:
        for t in run.TEMPS:
            w = by.get((c, t), {})
            out.append(f"| {names[c]} | {t} | {fmt(w.get('idd'), 1e6, 2)} "
                       f"| {fmt(w.get('ptat_pp'), 1e3, 2)} | {fmt(w.get('ctat_pp'), 1e3, 2)} "
                       f"| {fmt(settle_us(w, c), 1, 0)} | {model(w)} |")
    out += ["", "No unit is graded. Raw per-unit ngspice output is in "
            f"`{record_id}/stdout.json.gz`; the decks behind accepted results are in "
            f"`{record_id}/selected.json.gz`.", ""]
    return "\n".join(out)


def append(out_dir: Path, record_id: str, text: str, values: dict, streams: dict,
           controls: dict | None = None) -> None:
    """Write records/<ID>.md plus reports, stdout and selected decks under
    records/<ID>/ and refuse to overwrite either."""
    records = HERE / "records"
    md, bundle = records / f"{record_id}.md", records / record_id
    if md.exists() or bundle.exists():
        raise SystemExit(f"record {record_id} already exists; records are append-only")
    bundle.mkdir(parents=True)
    for path in sorted(out_dir.glob("**/report.json")):
        name = "-".join(path.parent.relative_to(out_dir).parts)
        (bundle / f"{name}.report.json.gz").write_bytes(
            gzip.compress(path.read_bytes(), mtime=0))
    (bundle / "stdout.json.gz").write_bytes(
        gzip.compress(json.dumps(streams, sort_keys=True).encode(), mtime=0))
    selected = {u.uid: {"attempt": v["attempt"], **v["evidence"]}
                for u, v in values.items() if "evidence" in v}
    for u, v in values.items():
        if "diagnostic_result" in v:
            selected[u.uid]["diagnostic_result"] = v["diagnostic_result"]
    selected.update(controls or {})
    (bundle / "selected.json.gz").write_bytes(
        gzip.compress(json.dumps(selected, sort_keys=True).encode(), mtime=0))
    md.write_text(text)
    print(md)


def write_record(out_dir: Path, record_id: str) -> None:
    values, streams = collect(out_dir)
    append(out_dir, record_id, markdown(out_dir, values, record_id, streams), values, streams)


def write_sweep_record(out_dir: Path, record_id: str) -> None:
    values, streams = collect(out_dir, run.sweep_units(), verify_allowing_no_stdout_hash)
    controls, control_streams = collect_controls(out_dir, values)
    streams.update(control_streams)
    append(out_dir, record_id, sweep_markdown(out_dir, values, record_id), values, streams,
           {f"control{a}/{u.uid}": {"attempt": a, **controls[u.temp, a]["evidence"]}
            for u, a in needed_controls(values)
            if "evidence" in controls.get((u.temp, a), {})})
