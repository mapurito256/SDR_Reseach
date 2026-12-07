"""Verification gates.

Gate 1 (simulation) and Gate 3 (hardware-in-the-loop) both test a metrics
vector against a protocol profile. Gate 3 additionally compares the measured
vector with the emulator's prediction (tolerances are PROVISIONAL: the
architecture document leaves epsilon to bench calibration).

Thresholds for fm_stereo_co come from References_docs/Pipeline_FM_Estereo_SDR_Colombia
(PTNRS-FM + ITU-R BS.450-4)."""
from __future__ import annotations

PROFILES: dict[str, dict] = {
    "fm_stereo_co": {
        "source": "Pipeline_FM_Estereo_SDR_Colombia, Cuadro 1 (PTNRS-FM 5.1.2, 5.1.5; BS.450-4 2.2.2)",
        "checks": [
            ("p999_deviation_hz", "<=", 75_000, "max deviation |Δf| ≤ 75 kHz"),
            ("pilot_level_pct", "between", (8.0, 10.0), "pilot 8–10 % of max deviation"),
            ("pilot_freq_hz", "between", (18_998.0, 19_002.0), "pilot 19 kHz ± 2 Hz"),
            ("residual_38k_pct", "<=", 1.0, "38 kHz residual ≤ 1 %"),
            ("occupied_bw_99_hz", "<=", 256_000, "occupied BW ≤ 256 kHz"),
            ("iq_peak_abs", "<=", 1.0, "no I/Q clipping in the TX waveform (|x| ≤ 1)", "tx"),
        ],
        "not_checked": ["pilot/subcarrier phase ±3° (not measured yet)",
                        "audio response, distortion, unwanted emissions (need instruments)"],
    },
    "fm_mono": {
        "source": "PTNRS-FM 5.1.2 (deviation)",
        "checks": [
            ("p999_deviation_hz", "<=", 75_000, "max deviation |Δf| ≤ 75 kHz"),
            ("occupied_bw_99_hz", "<=", 200_000, "occupied BW ≤ 200 kHz"),
            ("iq_peak_abs", "<=", 1.0, "no I/Q clipping in the TX waveform", "tx"),
        ],
        "not_checked": [],
    },
    "generic_iq": {
        "source": "basic sanity",
        "checks": [("peak_abs", "<=", 1.0, "no I/Q clipping in the TX waveform", "tx"),
                   ("power_dbfs", ">=", -60.0, "signal present (> -60 dBFS)")],
        "not_checked": ["protocol-specific checks"],
    },
}

# Gate 3: |measured - predicted| tolerances (PROVISIONAL, calibrate on the bench)
HIL_TOLERANCE = {"p999_deviation_hz": ("rel", 0.10), "pilot_level_pct": ("abs", 1.0),
                 "occupied_bw_99_hz": ("rel", 0.20), "residual_38k_pct": ("abs", 0.5)}


def _test(val, op, ref) -> bool:
    if val is None:
        return False
    if op == "<=":
        return val <= ref
    if op == ">=":
        return val >= ref
    if op == "between":
        return ref[0] <= val <= ref[1]
    raise ValueError(op)


def evaluate(metrics: dict, profile: str, predicted: dict | None = None, stage: str = "rx") -> dict:
    """stage='tx': metrics of the waveform to transmit (clipping checks apply).
    stage='rx': metrics after the (virtual or real) channel (TX-only checks skipped)."""
    if profile not in PROFILES:
        raise KeyError(f"unknown profile '{profile}'. Available: {list(PROFILES)}")
    prof = PROFILES[profile]
    results, diag = [], []
    for chk in prof["checks"]:
        key, op, ref, desc = chk[:4]
        if len(chk) > 4 and chk[4] == "tx" and stage != "tx":
            continue
        val = metrics.get(key)
        ok = _test(val, op, ref)
        results.append({"metric": key, "value": val, "rule": f"{op} {ref}", "pass": ok, "requirement": desc})
        if not ok:
            diag.append(f"{desc}: measured {key}={val}" if val is not None else f"{key} missing from metrics")
    hil = []
    if predicted:
        for key, (mode, tol) in HIL_TOLERANCE.items():
            m, p = metrics.get(key), predicted.get(key)
            if m is None or p is None:
                continue
            err = abs(m - p) / abs(p) if (mode == "rel" and p) else abs(m - p)
            ok = err <= tol
            hil.append({"metric": key, "measured": m, "predicted": p, "error": round(err, 4),
                        "tolerance": f"{mode} {tol}", "pass": ok})
            if not ok:
                diag.append(f"RF vs emulator mismatch on {key}: measured {m}, predicted {p}")
    passed = all(r["pass"] for r in results) and all(h["pass"] for h in hil)
    return {"ok": True, "gate": "gate3_hil" if predicted else "gate1_sim", "profile": profile, "stage": stage,
            "passed": passed, "checks": results, "hil_comparison": hil,
            "diagnostics": diag, "not_checked": prof["not_checked"], "thresholds_source": prof["source"],
            "next": ("proceed" if passed else "send diagnostics to the Planner (re-plan)")}
