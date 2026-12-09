<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 10 de 11  |  anterior: 00-09_requirement_verification_procedures.md  |  siguiente: 00-11_references.md
origen: "00_sdr_sensor_design(1).md", líneas 772-821 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Risk Register

| **Risk** | **Severity** | **Mitigation** |
|:--------------------------------------------------------------|:-------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Absolute power inaccuracy (HackRF uncalibrated) | High | Per-device calibration table (Sec. [sec:cal]); fixed gains; periodic periodic verification against a known-level source (Power Calibration). |
| Front-end overload near transmitters | High | Monitor for intermod products at $2f_1-f_2$; reduce LNA/VGA; add external attenuator; AMP stays off by default. |
| USB dropouts and sample loss on long runs | Medium | Log receive overflows and dropped frames in `health`; mark affected scans invalid; watchdog (systemd Restart=always); alert on missing health points. |
| Frequency-reference drift affecting channel mapping (MAP-001) | Low | Characterize per-device offset/state; log drift trend in `health`; use a disciplined reference only when a later admitted objective requires it. |
| Noise-floor mis-estimation causing $P_{fa}$ violations | Medium | Receiver-response normalization; cross-channel MAD over an assignment-excluded, per-bin-protected vacant reference set; $\sigma_{\min}$ floor; `VACANT_SET_INSUFFICIENT` when the reference is too small. |
| DC artefact and I/Q image in wideband captures | High | Capture-plan rules (DC guard, image control, home capture); image rejection characterized across the usable span. |
| Database disk growth | Medium | Retention policies and downsampling (Sec. [sec:deploy]); growth measured in the 72 h run against the bound of the storage budget (DI-14). |

Top risks and mitigations.

## Prototype Implementation Milestones

Milestone completion criteria are implementation-progress criteria. Prototype acceptance is decided only against the Requirements Baseline identifiers, using the procedures referenced in Table 1.10.

| **Phase** | **Milestone** | **Completion criteria** |
|:----------|:------------------------------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 0 | Spec & calibration signed off | Occupancy/power outputs approved; amplitude calibration/verification and occupancy-threshold validation defined |
| 1 | Sensor online | 60 s clean run, zero receive overflows and zero dropped frames, ZMQ streaming |
| 2 | DSP validated | OCC-001, PWR-001, MAP-001 verified on T1–T3; OCC-001 uses the declared channel–scan/SNR evaluation contract, diversity constraints, and recorded confusion-matrix counts |
| 3 | Logging live | $\ge 1$ h of queryable DB data |
| 4 | Dashboard live | Heatmap + alerts firing in Grafana |
| 5 | Field validated | Field-validation diagnostics evaluated against their declared reference values; 72 h continuous run with no unrecovered failures. AVL-001 is verified by the 30-day procedure (Section 1.9). |
| 6 | Network live | $\ge 2$ sensors aggregated centrally; SCL-001 ($\ge 5$ sensors) verified by the procedure in Section 1.9. |

**Terminology**

- *FFT frame:* one $N_{FFT}$-sample block.

- *PSD update:* averaged periodogram over $M$ FFT frames.

- *Capture:* one contiguous IQ block at a single centre frequency.

- *Full-band scan:* one complete measurement across the FM band (one or more captures, depending on coverage).

- *Scan period:* time between consecutive full-band scans.

- *$\mathrm{SNR}_c$:* channel-integrated SNR over $B_c$, used to evaluate OCC-001 (Phase 2 validation); obtained from the reference observation, not from the sensor’s $P_c$.

- *$E_c$:* detector excess of channel $c$ over its capture floor, in dB, compared with $k\hat\sigma_j$.

- *$M_c$:* OCC-002 release margin, $P_{\text{req},c}-P_{nf,c}$.

- *$\mathrm{SNR}_{\text{peak}}$:* peak PSD minus regional median floor, a diagnostic of the carrier pipeline in `zX` (flag `LOW_SNR`); it does not enter occupancy detection or release.

- *Served channel:* a channel that lies inside the validated usable span of a capture, with its image also inside it, and does not intersect its DC guard (capture-plan rules); the plan assigns each channel to one such capture, its home capture.

