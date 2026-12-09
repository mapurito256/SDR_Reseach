<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 7 de 11  |  anterior: 00-06_phase2_dsp_pipeline_and_validation.md  |  siguiente: 00-08_phase5-6_field_validation_and_multisensor.md
origen: "00_sdr_sensor_design(1).md", líneas 619-668 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Phase 3 — Measurement Database

### Technology Choice

**InfluxDB 2.x** is the default: native time-series storage, downsampling (retention policies), and direct Grafana integration. PostgreSQL/TimescaleDB is an acceptable alternative if relational sensor metadata must be colocated.

### Schema

| **Measurement** | **Tags** | **Fields** |
|:----------------|:------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `channel_power` | `sensor_id`, `freq_mhz`, `location` | `power_dbm`, `state` (occupied/free/uncertain), `detector_occupied` (bool), `noise_floor_dbm`, `gamma_dbm`, `release_margin_db`, `gain_lna`, `gain_vga`, `amp_state`, `calibration_id`, `calibration_state`, `validity_flags`, `validity_state_occ`, `validity_state_pwr`, `validity_matrix_rev`, `capture_id`, `power_unc_db`, `power_unc_basis`, `limit_dbm`, `limit_dir`, `limit_source`, `power_comparison`, `assigned`, `occupancy_comparison`, `sw_version` |
| `spectrum` | `sensor_id` | `psd` (float array / blob sidecar) — optional waterfall history |
| `health` | `sensor_id` | `rx_overflows`, `frames_dropped`, `records_published`, `gain_lna`, `gain_vga`, `amp_state`, `temp_c`, `uptime_s` |

InfluxDB measurements (line-protocol tags/fields).

The fields `limit_dbm`, `limit_dir` and `limit_source` are written only when a limit is configured; the other output-package fields are written for every record of a released value or state. Each calibrated `channel_power` record shall retain the gain state used for that measurement and the `calibration_id` of the applicable calibration record. That record shall resolve to the retained hardware/firmware applicability, receiver reference plane, and calibration validity information defined in Section [sec:cal]. Historical provenance shall therefore be reconstructable directly from persistent data without relying on temporal proximity to a separate `health` record. Each `channel_power` record shall also retain the inputs of its released state (`detector_occupied`, `gamma_dbm`, `noise_floor_dbm`, `release_margin_db`, and `validity_flags`), so that every released Free state can be re-checked against OCC-002 from persistent data. `validity_flags` uses the canonical flag names of the Admitted-Output Validity Matrix of `zV` and the reserved name `UNRESOLVED_CONDITION`, `validity_matrix_rev` identifies the matrix revision that assigned the two validity states (`none` when no matrix was applied), and `capture_id` identifies the home capture of the channel. Every record is retained with its states and flags; the power value of a record whose power validity state is `INVALID` or `NOT_EVALUABLE` is retained and not released. The processing disposition of `zX` is not stored: it is derived, separately for each output, from `validity_state_occ` and `validity_state_pwr` under `validity_matrix_rev` (`zV`, Release and retention), so a record has an occupancy disposition and a power disposition. Every record is screening evidence by the Authoritative Project Boundary, so no per-record screening label is stored, and reports and dashboards identify the records as screening evidence. `sw_version` identifies the software and processing-method version that produced the record.

### Writer Service

A small Python daemon subscribes to the flowgraph’s ZMQ PUB socket, computes per-channel metrics (Phase 2 math lives here, keeping the flowgraph thin), and batch-writes line protocol (batch size 100, flush 1 s). It also emits the `health` measurement every full-band scan and includes a reconnect/backoff on ZMQ or DB failure. The flowgraph shall stamp every published frame with a monotonically increasing sequence number. Because a ZMQ PUB socket discards messages without notice when a subscriber falls behind, the writer shall count sequence gaps as dropped frames. A full-band scan during which a receive overflow or a dropped frame occurs shall carry `RX_OVERFLOW` or `FRAME_DROPPED` in `validity_flags`; its records are retained, are not used in the acceptance statistics, its power values are not released, and its occupancy states are released as Uncertain under OCC-002. The canonical flags are `RX_OVERFLOW` and `FRAME_DROPPED`; their invalidating class is assigned by the Admitted-Output Validity Matrix.

## Phase 4 — Web Dashboard

### Grafana Panels

1. **Occupancy heatmap** (primary view): frequency $\times$ time, colour = channel power. This is the key broadcast-monitoring display.

2. **Live spectrum trace**: current PSD with channel markers and RDS-derived station labels.

3. **Per-channel trends**: 24 h power and duty cycle for selected stations.

4. **Sensor table**: online status, last scan age, noise-floor drift, receive-overflow and dropped-frame counts (multi-sensor ready).

The heatmap and the per-channel trends draw released outputs only (`zV`, Release and retention): the power value of a channel whose power validity state is `VALID` or `QUALIFIED`, and the occupancy state $s_c$. A power value that is retained and not released is not drawn, and the panel shows the validity states and flags of the channel in its place. The live spectrum trace and the sensor table show supporting and health quantities and are labelled as such. The panels identify the records as screening evidence.

### Alerting Rules

Alerts identify screening observations for personnel review; they shall not independently establish formal regulatory compliance or non-compliance. The first two rules read the field `occupancy_comparison` of the output package; no alert rule for $P_c$ is adopted while the power limit (DI-10) is open.

- Channel silent: `occupancy_comparison` = `ASSIGNED_FREE` for $T_{\text{on-air}}$ hours on a station previously $>90\%$ duty cycle. Uncertain observations do not count toward silence.

- Unexpected-channel/anomalous occupancy: `occupancy_comparison` = `UNASSIGNED_OCCUPIED` on monitored FM channels.

- Sensor offline: no `health` point for 3 scan periods.

- Calibration not demonstrated: `CAL_INVALID` active in any capture of a full-band scan, or the interval $T_{\text{ver}}$ expiring within a declared margin.

- Noise-floor drift: median of the defined noise floors $P_{nf,c}$ of records not `INVALID`, restarted at a change of the calibration record, shifts by $>6\,\mathrm{dB}$ over 24 h (possible gain fault or interference).

