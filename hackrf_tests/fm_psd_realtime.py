#!/usr/bin/env /usr/bin/python3
"""
Monitoreo en tiempo real del espectro FM broadcast (88-108 MHz) con HackRF One.

  - GNU Radio (gr-osmosdr) captura IQ: fc = 98 MHz, fs = 20 MHz  ->  88..108 MHz
  - Ganancias: LNA(IF) = 0 dB, VGA(BB) = 0 dB, amp RF apagado
  - Correccion IQ por software (OPCIONAL, desactivada por defecto; activar con --iq-correct):
    remocion de DC (media) + desbalance I/Q (Gram-Schmidt)
  - PSD con Welch: ventana Hamming 4096, NFFT 4096, 50 % solape,
    sobre bloques de N = 1_000_000 muestras (<= 1 millon)
  - Grafica en tiempo real con pyqtgraph

Usar el Python del sistema:  /usr/bin/python3 fm_psd_realtime.py [--iq-correct]
Prueba sin pantalla:         QT_QPA_PLATFORM=offscreen /usr/bin/python3 fm_psd_realtime.py --frames 10 --snapshot psd.png
"""
import argparse
import sys
import threading
import time

import numpy as np
from scipy import signal
from gnuradio import gr
import osmosdr
import pyqtgraph as pg
from pyqtgraph.Qt import QtCore, QtWidgets

# ----------------------------- parametros ---------------------------------
FC       = 98e6        # centro de la banda 88-108 MHz
FS       = 20e6        # frecuencia de muestreo
LNA_DB   = 0          # ganancia IF (LNA) HackRF
VGA_DB   = 0          # ganancia BB (VGA) HackRF
AMP_DB   = 0           # amp RF (0 o 14 dB)
N_BLOCK  = 1_000_000   # muestras por estimacion Welch (<= 1e6)
WIN_LEN  = 4096        # ventana Hamming
NFFT     = 4096        # <= N_BLOCK
OVERLAP  = WIN_LEN // 2


# ------------------------- sink con buffer circular -----------------------
class RingSink(gr.sync_block):
    """Guarda siempre las ultimas `size` muestras IQ recibidas."""

    def __init__(self, size):
        gr.sync_block.__init__(self, name="ring_sink",
                               in_sig=[np.complex64], out_sig=None)
        self.size = size
        self.buf = np.zeros(size, np.complex64)
        self.wpos = 0
        self.total = 0
        self.lock = threading.Lock()

    def work(self, input_items, output_items):
        x = input_items[0]
        n = len(x)
        with self.lock:
            if n >= self.size:
                self.buf[:] = x[-self.size:]
                self.wpos = 0
            else:
                first = min(n, self.size - self.wpos)
                self.buf[self.wpos:self.wpos + first] = x[:first]
                if n > first:
                    self.buf[:n - first] = x[first:]
                self.wpos = (self.wpos + n) % self.size
            self.total += n
        return n

    def snapshot(self):
        with self.lock:
            if self.total < self.size:
                return None
            return np.roll(self.buf, -self.wpos)   # copia ordenada en el tiempo


# ----------------------------- flowgraph ----------------------------------
class HackRFCapture(gr.top_block):
    def __init__(self, amp_db=AMP_DB):
        gr.top_block.__init__(self, "hackrf_fm_capture")
        self.src = osmosdr.source(args="numchan=1 hackrf=0")
        self.src.set_sample_rate(FS)
        self.src.set_center_freq(FC, 0)
        self.src.set_freq_corr(0, 0)
        self.src.set_dc_offset_mode(0, 0)
        self.src.set_iq_balance_mode(0, 0)
        self.src.set_gain_mode(False, 0)
        self.src.set_gain(amp_db, "RF", 0)
        self.src.set_gain(LNA_DB, "IF", 0)
        self.src.set_gain(VGA_DB, "BB", 0)
        self.src.set_bandwidth(FS, 0)
        self.sink = RingSink(N_BLOCK)
        self.connect(self.src, self.sink)


# --------------------------- correccion IQ + PSD --------------------------
def iq_correct(x, balance=True):
    """Quita DC y (opcional) corrige desbalance de ganancia/fase I/Q."""
    x = x - np.mean(x)                               # DC spike
    if balance:
        i, q = x.real, x.imag
        pii = np.mean(i * i)
        pqq = np.mean(q * q)
        piq = np.mean(i * q)
        q_orth = q - (piq / pii) * i                 # Q ortogonal a I
        q_orth *= np.sqrt(pii / np.mean(q_orth * q_orth))   # misma potencia que I
        x = (i + 1j * q_orth).astype(np.complex64)
    return x


_WINDOW = signal.get_window("hamming", WIN_LEN)

def welch_psd(x):
    f, p = signal.welch(x, fs=FS, window=_WINDOW, nperseg=WIN_LEN,
                        noverlap=OVERLAP, nfft=NFFT, detrend=False,
                        return_onesided=False, scaling="density")
    f = np.fft.fftshift(f)
    p = np.fft.fftshift(p)
    return (f + FC) / 1e6, 10 * np.log10(p + 1e-20)   # MHz, dBFS/Hz


# ------------------------------- hilo de calculo --------------------------
class Worker(threading.Thread):
    def __init__(self, sink, iq_correct_on, avg):
        super().__init__(daemon=True)
        self.sink, self.iq_correct_on, self.avg = sink, iq_correct_on, avg
        self.stop_evt = threading.Event()
        self.lock = threading.Lock()
        self.result = None       # (f_mhz, psd_db, fps)
        self.frames = 0
        self.psd_avg = None

    def run(self):
        t_prev = time.time()
        while not self.stop_evt.is_set():
            x = self.sink.snapshot()
            if x is None:
                time.sleep(0.01)
                continue
            if self.iq_correct_on:
                x = iq_correct(x)
            f, p = welch_psd(x)
            self.psd_avg = p if self.psd_avg is None else \
                self.avg * p + (1 - self.avg) * self.psd_avg
            now = time.time()
            fps = 1.0 / max(now - t_prev, 1e-6)
            t_prev = now
            with self.lock:
                self.result = (f, self.psd_avg.copy(), fps)
                self.frames += 1


# ----------------------------------- GUI ----------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--iq-correct", action="store_true",
                    help="activar correccion IQ (quita DC y desbalance I/Q); "
                         "por defecto desactivada")
    ap.add_argument("--amp", type=int, default=AMP_DB, choices=[0, 14],
                    help="amp RF en dB (default 0)")
    ap.add_argument("--avg", type=float, default=0.5,
                    help="factor de promedio exponencial 0-1 (1 = sin promedio)")
    ap.add_argument("--frames", type=int, default=0,
                    help="si >0, cerrar tras N tramas (para pruebas)")
    ap.add_argument("--snapshot", type=str, default="",
                    help="guardar PNG de la grafica al terminar (usa con --frames)")
    args = ap.parse_args()

    tb = HackRFCapture(args.amp)
    tb.start()
    worker = Worker(tb.sink, args.iq_correct, args.avg)
    worker.start()

    app = QtWidgets.QApplication(sys.argv)
    pg.setConfigOptions(antialias=False, background="k", foreground="w")
    win = pg.PlotWidget()
    win.resize(1100, 600)
    win.setWindowTitle("HackRF One - PSD FM 88-108 MHz (tiempo real)")
    win.setLabel("bottom", "Frecuencia", units="MHz")
    win.setLabel("left", "PSD", units="dBFS/Hz")
    win.showGrid(x=True, y=True, alpha=0.3)
    win.setXRange(88, 108, padding=0)
    win.setYRange(-160, -60)
    curve = win.plot(pen=pg.mkPen("c", width=1))
    peak_hold = win.plot(pen=pg.mkPen((255, 170, 0, 120), width=1))
    win.addItem(pg.InfiniteLine(98, angle=90, pen=pg.mkPen((255, 255, 255, 40))))
    hold = {"p": None, "n": 0}
    win.show()

    def update():
        with worker.lock:
            res, nfr = worker.result, worker.frames
        if res is None:
            return
        f, p, fps = res
        curve.setData(f, p)
        hold["p"] = p.copy() if hold["p"] is None else np.maximum(hold["p"], p)
        peak_hold.setData(f, hold["p"])
        k = int(np.argmax(p))
        win.setTitle(f"fc={FC/1e6:.1f} MHz | fs={FS/1e6:.0f} MHz | LNA={LNA_DB} VGA={VGA_DB} | "
                     f"IQ-corr {'ON' if args.iq_correct else 'OFF'} | "
                     f"{fps:.1f} PSD/s | pico {f[k]:.2f} MHz ({p[k]:.1f} dBFS/Hz)")
        hold["n"] += 1
        if hold["n"] % 25 == 1:   # autoescala Y con histeresis
            win.setYRange(float(np.percentile(p, 1)) - 5, float(p.max()) + 8)
        if args.frames and nfr >= args.frames:
            finish()

    def finish():
        if args.snapshot:
            win.grab().save(args.snapshot)
            print("PNG guardado en", args.snapshot)
        app.quit()

    timer = QtCore.QTimer()
    timer.timeout.connect(update)
    timer.start(30)
    app.aboutToQuit.connect(lambda: (worker.stop_evt.set(), tb.stop(), tb.wait()))
    sys.exit(app.exec_() if hasattr(app, "exec_") else app.exec())


if __name__ == "__main__":
    main()
