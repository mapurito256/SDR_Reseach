---
name: sdr-operation
description: Operación del hardware SDR (HackRF One) exclusivamente vía el MCP sdr_gateway - descubrimiento, captura RX, solicitud de TX con política (Gate 2), aprobación humana, transmisión con watchdog y parada de emergencia. Solo para el rol rm-operator.
---

# Operación SDR (Gate 2) con sdr_gateway

## Principios

- El gateway es **la única vía** al radio. Nada de `hackrf_transfer`, `osmocom_*` ni flowgraphs con
  `osmosdr_sink` por fuera.
- La política (`config/tx_policy.yaml`) es del humano. Por defecto **no autoriza ninguna TX**
  (lista vacía, rig no confirmado). Un rechazo es definitivo: se informa y no se rodea.
- Montaje por defecto **conducido** (carga de 50 Ω o atenuadores, sin antena). La emisión radiada
  requiere autorización (especificación FM, §7 y §9).

## RX (sin restricciones de autorización)

1. `list_devices()`: confirma HackRF presente y `hackrf_busy: false`.
2. `rx_capture(center_freq, sample_rate=2.4e6, duration_s, lna_gain=16, vga_gain=20)`.
   Si satura (`peak_abs` ≈ 1 en `iq_summary`), baja `lna_gain`; si no hay señal, súbelo en pasos de 8 dB.
3. Analiza con `gr_design.iq_summary(..., skip_s=0.05)` (transitorio de arranque).

## TX

1. `policy_show()`: comprueba rangos, topes y si el rig está confirmado.
2. Pre-vuelo y `deploy_manifest.json`: archivo .cf32 aprobado por Gate 1, portadora, `interp`
   (tasa TX entre 2 y 20 MS/s), `scale` (pico × scale ≤ `max_iq_peak`), `if_gain_db` mínimo
   (empieza en 0), `duration_s` corto, propósito.
3. `request_tx(...)`:
   - `ok: false` → copia `violations` al manifiesto y **termina** (Gate 2 no itera).
   - `pending_approval` → entrega al orquestador el `tx_id` y el texto `human_action` exacto. El
     humano lo ejecuta; tú no puedes (bloqueado por hook).
4. Con la aprobación confirmada: `transmit(tx_id)`. Claude Code pedirá además permiso al humano.
   Si responde `Gate 2: ...`, la aprobación falta, expiró o no corresponde: informa.
5. `tx_status(tx_id)` hasta que `running: false` (el watchdog la corta a `duration_s`).
6. Ante cualquier anomalía: `emergency_stop()`.
7. Captura de medición con `rx_capture` (con la HackRF single y half-duplex, después de la TX;
   con un segundo receptor, simultánea) y registra todo en `hil_capture.json`.

`transmit(tx_id, dry_run=True)` ejecuta la misma cadena hacia un null sink: úsalo para ensayar
sin radio.
