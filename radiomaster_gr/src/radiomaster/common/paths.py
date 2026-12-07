"""Filesystem layout of the RadioMaster-GR environment.

Everything is relative to RADIOMASTER_HOME (default: the radiomaster_gr/ dir).
"""
from __future__ import annotations

import os
from pathlib import Path

HOME = Path(os.environ.get("RADIOMASTER_HOME", Path(__file__).resolve().parents[3]))
PROJECT_ROOT = HOME.parent                      # SDR_Research/
CONFIG = HOME / "config"
WORKSPACE = Path(os.environ.get("RADIOMASTER_WORKSPACE", HOME / "workspace"))
RUNTIME = Path(os.environ.get("RADIOMASTER_RUNTIME", HOME / "runtime"))

FLOWGRAPHS = WORKSPACE / "flowgraphs"   # .grc written by gr_design
BUILD = WORKSPACE / "build"             # grcc output (.py)
IQ = WORKSPACE / "iq"                   # .cf32 / .f32 + .json sidecars
PLOTS = WORKSPACE / "plots"
REPORTS = WORKSPACE / "reports"

LOGS = RUNTIME / "logs"
AUDIT_LOG = LOGS / "mcp_audit.jsonl"
HOOK_LOG = LOGS / "hook_denials.jsonl"
TX_REQUESTS = RUNTIME / "tx_requests"
APPROVALS = RUNTIME / "approvals"
INDEX = RUNTIME / "index"


def ensure_dirs() -> None:
    for d in (FLOWGRAPHS, BUILD, IQ, PLOTS, REPORTS, LOGS, TX_REQUESTS, APPROVALS, INDEX):
        d.mkdir(parents=True, exist_ok=True)


def in_workspace(name: str, default_dir: Path) -> Path:
    """Resolve a user-supplied file name. Relative names land in default_dir;
    absolute paths are kept as given."""
    p = Path(name).expanduser()
    return p if p.is_absolute() else (default_dir / p)
