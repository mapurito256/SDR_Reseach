"""Audit trail for every MCP tool call.

Each call appends one JSON line to runtime/logs/mcp_audit.jsonl. Results that
are dicts get an `audit_id` field, and artefacts written by a tool record the
same id in their sidecar, so scripts/verify_mcp_usage.py can prove that an
artefact was produced through the MCP server and not by direct execution.
"""
from __future__ import annotations

import functools
import json
import time
import traceback
import uuid
from typing import Any, Callable

from radiomaster.common import paths

_current: dict[str, str] = {}


def current_audit_id() -> str | None:
    return _current.get("id")


def _short(v: Any, n: int = 400) -> Any:
    s = json.dumps(v, default=str)
    return v if len(s) <= n else s[:n] + "...(truncated)"


def _write(rec: dict) -> None:
    paths.LOGS.mkdir(parents=True, exist_ok=True)
    with open(paths.AUDIT_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, default=str) + "\n")


def audited(server: str) -> Callable:
    """Decorator: log the call, attach audit_id, turn exceptions into
    structured errors the agent can act on."""

    def deco(fn: Callable) -> Callable:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            call_id = f"{server}-{uuid.uuid4().hex[:10]}"
            _current["id"] = call_id
            t0 = time.time()
            rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "audit_id": call_id,
                   "server": server, "tool": fn.__name__,
                   "args": {k: _short(v) for k, v in kwargs.items()}}
            try:
                out = fn(*args, **kwargs)
                rec.update(ok=True, seconds=round(time.time() - t0, 3))
                if isinstance(out, dict):
                    out = {**out, "audit_id": call_id}
                    if out.get("ok") is False:
                        rec["ok"] = False
                        rec["error"] = _short(out.get("error"))
                return out
            except Exception as e:  # structured error back to the agent
                rec.update(ok=False, seconds=round(time.time() - t0, 3),
                           error=f"{type(e).__name__}: {e}",
                           trace=traceback.format_exc(limit=3))
                return {"ok": False, "error": f"{type(e).__name__}: {e}", "audit_id": call_id}
            finally:
                _write(rec)
                _current.pop("id", None)

        return wrapper

    return deco


def known_audit_ids() -> set[str]:
    ids: set[str] = set()
    if paths.AUDIT_LOG.exists():
        for line in paths.AUDIT_LOG.read_text(encoding="utf-8").splitlines():
            try:
                ids.add(json.loads(line)["audit_id"])
            except Exception:
                pass
    return ids
