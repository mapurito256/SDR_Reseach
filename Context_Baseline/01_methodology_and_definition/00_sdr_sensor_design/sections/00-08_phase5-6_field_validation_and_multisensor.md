<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 8 de 11  |  anterior: 00-07_phase3-4_database_and_dashboard.md  |  siguiente: 00-09_requirement_verification_procedures.md
origen: "00_sdr_sensor_design(1).md", líneas 669-710 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Phase 5 — Field Validation

### Protocol

1. Select a site with a published FM station list and, for every capture of the plan, at least $V_{\min}$ channels absent from the site-specific station-assignment reference; record the count (regulator data: frequency, ERP, transmitter coordinates).

2. Run the sensor continuously for 72 h. This run is an implementation-progress check; AVL-001 is verified only by the 30-day procedure in Section 1.9.

3. Independently log the band with the reference receiver (T3) for at least 6 h overlapping the deployment.

4. Collect RDS identifications where possible for ground truth.

### Field-Validation Diagnostics

The following metrics are field-validation diagnostics. They are not acceptance criteria and are not part of the current Requirements Baseline; admitting any of them as an acceptance criterion requires a controlled Requirements Baseline revision. Their parameters, including the expected-station filter, shall be declared in the validation plan before the run.

- **Detection rate:** licensed stations detected / licensed stations expected at the site (the declared ERP-and-distance filter defines “expected”). Reference value $\ge 90\%$ of expected stations.

- **Ranking consistency:** Spearman’s $\rho$ between measured power ranking and predicted ranking ($P_{\text{rad}} - \text{FSPL}$), using the same declared radiated-power reference basis as the link-budget check. Reference value $\rho \ge 0.8$.

- **Stability:** no unrecovered crashes; watchdog restart count logged; disk usage within budget (see Section [sec:deploy]).

- **Error sources documented:** multipath fading (slow power variation of $\pm 10\,\mathrm{dB}$ is normal for a fixed link over a day), intermodulation from strong FM signals (check phantom products at $2f_1-f_2$ combinations), and front-end overload (add attenuation and re-run if observed).

## Phase 6 — Multi-Sensor Deployment

### Architecture

Sensor nodes forward data to a central collector via MQTT (topic per sensor: `spectrum/<sensor_id>/channel_power`) with the telegraf/agent or the writer publishing directly over TLS. The central instance runs InfluxDB and Grafana; dashboards aggregate all sensors using the `sensor_id` tag. In the current scope aggregation is attribution by `sensor_id`; no inter-node calibration model, cross-node consistency analysis, or aggregation rule is part of the baseline (candidate material in `zX`, Section 5).

### Time Synchronization

Cross-sensor comparison requires aligned timestamps:

- Minimum: NTP (Chrony), keeping nodes within tens of ms.

- For interference/correlation studies: GPS PPS or a shared GPSDO; note scan start times with sub-ms precision.

### Deployment

Each node ships as a `docker-compose` stack: `flowgraph + writer + telegraf + (node exporter)`. Per-node configuration file holds sensor ID, location, validated sample rate/scan plan, calibration table reference, and fixed gains — identical images across sites, configuration via environment. Storage budget. The raw volume of `channel_power` is bounded from the schema of Table 1.9. The numeric fields (8 B each) are `power_dbm`, `noise_floor_dbm`, `gamma_dbm`, `release_margin_db`, `gain_lna`, `gain_vga`, `power_unc_db`, and `limit_dbm`; the boolean fields (1 B) are `detector_occupied` and `assigned`; every other field of the record is a string (declared bound 32 B). A record therefore has $n_{\text{num}}=8$, $n_{\text{bool}}=2$, and $n_{\text{str}}=15$ fields, so $R=8\cdot 8+2\cdot 1+15\cdot 32=546\,\mathrm{B}$ with the three limit fields written, and 474 B without them. With $N_c=103$ channels and one full-band scan per $T_s=5\,\mathrm{s}$ (17 280 scans per day), the bound is $N_c R\cdot 86400/T_s\approx0.97\,\mathrm{GB}$ per day per sensor (0.84 GB without the limit fields), before InfluxDB compression, which is not assumed. A 7-day raw retention bounds the raw store at about 6.8 GB per sensor, and 1 h downsampling beyond 7 days keeps long-term storage small. The disk growth measured in the 72 h field run replaces this bound (DI-14). Recalculate for site-specific channel count and scan rate, and whenever the schema changes.

