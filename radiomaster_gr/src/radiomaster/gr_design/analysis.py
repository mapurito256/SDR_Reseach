"""Signal analysis on I/Q files (numpy/scipy). Used by the Emulator (Gate 1)
and by the HIL analyst on real captures (Gate 3)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy import signal as sps

from radiomaster.common import iqio, paths


def _db(x):
    return 10 * np.log10(np.maximum(x, 1e-30))


def _welch(x, fs, nperseg=8192):
    nperseg = int(min(nperseg, max(256, len(x) // 8)))
    f, p = sps.welch(x, fs=fs, nperseg=nperseg, return_onesided=not np.iscomplexobj(x),
                     scaling="density", detrend=False)
    if np.iscomplexobj(x):
        f, p = np.fft.fftshift(f), np.fft.fftshift(p)
    return f, p


def occupied_bw(f, p, frac=0.99):
    c = np.cumsum(p)
    c /= c[-1]
    lo = f[np.searchsorted(c, (1 - frac) / 2)]
    hi = f[min(np.searchsorted(c, 1 - (1 - frac) / 2), len(f) - 1)]
    return float(hi - lo), float(lo), float(hi)


def iq_summary(path: str, sample_rate: float | None = None, skip_s: float = 0.0,
               max_seconds: float = 5.0) -> dict:
    x, meta = iqio.read_iq(paths.in_workspace(path, paths.IQ), sample_rate)
    fs = meta["sample_rate"]
    x = x[int(skip_s * fs): int((skip_s + max_seconds) * fs)]
    if len(x) < 1024:
        raise ValueError(f"only {len(x)} samples after skip; need >= 1024")
    pk = float(np.max(np.abs(x)))
    pw = float(np.mean(np.abs(x) ** 2))
    out = {"file": str(path), "sample_rate": fs, "center_freq": meta.get("center_freq", 0.0),
           "num_samples": int(len(x)), "duration_s": round(len(x) / fs, 4),
           "power_dbfs": round(float(_db(pw)), 2), "peak_abs": round(pk, 4),
           "clipping_risk": pk >= 0.99, "produced_by": meta.get("produced_by"),
           "source_audit_id": meta.get("audit_id")}
    if np.iscomplexobj(x):
        f, p = _welch(x, fs)
        bw, lo, hi = occupied_bw(f, p)
        floor = float(np.median(_db(p)))
        idx, _ = sps.find_peaks(_db(p), height=floor + 10, distance=max(1, len(p) // 64))
        idx = idx[np.argsort(_db(p)[idx])[::-1][:6]]
        out.update(occupied_bw_99_hz=round(bw), occupied_band_hz=[round(lo), round(hi)],
                   noise_floor_db=round(floor, 1),
                   peaks=[{"offset_hz": round(float(f[i])), "abs_freq_hz": round(float(f[i]) + out["center_freq"]),
                           "level_db": round(float(_db(p[i])), 1)} for i in idx],
                   dc_offset=round(float(abs(np.mean(x))), 5))
    return out


def _tone_amp(x, fs, f0, search=60.0):
    """Amplitude of a sinusoid near f0 in a real signal (flat-top window)."""
    w = sps.windows.flattop(len(x))
    X = np.fft.rfft(x * w)
    f = np.fft.rfftfreq(len(x), 1 / fs)
    band = (f > f0 - search) & (f < f0 + search)
    if not band.any():
        return 0.0, f0
    i = np.argmax(np.abs(X) * band)
    return float(2 * np.abs(X[i]) / np.sum(w)), float(f[i])


def fm_metrics(path: str, sample_rate: float | None = None, max_dev_ref_hz: float = 75e3,
               skip_s: float = 0.05, analyze_s: float = 1.0) -> dict:
    """FM broadcast metrics from complex baseband centred on the carrier.

    peak deviation (max and 99.9 percentile), pilot level (% of max_dev_ref),
    38 kHz residual (%), occupied BW 99 %, MPX spectrum peaks.
    Stereo pilot/subcarrier phase is NOT measured yet (reported as None)."""
    x, meta = iqio.read_iq(paths.in_workspace(path, paths.IQ), sample_rate)
    if not np.iscomplexobj(x):
        raise ValueError("fm_metrics needs complex I/Q (cf32)")
    fs = meta["sample_rate"]
    x = x[int(skip_s * fs): int((skip_s + analyze_s) * fs)]
    if len(x) < int(0.05 * fs):
        raise ValueError("capture too short for FM metrics (need >= 50 ms after skip)")
    inst_f = np.angle(x[1:] * np.conj(x[:-1])) * fs / (2 * np.pi)     # MPX in Hz of deviation
    inst_f -= np.mean(inst_f)                                          # remove carrier offset
    if fs > 4 * 60e3:   # low-pass at 60 kHz before peak stats to reject out-of-band noise
        sos = sps.butter(8, 60e3, fs=fs, output="sos")
        mpx = sps.sosfiltfilt(sos, inst_f)
    else:
        mpx = inst_f
    pilot_amp, pilot_f = _tone_amp(mpx, fs, 19e3)
    res38_amp, res38_f = _tone_amp(mpx, fs, 38e3, search=10.0)
    f, p = _welch(x, fs)
    bw, lo, hi = occupied_bw(f, p)
    fm, pm = _welch(mpx, fs, nperseg=16384)
    pk_idx, _ = sps.find_peaks(_db(pm), height=np.median(_db(pm)) + 20, distance=20)
    pk_idx = pk_idx[np.argsort(pm[pk_idx])[::-1][:8]]
    return {"file": str(path), "sample_rate": fs, "analyzed_s": round(len(x) / fs, 3),
            "carrier_offset_hz": round(float(np.mean(np.angle(x[1:] * np.conj(x[:-1]))) * fs / (2 * np.pi)), 1),
            "peak_deviation_hz": round(float(np.max(np.abs(mpx)))),
            "p999_deviation_hz": round(float(np.percentile(np.abs(mpx), 99.9))),
            "pilot_freq_hz": round(pilot_f, 1),
            "pilot_level_pct": round(100 * pilot_amp / max_dev_ref_hz, 2),
            "residual_38k_pct": round(100 * res38_amp / max_dev_ref_hz, 3),
            "pilot_subcarrier_phase_deg": None,
            "occupied_bw_99_hz": round(bw),
            "mpx_peaks_hz": sorted(round(float(fm[i])) for i in pk_idx),
            "iq_peak_abs": round(float(np.max(np.abs(x))), 4),
            "source_audit_id": meta.get("audit_id")}


def plot(path: str, sample_rate: float | None = None, kind: str = "psd", name: str | None = None,
         max_seconds: float = 2.0) -> dict:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    x, meta = iqio.read_iq(paths.in_workspace(path, paths.IQ), sample_rate)
    fs = meta["sample_rate"]
    x = x[: int(max_seconds * fs)]
    paths.ensure_dirs()
    out = paths.PLOTS / f"{name or Path(path).stem}_{kind}.png"
    fig, ax = plt.subplots(figsize=(9, 4.5))
    if kind == "psd":
        f, p = _welch(x, fs)
        ax.plot((f + meta.get("center_freq", 0)) / 1e6 if meta.get("center_freq") else f / 1e3, _db(p), lw=0.8)
        ax.set_xlabel("MHz" if meta.get("center_freq") else "offset [kHz]")
        ax.set_ylabel("PSD [dB/Hz]")
    elif kind == "spectrogram":
        ax.specgram(x, NFFT=1024, Fs=fs, noverlap=512, cmap="viridis")
        ax.set_xlabel("time [s]"); ax.set_ylabel("freq [Hz]")
    elif kind == "mpx":
        inst_f = np.angle(x[1:] * np.conj(x[:-1])) * fs / (2 * np.pi)
        f, p = _welch(inst_f - inst_f.mean(), fs, nperseg=16384)
        ax.plot(f / 1e3, _db(p), lw=0.8); ax.set_xlim(0, 80)
        ax.set_xlabel("MPX frequency [kHz]"); ax.set_ylabel("dB")
        for v in (15, 19, 23, 38, 53):
            ax.axvline(v, color="r", lw=0.4, ls="--")
    elif kind == "constellation":
        y = x[:: max(1, len(x) // 5000)]
        ax.plot(y.real, y.imag, ".", ms=1); ax.set_aspect("equal")
    else:
        raise ValueError("kind must be psd | spectrogram | mpx | constellation")
    ax.set_title(f"{Path(path).name} ({kind})"); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=110); plt.close(fig)
    return {"ok": True, "png": str(out), "hint": "open the PNG with the Read tool to see it"}
