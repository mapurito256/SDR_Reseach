---
name: waveform-emulation
description: Gate 1 de RadioMaster-GR - medir la forma de onda TX, pasarla por el canal virtual de GNU Radio (emulate_link) y decidir con verification_gate si se autoriza el despliegue o se re-planifica. Usar en las etapas Modulator (stage=tx) y RadioEmulator (stage=rx).
---

# Emulación y Gate 1

El Gate 1 implementa la región de aceptación 𝒜 del paper (Eq. 4) con los criterios del protocolo.
Para FM estéreo (`profile="fm_stereo_co"`), los umbrales salen de la especificación colombiana:
|Δf| ≤ 75 kHz, piloto 8–10 % a 19 kHz ± 2 Hz, residuo de 38 kHz ≤ 1 %, ancho ocupado ≤ 256 kHz
y, solo en TX, sin clipping. Otros perfiles: `fm_mono`, `generic_iq`.

## Etapa TX (Modulator)

1. `iq_summary(iq_path)`: nivel, pico (`clipping_risk`), ancho ocupado.
2. `fm_metrics(iq_path)` si es FM.
3. `verification_gate(profile, metrics=..., stage="tx")`.
4. `plot_signal(iq_path, kind="mpx")` y `kind="psd"`; abre los PNG con Read para revisarlos.

## Etapa RX (RadioEmulator)

1. `emulate_link(iq_path, snr_db, freq_offset_hz, epsilon, taps)`. Punto de partida: SNR 30 dB,
   desvío de portadora de 500 Hz, `epsilon=1.0`, sin multitrayecto. Si el plan define un escenario
   físico (distancia, ruido), justifica el SNR elegido.
2. `fm_metrics` / `iq_summary` sobre la salida emulada.
3. `verification_gate(profile, metrics=..., stage="rx")`.

## Decisión

- `passed: true` en TX y en RX → autoriza el despliegue (E7) o, si es solo simulación, el cierre.
- `passed: false` → devuelve `diagnostics` **tal cual** y una hipótesis de causa (por ejemplo
  "piloto 15 %: constante pilot_level=0.15 en el spec; debería ser 0.08–0.10"). El orquestador los
  lleva al Planner. Máximo 5 rondas por tarea.
- Lo que el perfil no comprueba está en `not_checked` (por ejemplo la fase piloto/subportadora):
  cópialo al informe como limitación, no lo des por cumplido.

## Salida: `emulation_report.json`

`{"tx_metrics", "gate1_tx", "channel", "rx_metrics", "gate1_rx", "passed", "diagnostics", "plots", "audit_ids"}`.
Las `rx_metrics` son la predicción que usará el Gate 3.
