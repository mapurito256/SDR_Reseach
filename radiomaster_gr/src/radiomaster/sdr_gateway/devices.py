"""SDR device discovery (SoapySDR + hackrf_info), run by the gateway only."""
from __future__ import annotations

import re
import subprocess


def _run(cmd: list[str], timeout: float = 15.0) -> str:
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return (r.stdout or "") + (r.stderr or "")
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        return f"ERROR {e}"


def list_devices() -> dict:
    soapy_raw = _run(["SoapySDRUtil", "--find"])
    devices, cur = [], None
    for line in soapy_raw.splitlines():
        if line.startswith("Found device"):
            cur = {}
            devices.append(cur)
        elif cur is not None and "=" in line:
            k, _, v = line.strip().partition("=")
            cur[k.strip()] = v.strip()
    hackrf = _run(["hackrf_info"])
    hk = []
    for block in hackrf.split("Index:")[1:]:
        sn = re.search(r"Serial number:\s*(\S+)", block)
        bd = re.search(r"Board ID Number:.*\((.*)\)", block)
        fw = re.search(r"Firmware Version:\s*(.*)", block)
        hk.append({"serial": sn.group(1) if sn else None, "board": bd.group(1) if bd else None,
                   "firmware": fw.group(1).strip() if fw else None})
    busy = "Resource busy" in hackrf or "HACKRF_ERROR_BUSY" in hackrf
    return {"soapy_devices": devices, "hackrf": hk, "hackrf_busy": busy,
            "default_device_args": "hackrf=0" if hk else None}
