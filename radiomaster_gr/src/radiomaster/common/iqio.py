"""I/Q files: raw little-endian samples + a JSON sidecar (SigMF-like).

<name>.cf32  complex64 interleaved   |  <name>.f32 float32
<name>.cf32.json  {"sample_rate", "center_freq", "datatype", "produced_by", "audit_id", ...}
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np

from radiomaster.common.audit import current_audit_id

DTYPES = {"cf32": np.complex64, "f32": np.float32}


def sidecar(path: Path | str) -> Path:
    return Path(str(path) + ".json")


def write_meta(path: Path | str, sample_rate: float, center_freq: float = 0.0,
               datatype: str = "cf32", produced_by: str = "", **extra) -> dict:
    meta = {"sample_rate": float(sample_rate), "center_freq": float(center_freq),
            "datatype": datatype, "produced_by": produced_by,
            "audit_id": current_audit_id(), "created": time.strftime("%Y-%m-%dT%H:%M:%S"),
            **extra}
    sidecar(path).write_text(json.dumps(meta, indent=2, default=str))
    return meta


def read_meta(path: Path | str) -> dict:
    sc = sidecar(path)
    return json.loads(sc.read_text()) if sc.exists() else {}


def write_iq(path: Path | str, x: np.ndarray, sample_rate: float, center_freq: float = 0.0,
             produced_by: str = "", **extra) -> dict:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    dt = "cf32" if np.iscomplexobj(x) else "f32"
    x.astype(DTYPES[dt]).tofile(path)
    return write_meta(path, sample_rate, center_freq, dt, produced_by, **extra)


def read_iq(path: Path | str, sample_rate: float | None = None, max_samples: int | None = None):
    """Return (samples, meta). sample_rate overrides / supplies a missing sidecar."""
    path = Path(path)
    meta = read_meta(path)
    dt = meta.get("datatype") or ("f32" if path.suffix == ".f32" else "cf32")
    x = np.fromfile(path, dtype=DTYPES[dt], count=-1 if max_samples is None else max_samples)
    if sample_rate is not None:
        meta["sample_rate"] = float(sample_rate)
    if "sample_rate" not in meta:
        raise ValueError(f"{path.name}: no sidecar with sample_rate; pass sample_rate explicitly")
    meta.setdefault("center_freq", 0.0)
    meta["datatype"] = dt
    return x, meta
