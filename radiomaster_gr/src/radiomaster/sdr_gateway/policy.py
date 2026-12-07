"""TX/RX policy (config/tx_policy.yaml), enforced inside the gateway process."""
from __future__ import annotations

import os
from pathlib import Path

import yaml

from radiomaster.common import paths

DEFAULT_POLICY_FILE = paths.CONFIG / "tx_policy.yaml"


def policy_file() -> Path:
    """RADIOMASTER_TX_POLICY overrides the file (used by tests only)."""
    return Path(os.environ.get("RADIOMASTER_TX_POLICY", DEFAULT_POLICY_FILE))


def _num(v):
    """PyYAML reads '2.0e6' (no exponent sign) as a string: coerce numeric strings."""
    if isinstance(v, dict):
        return {k: _num(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_num(x) for x in v]
    if isinstance(v, str):
        try:
            return float(v)
        except ValueError:
            return v
    return v


def load() -> dict:
    return _num(yaml.safe_load(policy_file().read_text()))


def check_tx(req: dict, pol: dict | None = None) -> list[str]:
    pol = pol or load()
    t = pol["tx"]
    v = []
    f, fs = req["center_freq"], req["sample_rate"]
    ranges = t.get("allowed_ranges_hz") or []
    if not ranges:
        v.append("allow-list is empty: no transmission is authorised (human edits config/tx_policy.yaml)")
    elif not any(lo <= f <= hi for lo, hi in ranges):
        v.append(f"carrier {f/1e6:.4f} MHz outside allowed ranges {[[a/1e6, b/1e6] for a, b in ranges]} MHz")
    if pol.get("conducted_only") and not pol.get("rig_confirmed_conducted"):
        v.append("conducted_only is set but rig_confirmed_conducted is false (human must confirm the load/attenuators)")
    if req["duration_s"] > t["max_duration_s"]:
        v.append(f"duration {req['duration_s']} s > max {t['max_duration_s']} s")
    if req.get("rf_amp") and not t.get("allow_rf_amp"):
        v.append("RF amplifier requested but allow_rf_amp is false")
    if req["if_gain_db"] > t["max_if_gain_db"]:
        v.append(f"IF gain {req['if_gain_db']} dB > max {t['max_if_gain_db']} dB")
    a, b = t["sample_rate_range_hz"]
    if not a <= fs <= b:
        v.append(f"sample rate {fs} outside [{a}, {b}]")
    if req.get("iq_peak") is not None and req["iq_peak"] * req.get("scale", 1.0) > t["max_iq_peak"]:
        v.append(f"I/Q peak {req['iq_peak'] * req.get('scale', 1.0):.3f} > max {t['max_iq_peak']} (use scale < 1)")
    return v


def check_rx(req: dict, pol: dict | None = None) -> list[str]:
    pol = pol or load()
    r = pol["rx"]
    v = []
    if req["duration_s"] > r["max_duration_s"]:
        v.append(f"duration {req['duration_s']} s > max {r['max_duration_s']} s")
    a, b = r["sample_rate_range_hz"]
    if not a <= req["sample_rate"] <= b:
        v.append(f"sample rate {req['sample_rate']} outside [{a}, {b}]")
    a, b = r["freq_range_hz"]
    if not a <= req["center_freq"] <= b:
        v.append(f"frequency {req['center_freq']} outside [{a}, {b}]")
    return v
