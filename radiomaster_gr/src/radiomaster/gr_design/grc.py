"""GNU Radio Companion (GRC) layer: block catalogue, flowgraph specs -> .grc,
validation and compilation. Uses GNU Radio's own GRC core (the same code
grcc and gnuradio-companion use), so validation matches what GRC would say.

Flowgraph spec (JSON-friendly, what agents write):

{
  "name": "fm_stereo_tone",                 # file stem + top-block id
  "title": "optional title",
  "variables": {"samp_rate": 480000},       # GRC 'variable' blocks
  "blocks": [
    {"name": "src", "id": "analog_sig_source_x",
     "params": {"type": "float", "freq": 1000, "amp": 0.5}},
    ...
  ],
  "connections": [["src", 0, "snk", 0], "a:0 -> b:0", ...],
  "options": {"generate_options": "no_gui", "run_options": "run"}  # optional
}
"""
from __future__ import annotations

import ast
import functools
import re
import subprocess
from pathlib import Path
from typing import Any

import yaml

from radiomaster.common import paths
from radiomaster.common.hw import is_hw_block

FILE_DTYPES = {"file_open", "file_save"}
_IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
HW_NOTE = ("flowgraph contains hardware blocks: designing, validating and compiling it is "
           "allowed (hand-off to the human / GNU Radio Companion), but run_flowgraph and "
           "start_flowgraph refuse it. Agents reach the radio only through sdr_gateway.")


def _is_symbol_block(block_id: str) -> bool:
    """GRC blocks whose name becomes a Python symbol usable in expressions
    (variable, variable_*, parameter)."""
    return block_id == "parameter" or block_id.startswith("variable")


def _expr_names(s: str) -> set[str]:
    """Names referenced by a Python expression (empty if it is not one, e.g. an absolute path)."""
    try:
        tree = ast.parse(s, mode="eval")
    except SyntaxError:
        return set()
    return {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}


# --------------------------------------------------------------------------- platform
@functools.lru_cache(maxsize=1)
def platform():
    from gnuradio import gr
    from gnuradio.grc.core.platform import Platform

    p = Platform(name="RadioMaster-GR", prefs=gr.prefs(), version=gr.version(),
                 version_parts=(gr.major_version(), gr.api_version(), gr.minor_version()))
    p.build_library()
    return p


def gr_version() -> str:
    from gnuradio import gr
    return gr.version()


# --------------------------------------------------------------------------- catalogue
def _label(b) -> str:
    return getattr(b, "label", "") or ""


def _category(b) -> str:
    c = getattr(b, "category", None) or []
    return "/".join(c) if isinstance(c, (list, tuple)) else str(c)


def search_blocks(query: str = "", category: str = "", limit: int = 40) -> list[dict]:
    q = query.lower().split()
    out = []
    for key, b in platform().blocks.items():
        if key in ("options",):
            continue
        hay = f"{key} {_label(b)} {_category(b)}".lower()
        if q and not all(t in hay for t in q):
            continue
        if category and category.lower() not in _category(b).lower():
            continue
        out.append({"id": key, "label": _label(b), "category": _category(b),
                    "hardware": is_hw_block(key)})
    out.sort(key=lambda d: (len(d["id"]), d["id"]))
    return out[:limit]


def block_info(block_id: str) -> dict:
    b = platform().blocks.get(block_id)
    if b is None:
        close = [d["id"] for d in search_blocks(block_id.replace("_", " "), limit=8)]
        raise KeyError(f"unknown block id '{block_id}'. Similar: {close}")
    params = []
    for d in b.parameters_data:
        if d["id"] in ("alias", "affinity", "minoutbuf", "maxoutbuf", "comment", "id"):
            continue
        params.append({k: d.get(k) for k in ("id", "label", "dtype", "default", "options",
                                              "option_labels", "hide") if d.get(k) is not None})

    def ports(data):
        return [{k: p.get(k) for k in ("id", "label", "domain", "dtype", "vlen", "multiplicity",
                                       "optional") if p.get(k) is not None} for p in data]

    doc = getattr(b, "documentation", {}) or {}
    doc_txt = doc.get("") if isinstance(doc, dict) else str(doc)
    return {"id": block_id, "label": _label(b), "category": _category(b),
            "hardware": is_hw_block(block_id), "params": params,
            "inputs": ports(b.inputs_data), "outputs": ports(b.outputs_data),
            "templates_imports": (getattr(b, "templates", {}) or {}).get("imports"),
            "documentation": (doc_txt or "")[:1500]}


# --------------------------------------------------------------------------- spec -> grc
def _param_dtype(block_id: str, pid: str) -> str | None:
    b = platform().blocks.get(block_id)
    if b is None:
        return None
    for d in b.parameters_data:
        if d["id"] == pid:
            return d.get("dtype")
    return None


def _fmt_value(block_id: str, pid: str, v: Any, variables: set[str]) -> str:
    """Spec values -> GRC expression strings. File params: a quoted string or an
    expression that references a flowgraph symbol (variable / parameter block,
    e.g. `wav_path` or `out_dir + '/x.cf32'`) is kept verbatim; any other value is
    a file name: relative names go to workspace/iq, absolute ones are kept, and
    both are quoted as Python strings."""
    dtype = _param_dtype(block_id, pid)
    if dtype in FILE_DTYPES:
        s = str(v).strip()
        if not s:
            return "''"
        if s.startswith(("'", '"')) or _expr_names(s) & variables:
            return s
        return repr(str(paths.in_workspace(s, paths.IQ)))
    if isinstance(v, bool):
        return "True" if v else "False"
    if isinstance(v, (list, tuple)):
        return repr(list(v))
    return str(v)


def _parse_conn(c) -> list[str]:
    if isinstance(c, str):
        m = re.match(r"^\s*(\w+)\s*:\s*(\w+)\s*->\s*(\w+)\s*:\s*(\w+)\s*$", c)
        if not m:
            raise ValueError(f"bad connection '{c}', use 'src:0 -> dst:0'")
        return list(m.groups())
    if isinstance(c, dict):
        return [c["src"], str(c.get("src_port", 0)), c["dst"], str(c.get("dst_port", 0))]
    if len(c) == 4:
        return [str(c[0]), str(c[1]), str(c[2]), str(c[3])]
    raise ValueError(f"bad connection {c!r}")


def spec_to_grc_dict(spec: dict) -> dict:
    from gnuradio import gr

    name = spec.get("name") or "flowgraph"
    if not _IDENT.match(name):
        raise ValueError(f"flowgraph name '{name}' must be a Python identifier")
    variables = dict(spec.get("variables") or {})
    var_names = set(variables) | {b["name"] for b in spec.get("blocks") or []
                                  if _is_symbol_block(b.get("id", ""))}
    opts = {"id": name, "title": spec.get("title", name), "generate_options": "no_gui",
            "run_options": "run", "output_language": "python",
            "author": "RadioMaster-GR agent", "description": spec.get("description", "")}
    opts.update(spec.get("options") or {})

    blocks, y = [], 120
    for vname, val in variables.items():
        blocks.append({"name": vname, "id": "variable", "parameters": {"value": str(val)},
                       "states": {"coordinate": [8, y], "rotation": 0, "state": "enabled"}})
        y += 70
    for i, b in enumerate(spec.get("blocks") or []):
        bid, bname = b["id"], b["name"]
        if bid not in platform().blocks:
            info = search_blocks(bid.replace("_", " "), limit=6)
            raise KeyError(f"block '{bname}': unknown id '{bid}'. Similar: {[d['id'] for d in info]}")
        params = {k: _fmt_value(bid, k, v, var_names) for k, v in (b.get("params") or {}).items()}
        blocks.append({"name": bname, "id": bid, "parameters": params,
                       "states": {"coordinate": [220 + 200 * (i % 5), 120 + 140 * (i // 5)],
                                  "rotation": 0, "state": b.get("state", "enabled")}})
    conns = [_parse_conn(c) for c in spec.get("connections") or []]
    return {"options": {"parameters": opts,
                        "states": {"coordinate": [8, 8], "rotation": 0, "state": "enabled"}},
            "blocks": blocks, "connections": conns,
            "metadata": {"file_format": 1, "grc_version": gr.version()}}


def grc_path(name_or_path: str) -> Path:
    p = Path(name_or_path)
    if p.suffix != ".grc":
        p = p.with_suffix(".grc")
    return paths.in_workspace(str(p), paths.FLOWGRAPHS)


def write_spec(spec: dict) -> Path:
    paths.ensure_dirs()
    d = spec_to_grc_dict(spec)
    out = grc_path(spec.get("name") or "flowgraph")
    out.write_text(yaml.safe_dump(d, sort_keys=False))
    return out


# --------------------------------------------------------------------------- load / validate
def load(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"{path} not found")
    fg = platform().make_flow_graph(str(path))
    fg.validate()
    return fg


def summarize(fg, path: Path) -> dict:
    blocks, hw = [], []
    for b in fg.blocks:
        if b.key == "options":
            continue
        params = {}
        for pid, p in b.params.items():
            if pid in ("alias", "affinity", "minoutbuf", "maxoutbuf", "comment", "id"):
                continue
            try:
                default = p.default
            except Exception:
                default = None
            if p.get_value() not in ("", None) and str(p.get_value()) != str(default):
                params[pid] = p.get_value()
        blocks.append({"name": b.name, "id": b.key, "enabled": b.enabled, "params": params})
        if is_hw_block(b.key) and b.enabled:
            hw.append(b.name)
    conns = [[c.source_block.name, c.source_port.key, c.sink_block.name, c.sink_port.key]
             for c in fg.connections]
    errors = [str(e) for e in fg.iter_error_messages()]
    opts = fg.get_option("generate_options") if hasattr(fg, "get_option") else None
    out = {"path": str(path), "valid": fg.is_valid(), "errors": errors,
           "generate_options": opts, "blocks": blocks, "connections": conns,
           "hardware_blocks": hw}
    if hw:
        out["hardware_note"] = HW_NOTE
    return out


def file_sinks(fg) -> list[dict]:
    """File sink outputs (path, item type) after evaluation, for sidecars."""
    out = []
    for b in fg.blocks:
        if b.key == "blocks_file_sink" and b.enabled:
            try:
                f = b.params["file"].get_evaluated()
            except Exception:
                f = b.params["file"].get_value()
            out.append({"block": b.name, "file": str(f), "type": b.params["type"].get_value()})
    return out


def evaluated_var(fg, name: str):
    for b in fg.blocks:
        if b.name == name:
            try:
                return b.params["value"].get_evaluated()
            except Exception:
                return None
    return None


def set_params(path: Path, block_name: str, params: dict) -> None:
    d = yaml.safe_load(path.read_text())
    var_names = {b["name"] for b in d["blocks"] if _is_symbol_block(b["id"])}
    for b in d["blocks"]:
        if b["name"] == block_name:
            key = "value" if b["id"] == "variable" else None
            for k, v in params.items():
                k2 = key if (key and k in ("value", block_name)) else k
                b.setdefault("parameters", {})[k2] = _fmt_value(b["id"], k2, v, var_names)
            break
    else:
        if block_name == "options":
            d["options"]["parameters"].update({k: str(v) for k, v in params.items()})
        else:
            raise KeyError(f"no block named '{block_name}' in {path.name}")
    path.write_text(yaml.safe_dump(d, sort_keys=False))


def compile_grc(path: Path) -> Path:
    paths.ensure_dirs()
    r = subprocess.run(["grcc", "-o", str(paths.BUILD), str(path)],
                       capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"grcc failed: {(r.stderr or r.stdout)[-1500:]}")
    fg_id = yaml.safe_load(path.read_text())["options"]["parameters"]["id"]
    py = paths.BUILD / f"{fg_id}.py"
    if not py.exists():
        raise RuntimeError(f"grcc reported success but {py.name} was not produced")
    return py
