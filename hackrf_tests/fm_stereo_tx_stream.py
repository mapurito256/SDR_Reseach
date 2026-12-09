#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Transmisor FM estéreo broadcast en streaming (HackRF One + GNU Radio 3.10).

Misma cadena que el flowgraph verificado con Gate 1 en RadioMaster-GR
(tarea 20261201-1308-fm-stereo-962, fm_stereo_wav_962.grc), pero enviando la
señal en tiempo real a la HackRF en lugar de a un archivo:

  WAV estéreo 48 kHz -> pre-énfasis 75 us -> ganancia -> limitador tanh
  -> remuestreo x10 (480 kS/s) con paso bajo 15 kHz -> L+R, (L-R)*sin(38 kHz),
  piloto 19 kHz (9 %) -> modulador FM (desviación máx. 75 kHz)
  -> remuestreo x5 (2.4 MS/s) -> escala -> HackRF (osmosdr)

Duración:
  --dur-s N          emite N segundos (como máximo la duración del audio)
  --dur-s 0          emite el audio completo una vez
  --loop             repite el audio cíclicamente; con --dur-s N corta a los N s,
                     con --dur-s 0 emite hasta Ctrl+C

ATENCIÓN: úsalo solo con montaje conducido (carga de 50 ohm / atenuadores).
Emitir por el aire en la banda de FM (88-108 MHz) requiere licencia.
Este script NO pasa por el sdr_gateway (sin política, aprobación ni auditoría).

Ejemplos:
  /usr/bin/python3 fm_stereo_tx.py --dur-s 30
  /usr/bin/python3 fm_stereo_tx.py --loop --dur-s 600
  /usr/bin/python3 fm_stereo_tx.py --loop            # hasta Ctrl+C
"""
import argparse
import signal
import sys
import threading
import time
import wave
from pathlib import Path

from gnuradio import analog, blocks, filter, gr
from gnuradio.fft import window
from gnuradio.filter import firdes
import osmosdr

DEFAULT_WAV = Path(__file__).resolve().parent / "audio" / "naruto_48k_stereo.wav"
AUDIO_RATE = 48_000
MPX_RATE = 480_000          # 10 x 48 kHz
TX_INTERP = 5               # 480 kS/s x 5 = 2.4 MS/s
TX_RATE = MPX_RATE * TX_INTERP


class FmStereoTx(gr.top_block):
    def __init__(self, a, n_samples):
        gr.top_block.__init__(self, "FM estereo TX streaming", catch_exceptions=True)
        interp = MPX_RATE // AUDIO_RATE

        # --- audio estéreo -> pre-énfasis -> ganancia -> limitador -> 480 kS/s
        self.wav = blocks.wavfile_source(str(a.wav), a.loop)
        lpf = firdes.low_pass(interp, MPX_RATE, 16_000, 2_000, window.WIN_KAISER, 8.0)
        chans = []
        for ch in (0, 1):
            pre = analog.fm_preemph(fs=AUDIO_RATE, tau=75e-6, fh=-1)
            gin = blocks.multiply_const_ff(a.g_in)
            lim = blocks.transcendental("tanh", "float")
            rs = filter.rational_resampler_fff(interpolation=interp, decimation=1,
                                               taps=lpf, fractional_bw=0)
            self.connect((self.wav, ch), pre, gin, lim, rs)
            chans.append(rs)
        left, right = chans

        # --- MPX: 0.45*lvl*(L+R) + 0.45*lvl*(L-R)*sin(38k) + pilot*sin(19k)
        sum_lr = blocks.add_vff(1)
        dif_lr = blocks.sub_ff(1)
        g_mono = blocks.multiply_const_ff(0.45 * a.audio_lvl)
        g_diff = blocks.multiply_const_ff(0.45 * a.audio_lvl)
        sub38 = analog.sig_source_f(MPX_RATE, analog.GR_SIN_WAVE, 38_000, 1, 0, 0)
        pilot = analog.sig_source_f(MPX_RATE, analog.GR_SIN_WAVE, 19_000, a.pilot, 0, 0)
        dsbsc = blocks.multiply_vff(1)
        mpx = blocks.add_vff(1)
        self.connect(left, (sum_lr, 0)); self.connect(right, (sum_lr, 1))
        self.connect(left, (dif_lr, 0)); self.connect(right, (dif_lr, 1))
        self.connect(sum_lr, g_mono, (mpx, 0))
        self.connect(dif_lr, g_diff, (dsbsc, 0)); self.connect(sub38, (dsbsc, 1))
        self.connect(dsbsc, (mpx, 1))
        self.connect(pilot, (mpx, 2))

        # --- FM -> 2.4 MS/s -> escala -> [head] -> HackRF
        fm = analog.frequency_modulator_fc(2 * 3.141592653589793 * 75_000 / MPX_RATE)
        up = filter.rational_resampler_ccc(interpolation=TX_INTERP, decimation=1)
        scale = blocks.multiply_const_cc(a.scale)
        self.sink = osmosdr.sink(args=f"numchan=1 {a.device}")
        self.sink.set_sample_rate(TX_RATE)
        self.sink.set_center_freq(a.freq, 0)
        self.sink.set_freq_corr(0, 0)
        self.sink.set_gain(14 if a.amp else 0, "RF", 0)   # amplificador RF on/off
        self.sink.set_gain(a.if_gain, "IF", 0)            # TX VGA 0..47 dB
        self.sink.set_bandwidth(0, 0)

        chain = [mpx, fm, up, scale]
        if n_samples is not None:
            chain.append(blocks.head(gr.sizeof_gr_complex, n_samples))
        chain.append(self.sink)
        self.connect(*chain)


def parse_args():
    p = argparse.ArgumentParser(description="Transmisor FM estéreo en streaming con HackRF")
    p.add_argument("--wav", type=Path, default=DEFAULT_WAV, help="WAV estéreo 48 kHz")
    p.add_argument("--freq", type=float, default=96.2e6, help="portadora en Hz (96.2e6)")
    p.add_argument("--dur-s", type=float, default=0.0,
                   help="segundos de emisión; 0 = audio completo (o indefinido con --loop)")
    p.add_argument("--loop", action="store_true", help="repetir el audio cíclicamente")
    p.add_argument("--if-gain", type=float, default=0.0, help="ganancia TX VGA en dB, 0-47 (0)")
    p.add_argument("--amp", action="store_true", help="activar amplificador RF (+14 dB)")
    p.add_argument("--scale", type=float, default=0.8, help="escala I/Q antes del DAC (0.8)")
    p.add_argument("--device", default="hackrf=0", help="argumentos osmosdr del dispositivo")
    p.add_argument("--g-in", type=float, default=2.5, help="ganancia de audio antes del limitador")
    p.add_argument("--audio-lvl", type=float, default=0.74, help="nivel L+R / L-R en la MPX")
    p.add_argument("--pilot", type=float, default=0.09, help="nivel del piloto (0.08-0.10)")
    p.add_argument("--yes", action="store_true", help="no pedir confirmación del montaje conducido")
    return p.parse_args()


def main():
    a = parse_args()

    # --- validaciones
    if not a.wav.is_file():
        sys.exit(f"No existe el WAV: {a.wav}")
    with wave.open(str(a.wav), "rb") as w:
        nch, rate, frames = w.getnchannels(), w.getframerate(), w.getnframes()
    if nch != 2 or rate != AUDIO_RATE:
        sys.exit(f"El WAV debe ser estéreo a 48 kHz (es {nch} canal(es) a {rate} Hz)")
    if not 0 <= a.if_gain <= 47:
        sys.exit("--if-gain debe estar entre 0 y 47 dB")
    if not 0 < a.scale <= 1:
        sys.exit("--scale debe estar en (0, 1]")
    if not 0.08 <= a.pilot <= 0.10:
        print(f"AVISO: piloto {a.pilot:.3f} fuera del 8-10 % que exige la norma")
    if not 88e6 <= a.freq <= 108e6:
        print(f"AVISO: {a.freq/1e6:.3f} MHz está fuera de la banda FM broadcast")
    if a.dur_s < 0:
        sys.exit("--dur-s no puede ser negativo")

    audio_s = frames / AUDIO_RATE
    if a.loop:
        dur = a.dur_s if a.dur_s > 0 else None           # None = hasta Ctrl+C
    else:
        if a.dur_s > audio_s:
            print(f"AVISO: --dur-s {a.dur_s:g} > duración del audio ({audio_s:.2f} s); "
                  f"se limita al audio (usa --loop para repetir)")
        dur = audio_s if a.dur_s == 0 else min(a.dur_s, audio_s)
    n_samples = None if dur is None else int(dur * TX_RATE)

    modo = "cíclico" if a.loop else "una vez"
    dur_txt = "hasta Ctrl+C" if dur is None else f"{dur:.2f} s"
    print("=== FM estéreo TX (streaming) ===")
    print(f"Audio     : {a.wav.name}  ({audio_s:.2f} s, estéreo 48 kHz), modo {modo}")
    print(f"Portadora : {a.freq/1e6:.4f} MHz   tasa TX {TX_RATE/1e6:.1f} MS/s")
    print(f"Duración  : {dur_txt}")
    print(f"RF        : IF {a.if_gain:g} dB, amplificador {'ON' if a.amp else 'OFF'}, escala {a.scale}")
    print(f"MPX       : piloto {a.pilot*100:.1f} %, pre-énfasis 75 us, desviación máx. 75 kHz")

    if not a.yes:
        r = input("¿Montaje conducido verificado (carga 50 ohm / atenuadores)? [s/N]: ")
        if r.strip().lower() not in ("s", "si", "sí", "y", "yes"):
            sys.exit("Cancelado.")

    tb = FmStereoTx(a, n_samples)
    stop = threading.Event()

    def on_signal(sig=None, frame=None):
        stop.set()
        tb.stop()

    signal.signal(signal.SIGINT, on_signal)
    signal.signal(signal.SIGTERM, on_signal)

    t0 = time.time()
    tb.start()
    print("Transmitiendo... (Ctrl+C para detener)")

    def progress():
        while not stop.wait(5):
            print(f"  {time.time() - t0:7.1f} s", flush=True)

    threading.Thread(target=progress, daemon=True).start()
    tb.wait()
    stop.set()
    print(f"Fin de la emisión ({time.time() - t0:.1f} s).")


if __name__ == "__main__":
    main()
