"""Generic PDK discovery.

GENERIC CORE. No PDK path is ever hardcoded into a netlist or a testbench;
everything resolves through this module so the harness runs unchanged on a
developer box, a CI runner, or a fresh agent container. Unlike a
single-PDK harness, this module does not know the PDK's name, model file
names, or variant scheme in advance — those live in ``sim/pdk.json``, a
config file the block author writes once when bootstrapping (see
"EXTENSION POINT" below).

Resolution order (first hit wins):

1. ``<PDK_NAME_UPPER>_PDK_PATH`` -- absolute path to the *variant* directory
   itself, e.g. ``GF180_PDK_PATH=~/.volare/gf180mcuD`` when
   ``sim/pdk.json``'s ``"name"`` is ``"gf180"``.
2. ``PDK_ROOT`` (+ ``PDK``, default from config) -- the conventional
   open_pdks / volare / ciel / OpenLane environment.
3. ``sim/pdk.local.json`` -- machine-local override, git-ignored.
4. ``sim/pdk.json`` -- committed defaults: name, variant, search roots, and
   the relative paths to the files that make a variant directory "valid".
5. Built-in search roots -- volare store, ciel store, common install
   prefixes.

EXTENSION POINT -- ``sim/pdk.json`` (block-authored, not part of this core):

    {
      "name": "gf180",                          // required; drives the
                                                  // <NAME>_PDK_PATH env var
      "default_variant": "gf180mcuD",            // required
      "model_lib": "libs.tech/ngspice/sm141064.ngspice",   // required,
                                                  // relative to the variant
                                                  // dir -- the file
                                                  // corners.py's ``.lib``
                                                  // sections are read from
      "design_include": "libs.tech/ngspice/design.ngspice", // optional --
                                                  // global switches/params
                                                  // included ahead of the
                                                  // model library, if the
                                                  // PDK ships one
      "family_libs": {                           // optional; per
        "cap": "libs.tech/ngspice/cornerCAP.lib" // corners.FAMILIES entry,
      },                                         // the corner library its
                                                  // .lib sections live in
                                                  // (a PDK that splits corners
                                                  // across one file per
                                                  // device family); a family
                                                  // with no entry reads
                                                  // model_lib
      "osdi": ["libs.tech/ngspice/osdi/x.osdi"], // optional; Verilog-A
                                                  // compact-model modules the
                                                  // corner libraries need,
                                                  // loaded by
                                                  // runner.compose_deck
      "version_file": ".fetched-version",        // optional (default
                                                  // "SOURCES"); the install
                                                  // file naming its revision
      "search_roots": ["/extra/pdk/store"]       // optional, prepended to
                                                  // the built-in roots
    }

Every configured library and OSDI module must exist for a candidate
directory to count as the variant (:func:`_is_valid_variant_dir`), so a
half-installed PDK is refused at resolution, the first missing file named,
rather than at the first simulation. Keys starting with ``_`` are
commentary; any other unknown key is a :class:`PdkConfigError` (a
misspelt ``family_libs`` would otherwise silently fall back to ``model_lib``
for every family).

A block with PDK-specific derived properties -- gf180-sar-adc's
``Pdk.mim_stack`` / ``Pdk.mim_subckt()``, which map a variant to the metal
pair its MIM capacitor model sits between -- adds them by subclassing
:class:`Pdk` or wrapping :func:`find_pdk`'s result, not by editing this
module. That is exactly the kind of block-specific derived data this core
has no way to know in advance.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path

HARNESS_DIR = Path(__file__).resolve().parent
SIM_DIR = HARNESS_DIR.parent
REPO_ROOT = SIM_DIR.parent

CONFIG_FILENAME = "pdk.json"
LOCAL_CONFIG_FILENAME = "pdk.local.json"

#: Config keys this module reads. Anything else not prefixed with ``_`` is a
#: typo and is refused rather than silently ignored.
CONFIG_KEYS = (
    "name",
    "variant",
    "default_variant",
    "model_lib",
    "family_libs",
    "osdi",
    "version_file",
    "design_include",
    "search_roots",
)

# Search roots used when nothing else pins the PDK down. Each is a directory
# expected to *contain* variant directories.
BUILTIN_SEARCH_ROOTS: tuple[str, ...] = (
    "~/.volare",
    "~/.ciel",
    "/usr/share/pdk",
    "/usr/local/share/pdk",
    "~/share/pdk",
    "/opt/pdk",
)

INSTALL_HINT = """\
PDK not found (or sim/pdk.json is not configured yet).

sim/pdk.json must name the PDK and the model file this harness resolves
paths against, e.g.:

    {
      "name": "<pdk-name>",
      "default_variant": "<variant>",
      "model_lib": "path/relative/to/the/variant/dir/models.ngspice"
    }

Once configured, point the harness at an install with one of:

    export <NAME>_PDK_PATH=/path/to/<variant>       # exact variant dir
    # or the conventional pair:
    export PDK_ROOT=/path/to/pdk-root
    export PDK=<variant>

...or commit-free machine-local config in sim/pdk.local.json (same shape as
sim/pdk.json; local wins on every key).
"""


class PdkConfigError(RuntimeError):
    """``sim/pdk.json`` is missing a key this module cannot proceed without."""


class PdkNotFound(RuntimeError):
    """Raised when no usable PDK install can be located."""


@dataclass(frozen=True)
class Pdk:
    """A located PDK install."""

    name: str            # e.g. "gf180" -- from sim/pdk.json's "name"
    path: Path            # the resolved variant directory
    variant: str          # e.g. "gf180mcuD"
    source: str           # how it was found (for provenance)
    model_lib_rel: str    # relative path to the model .lib file, from config
    design_include_rel: str | None = None
    #: Optional per-family corner libraries (``sim/pdk.json`` ``family_libs``):
    #: ``corners.FAMILIES`` name -> path relative to the variant dir. A family
    #: with no entry reads its sections from ``model_lib``.
    family_libs_rel: dict[str, str] = field(default_factory=dict)
    #: Optional OSDI (compiled Verilog-A compact-model) modules, relative to
    #: the variant dir, that the corner libraries' models need.
    osdi_rel: tuple[str, ...] = ()
    #: Install file naming the revision :attr:`version` reports.
    version_file: str = "SOURCES"

    @property
    def model_lib(self) -> Path:
        """Model ``.lib`` file. ``corners.py`` sections are read from here."""
        return self.path / self.model_lib_rel

    def family_lib(self, family: str) -> Path:
        """Corner library whose ``.lib`` sections family ``family`` reads.

        ``sim/pdk.json`` ``family_libs[family]`` when configured, else
        :attr:`model_lib`` -- so a single-file PDK needs no ``family_libs``.
        """
        return self.path / self.family_libs_rel.get(family, self.model_lib_rel)

    @property
    def osdi_modules(self) -> tuple[Path, ...]:
        """OSDI modules to load ahead of the corner libraries, in order."""
        return tuple(self.path / rel for rel in self.osdi_rel)

    @property
    def design_include(self) -> Path | None:
        """Global switches/params include, if the PDK config names one."""
        return (self.path / self.design_include_rel) if self.design_include_rel else None

    @property
    def version(self) -> str:
        """Best-effort install revision, if the PDK records it in ``version_file``."""
        marker = self.path / self.version_file
        if marker.is_file():
            text = marker.read_text().strip()
            if text:
                return text.splitlines()[0].strip()
        return "unknown"

    def required_files(self) -> list[Path]:
        """Every file the config says a complete install must contain: the
        default model library, each family library and each OSDI module."""
        files = [self.model_lib]
        files += [self.path / rel for fam, rel in sorted(self.family_libs_rel.items())
                  if rel != self.model_lib_rel]
        files += list(self.osdi_modules)
        return files

    def provenance(self) -> dict:
        return {
            "name": self.name,
            "path": str(self.path),
            "variant": self.variant,
            "version": self.version,
            "discovered_via": self.source,
            "family_libs": dict(self.family_libs_rel),
            "osdi": list(self.osdi_rel),
        }


def _expand(path: str) -> Path:
    """Expand ``~``/``$VAR``, then anchor to an absolute, lexically normalized path.

    The result is relative to the cwd at discovery time, never the cwd of a
    later simulator subprocess (which runs in its own workdir). Uses
    ``os.path.abspath`` semantics: ``..``/``.`` are collapsed textually and
    symlinks are NOT resolved, so a symlinked install keeps its spelling.
    """
    return Path(os.path.abspath(os.path.expandvars(os.path.expanduser(path))))


def _relative_path(value, key: str, config_path: Path) -> str:
    if not isinstance(value, str) or not value.strip() or Path(value).is_absolute():
        raise PdkConfigError(
            f"{config_path}: {key!r} must be a non-blank path relative to the variant "
            f"directory, got {value!r}"
        )
    return value.strip()


def _validate_config(config: dict, config_path: Path) -> dict:
    """Shape-check the optional keys this module reads beyond the required
    pair, refusing unknown keys so a misspelling cannot fall back silently."""
    for key in config:
        if not key.startswith("_") and key not in CONFIG_KEYS:
            raise PdkConfigError(
                f"{config_path}: unknown key {key!r}; supported: {', '.join(CONFIG_KEYS)} "
                "(prefix commentary keys with '_')"
            )
    family_libs = config.get("family_libs", {})
    if not isinstance(family_libs, dict):
        raise PdkConfigError(
            f"{config_path}: 'family_libs' must be an object mapping a device family to a "
            f"library path, got {type(family_libs).__name__}"
        )
    config["family_libs"] = {
        str(fam): _relative_path(rel, f"family_libs[{fam!r}]", config_path)
        for fam, rel in family_libs.items()
    }
    osdi = config.get("osdi", [])
    if not isinstance(osdi, (list, tuple)):
        raise PdkConfigError(
            f"{config_path}: 'osdi' must be an array of module paths, got {type(osdi).__name__}"
        )
    config["osdi"] = tuple(
        _relative_path(rel, f"osdi[{i}]", config_path) for i, rel in enumerate(osdi)
    )
    if "version_file" in config:
        config["version_file"] = _relative_path(config["version_file"], "version_file", config_path)
    return config


def _load_config(sim_dir: Path) -> dict:
    """Merge ``sim/pdk.json`` with ``sim/pdk.local.json`` (local wins)."""
    config: dict = {}
    for name in (CONFIG_FILENAME, LOCAL_CONFIG_FILENAME):
        candidate = sim_dir / name
        if candidate.is_file():
            try:
                loaded = json.loads(candidate.read_text())
            except json.JSONDecodeError as exc:  # pragma: no cover - config typo
                raise PdkConfigError(f"{candidate} is not valid JSON: {exc}") from exc
            if not isinstance(loaded, dict):
                raise PdkConfigError(f"{candidate} must contain a JSON object")
            config.update(loaded)
    return _validate_config(config, sim_dir / CONFIG_FILENAME)


def _require_config(config: dict, key: str, path_hint: Path) -> str:
    value = config.get(key)
    if not value:
        raise PdkConfigError(
            f"{path_hint / CONFIG_FILENAME}: missing required key {key!r}.\n\n" + INSTALL_HINT
        )
    return value


def _missing_files(config: dict, path: Path) -> list[str]:
    """Configured libraries / OSDI modules absent under ``path`` (relative names)."""
    required = [config["model_lib"], *config.get("family_libs", {}).values(),
                *config.get("osdi", ())]
    missing = []
    for rel in required:
        if rel not in missing and not (path / rel).is_file():
            missing.append(rel)
    return missing


def _is_valid_variant_dir(path: Path, config: dict) -> bool:
    """Does ``path`` carry every library and OSDI module the config names?"""
    return not _missing_files(config, path)


def _make_pdk(config: dict, path: Path, variant: str, source: str) -> Pdk:
    return Pdk(
        name=config["name"], path=path, variant=variant, source=source,
        model_lib_rel=config["model_lib"],
        design_include_rel=config.get("design_include"),
        family_libs_rel=dict(config.get("family_libs", {})),
        osdi_rel=tuple(config.get("osdi", ())),
        version_file=config.get("version_file", "SOURCES"),
    )


def find_pdk(sim_dir: Path | None = None) -> Pdk:
    """Locate a PDK install, or raise :class:`PdkNotFound` / :class:`PdkConfigError`."""
    sim_dir = sim_dir or SIM_DIR
    config = _load_config(sim_dir)

    name = _require_config(config, "name", sim_dir)
    _require_config(config, "model_lib", sim_dir)  # required: the default family library
    variant = os.environ.get("PDK") or config.get("variant") or config.get("default_variant")
    if not variant:
        raise PdkConfigError(
            f"{sim_dir / CONFIG_FILENAME}: missing 'default_variant' (or set $PDK)."
        )

    env_var = f"{name.upper()}_PDK_PATH"
    direct = os.environ.get(env_var)
    if direct:
        path = _expand(direct)
        missing = _missing_files(config, path)
        if missing:
            raise PdkNotFound(
                f"${env_var}={direct} is not a complete {name} variant directory; missing:\n  "
                + "\n  ".join(str(path / rel) for rel in missing) + "\n\n" + INSTALL_HINT
            )
        return _make_pdk(config, path, path.name, env_var)

    tried: list[str] = []
    pdk_root = os.environ.get("PDK_ROOT")
    if pdk_root:
        tried.append((_expand(pdk_root), "PDK_ROOT"))
    roots = [(str(r), f"search_root:{r}") for r in (config.get("search_roots") or ())]
    roots += [(r, f"search_root:{r}") for r in BUILTIN_SEARCH_ROOTS]
    tried += [(_expand(r), source) for r, source in roots]

    looked: list[str] = []
    for root, source in tried:
        path = root / variant
        missing = _missing_files(config, path)
        if not missing:
            return _make_pdk(config, path, variant, source)
        if path.is_dir():
            looked.append(f"{path} (found, but missing {', '.join(missing)})")
        else:
            looked.append(str(path))

    raise PdkNotFound(
        "Looked for %s variant %r in:\n  %s\n\n%s"
        % (name, variant, "\n  ".join(looked), INSTALL_HINT)
    )

