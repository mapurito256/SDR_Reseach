"""RadioEmulator-GR: virtual channel built with GNU Radio's channel model
(gr-channels): AWGN at a target SNR, carrier frequency offset, sample-timing
offset and optional static multipath taps. Rayleigh/Rician fading: pending."""
from __future__ import annotations

from pathlib import Path

import numpy as np

from radiomaster.common import iqio, paths


def emulate_link(iq_path: str, snr_db: float = 30.0, freq_offset_hz: float = 0.0,
                 epsilon: float = 1.0, taps: list[float] | None = None, seed: int = 0,
                 out_name: str | None = None, sample_rate: float | None = None) -> dict:
    from gnuradio import blocks, channels, gr

    src_path = paths.in_workspace(iq_path, paths.IQ)
    x, meta = iqio.read_iq(src_path, sample_rate)
    if not np.iscomplexobj(x):
        raise ValueError("emulate_link needs complex I/Q (cf32)")
    fs = meta["sample_rate"]
    p_sig = float(np.mean(np.abs(x) ** 2))
    noise_v = float(np.sqrt(p_sig / 10 ** (snr_db / 10)))
    out = paths.in_workspace(out_name or f"{Path(iq_path).stem}_emu_{int(snr_db)}dB.cf32", paths.IQ)

    tb = gr.top_block("emulate_link")
    out.parent.mkdir(parents=True, exist_ok=True)
    src = blocks.file_source(gr.sizeof_gr_complex, str(src_path), False)
    ch = channels.channel_model(noise_voltage=noise_v, frequency_offset=freq_offset_hz / fs,
                                epsilon=epsilon, taps=[complex(t) for t in (taps or [1.0])],
                                noise_seed=seed, block_tags=False)
    snk = blocks.file_sink(gr.sizeof_gr_complex, str(out), False)
    tb.connect(src, ch, snk)
    tb.run()
    snk.close()
    y = np.fromfile(out, dtype=np.complex64)
    iqio.write_meta(out, fs, meta.get("center_freq", 0.0), datatype="cf32", produced_by="mcp:gr_design/emulate_link",
                  channel={"snr_db": snr_db, "freq_offset_hz": freq_offset_hz, "epsilon": epsilon,
                           "taps": taps or [1.0], "noise_voltage": noise_v}, source=str(src_path))
    return {"ok": True, "output": str(out), "num_samples": int(len(y)), "sample_rate": fs,
            "channel": {"model": "gr-channels channel_model (AWGN + CFO + timing + static taps)",
                        "snr_db": snr_db, "freq_offset_hz": freq_offset_hz, "noise_voltage": noise_v}}
