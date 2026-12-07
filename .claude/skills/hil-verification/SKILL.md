---
name: hil-verification
description: Gate 3 de RadioMaster-GR - analizar la captura real (hardware en el lazo) con gr_design y compararla con la predicción del emulador mediante verification_gate(predicted=...). Usar en el rol rm-hil-analyst.
---

# Verificación con hardware en el lazo (Gate 3)

Entrada: `hil_capture.json` (capturas RX con su `audit_id`) y `emulation_report.json`
(campo `rx_metrics` = predicción).

## Procedimiento

1. Comprueba la procedencia: cada captura debe tener `produced_by: mcp:sdr_gateway/rx_capture`
   (`iq_summary` devuelve `produced_by` y `source_audit_id`). Si no la tiene, no la analices.
2. `iq_summary(iq, skip_s=0.05)`: nivel, saturación y picos. Una captura saturada no sirve:
   pide una nueva con menos ganancia.
3. Si la portadora no está en el centro de la captura, anótalo. `fm_metrics` mide sobre la banda
   base centrada; un desvío grande de portadora exige recapturar centrado (pendiente: herramienta
   de traslación de frecuencia).
4. `fm_metrics(iq, skip_s=0.05)` (u otra métrica del perfil).
5. `verification_gate(profile, metrics=<medidas>, predicted=<rx_metrics del emulador>, stage="rx")`.
6. `plot_signal(..., kind="psd")` y `kind="mpx"`, para el informe.

## Decisión

- `passed: true` → resultado verificado.
- `passed: false` → separa dos casos en los diagnósticos:
  - **incumple el perfil** (por ejemplo desviación > 75 kHz) → problema de forma de onda o de nivel;
  - **no coincide con el emulador** (`hil_comparison`) → problema del modelo de canal o del
    montaje RF (ganancias, atenuación, filtrado).
  El orquestador los lleva al Planner. Máximo 3 emisiones por tarea.
- Las tolerancias de comparación (ε) son **provisionales**: indícalo siempre en el informe.

## Salida: `hil_report.json`

`{"captures", "rf_metrics", "predicted", "gate3", "passed", "diagnostics", "plots", "audit_ids", "limitations"}`.
