<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: 00_sdr_sensor_design — Project Design Document
documento_madre: ../00_sdr_sensor_design.md
seccion: 4 de 11  |  anterior: 00-03_system_overview_and_scope.md  |  siguiente: 00-05_phase1_sensor_build.md
origen: "00_sdr_sensor_design(1).md", líneas 234-400 (corte literal, sin cambios)
autoridad: AUTORITATIVO (dueño): definiciones de las salidas admitidas P_c y s_c, plan de captura, estimadores, detector de ocupación, modelo de calibración, regla de liberación y Regulatory Source List.
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Phase 0 — Requirements, Measurand Definition, and Calibration

### Measurand Definition

The current required measurement outputs are defined per FM channel $c$ with centre frequency $f_c$ and channel bandwidth $B_c$. Supporting observables are retained only to validate and interpret those outputs:

| **Quantity** | **Symbol** | **Unit** | **Role / definition** |
|:-------------------------------|:-----------|:------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Calibrated channel power | $P_c$ | $\mathrm{dBm}$ | Required output; integrated power over $B_c=200$ kHz, by the estimator of Phase 2 (Channel power integration) |
| Released channel state | $s_c$ | enumerated | Required output; Occupied / Free / Uncertain per OCC-002 |
| Detector decision | $o_c$ | boolean | Supporting; documented detection rule applied to $P_c$ |
| Noise floor | $P_{nf,c}$ | $\mathrm{dBm}$ in $B_c$ | Supporting observable for threshold, release, and quality assessment |
| Duty cycle | $D_c$ | % | Supporting statistic over a reporting interval, defined below; it is not an output |
| Full-band scan timestamp | $t$ | UTC | Supporting acquisition metadata; start of scan, ms resolution |
| Validity states of the channel | $q_c$ | enumerated pair | Supporting quality metadata: the pair (`validity_state_occ`, `validity_state_pwr`) of the Admitted-Output Validity Matrix of `zV`, stored with `validity_flags`; the release of $s_c$ and $P_c$ is decided from the pair |

Current measurement outputs and supporting observables.

The duty cycle is evaluated over a declared reporting interval of full-band scans, each contributing one released state $s_c$ per channel. With $N_{\text{Occ}}(c)$, $N_{\text{Free}}(c)$ and $N_{\text{Unc}}(c)$ the numbers of scans of the interval in which $s_c$ is Occupied, Free and Uncertain,

$$
D_c = \frac{N_{\text{Occ}}(c)}{N_{\text{Occ}}(c)+N_{\text{Free}}(c)},
 \qquad
 U_c = \frac{N_{\text{Unc}}(c)}{N_{\text{Occ}}(c)+N_{\text{Free}}(c)+N_{\text{Unc}}(c)},
$$

and $U_c$, the fraction of Uncertain scans, shall be reported with $D_c$. Uncertain scans are counted as neither Occupied nor Free. The record retains the three counts, the reporting interval, and the identifiers of the detector configuration and of the validity-matrix revision in force. $D_c$ and $U_c$ are statistics of the released states and do not replace $s_c$. When $N_{\text{Occ}}(c)+N_{\text{Free}}(c)=0$ in an interval, $D_c$ is not defined and is not reported for it, and the alert rule that reads the duty cycle has no input from that interval. This is the only definition of the occupancy statistic in the document set: the names $O_T$ and $P_{\text{occ}}$ used in `zX` are retired and denote $D_c$.

Table 1.4 records, for each measurand class considered, whether it is adopted, excluded, or outside the system boundary, and the Regulatory Source List entry on which the record rests.

| **Class** | **Record** | **Entry and clauses** | **Reason** |
|:-----------------------------------------------------------|:------------------------------------|:-------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carrier frequency and frequency error | Excluded | RSL-1, 5.1.1 ($\pm$2 kHz) | Not adopted: the current scope is calibrated screening of occupancy and received power, and the baseline has no frequency reference (Frequency-reference characterization). |
| Frequency deviation | Excluded | RSL-1, 5.1.2 and 3.42 ($\pm$75 kHz); RSL-5 as method | Not adopted: outside the current scope. |
| Occupied bandwidth | Excluded | RSL-1, 5.1.5 and 5.2.6 | Not adopted: outside the current scope. |
| Field strength at the measurement point | Outside the system boundary | RSL-1, 3.31 and 5.1.8.1 (66 dB$\mu$V/m); RSL-4, numerals 2 and 3.4, if it applies to FM | The baseline has no antenna-factor characterization or field-strength calibration (Candidate future field-strength estimation); RSL-4 prescribes a calibrated RMS probe and a multi-point layout. |
| Out-of-band and spurious emissions | Outside the system boundary | RSL-1, 5.1.4.1 (25 dB, 120–240 kHz) and 5.1.4.2 (35 dB, 240–600 kHz; $43+10\log P$ beyond) | The far limit exceeds the dynamic range the baseline receiver can demonstrate (about 48 dB for the 8-bit converter); the near limits are not adopted and have not been assessed against the receiver. |
| Channel occupancy and emission presence | Adopted: output $s_c$ | RSL-2 (assignment record) | $s_c$ is compared with the assignment of the channel; see RSL-2 for the basis of the entry. |
| Calibrated received power (not a class of the engine list) | Admitted output; no governing entry | None found in the list | No listed entry sets a limit, tolerance, or method for received channel power at the monitoring point, so $P_c$ is not a compliance-relevant measurand. The source, value, and direction of any threshold for it is item DI-10 of the deferred-item register; the comparison state is `NOT_CONFIGURED` until it closes (Output Package). |

Measurand classes and their records.

#### Regulatory coverage and project disposition matrix (candidate)

This matrix is the Ctx 00 candidate *coverage register*, not a new Requirements Baseline. The RSL is the only source-list owner. Each row distinguishes a candidate source-related measurement or technical obligation from an admitted receiver output. “Evidence open” means the effective published clause, measurement conditions and applicability still require source-level human confirmation. The original minimum classes in Table 1.4 remain, and the additional categories below require no change to the two admitted outputs without a recorded R0/R1 decision.

| ID | Quantity or obligation | Source locator | Project disposition / evidence |
|:-----|:----------------------------------------------------|:-----------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------|
| M-01 | Carrier-frequency departure | RSL-1, 5.1.1 | Excluded; clause previously partly read; effective revision OPEN. |
| M-02 | Maximum FM frequency deviation | RSL-1, 5.1.2; RSL-5 | Excluded; method applicability and full clause review OPEN. |
| M-03 | Transmitter frequency-modulated noise | RSL-1, candidate 5.1.3 | Candidate technical-measurement obligation; source-level verification OPEN; outside current outputs. |
| M-04 | Transmitter amplitude-modulated noise | RSL-1, candidate 5.1.3 | Candidate technical-measurement obligation; source-level verification OPEN; outside current outputs. |
| M-05 | Necessary bandwidth / occupied-bandwidth conditions | RSL-1, 5.1.5, 5.2.6 | Excluded; distinct from the 200-kHz $P_c$ integration bandwidth; exact clause mapping OPEN. |
| M-06 | Out-of-band emissions | RSL-1, 5.1.4.1 | Outside receiver capability boundary; effective-clause check OPEN. |
| M-07 | Spurious/unwanted emissions | RSL-1, 5.1.4.2 | Outside current system boundary; effective-clause check OPEN. |
| M-08 | Transmitter apparent radiated power (PRA) | RSL-1, candidate 5.1.8 | Outside system boundary, not receiver $P_c$; clause review OPEN. |
| M-09 | Service-area field-strength coverage | RSL-1, candidate 3.31/5.1.12 | Outside system boundary; planning/multi-point applicability OPEN. |
| M-10 | Aeronautical compatibility / interference products | RSL-1, candidate sections; other sources if admitted | Planning/compatibility obligation, not automatically a one-node measurand; verification OPEN. |
| M-11 | Stereo modulation percentage | RSL-1, candidate 5.2.3 | Transmitter/modulation obligation, outside current outputs; verification OPEN. |
| M-12 | Audio distortion and response | RSL-1, candidate 5.2.4–5.2.5 | Audio/transmitter obligations; outside current outputs; verification OPEN. |
| M-13 | Emission class and stereo pilot configuration | RSL-1, candidate 3.53/5.2.6 | Configuration obligations; not automatically numerical RF measurands; verification OPEN. |
| M-14 | Electromagnetic-field exposure | RSL-4, conditional | Outside current sensor boundary; applicability and exact method OPEN. |
| M-15 | Channel occupancy and emission presence $s_c$ | RSL-2; RSL-9 contextual | Admitted screening state; assignment comparison is not a statutory emission limit; formal measurand classification OPEN. |
| M-16 | Received channel power $P_c$ | No governing RSL limit found in draft | Admitted screening power; no regulatory receiver-plane limit identified; DI-10 and source-completeness OPEN. |

Provisional regulatory coverage and scope dispositions (not an approved measurand set).

#### Coverage interpretation and approval boundary

The candidate rows are not a declaration that sixteen independent measurable compliance quantities are legally mandated. The reviewed sources must first distinguish regulatory measurands, equipment/transmitter requirements, and planning constraints. The distinction between the full regulatory coverage inventory and the operational output set $\{P_c,s_c\}$ was approved by R0-REG-01 on 23 November 2026; it does not approve the candidate inventory. The existence of an “excluded” or “outside” record preserves the regulatory trace; it does not establish a prototype verification obligation for that quantity. New obligations and changes of scope shall be routed through the appropriate `Workflow` connector, not propagated from this candidate table by default.

#### Output Package

Each required output is delivered as its output-specific package: numerical power includes its value, uncertainty and applicable limit comparison (or recorded absence of a limit); categorical occupancy includes its released state, assignment comparison and validity evidence; both packages carry the applicable validity states and record fields defined below. Table 1.6 traces each element to the section that produces it and the field that stores it. The package is defined only here; `zV` assigns the validity states it uses, and `zX` holds candidate and future guidance for other measurands.

| **Element** | **Definition** | **Produced in** | **Field** |
|:---------------------|:------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------|:-------------------------------------------|
| Power value | $P_c$ in $\mathrm{dBm}$ at the receiver reference plane | Phase 2, Channel power integration | `power_dbm` |
| Power uncertainty | $U_{P,c}$, half-width in dB, with its basis | This paragraph | `power_unc_db`, `power_unc_basis` |
| Power limit | $T$ in $\mathrm{dBm}$ at the same plane, direction `UPPER` or `LOWER`, source identifier; absent while no limit is configured | This paragraph; configuration | `limit_dbm`, `limit_dir`, `limit_source` |
| Power comparison | One of five states | This paragraph | `power_comparison` |
| Occupancy output | $s_c$ | Phase 2, Released channel state | `state` |
| Assignment | Entry of the site-specific station-assignment reference for the channel | Station-assignment reference | `assigned` (bool) |
| Occupancy comparison | One of four states | This paragraph | `occupancy_comparison` |
| Validity states | Occupancy and power | `zV` | `validity_state_occ`, `validity_state_pwr` |

Output package: elements, producers, and fields.

*Uncertainty of $P_c$.* $U_{P,c}=U_{\text{cal}}+r_c$. $U_{\text{cal}}$ is the half-width verified for $P_c$ under PWR-001 (Phase 2, Power accuracy); until it is verified, or when $u_{\text{ver}}$ of the verification source is not below the verified value (Power Calibration), the provisional 3 dB design target stands in for it, and `power_unc_basis` records `TARGET` instead of `VERIFIED`. The image term is $r_c=10\log_{10}\bigl(1+10^{(P_{\text{img},c}-P_c)/10}\bigr)$ when `IMAGE_SUSPECT` is active or the image test is not evaluated, except when `CAL_INVALID` is active, with $P_{\text{img},c}$ the expected image residual of the capture-plan rules, and $r_c=0$ otherwise. The linear sum is a conservative provisional choice. A `QUALIFIED` power value proceeds to the comparison with $r_c$ in $U_{P,c}$; other qualifying flags are carried in `validity_flags`. The uncertainty of $s_c$ is carried by the state Uncertain and by the statistic $U_c$ defined above.

*Limit.* A limit applies to $P_c$ only when it is stated in the quantity of $P_c$: received channel power in $B_c$, in $\mathrm{dBm}$ at the receiver reference plane, with a direction. A limit stated in another quantity (ERP, EIRP, field strength) applies to that quantity and not to $P_c$ (Table 1.4). The limit is a versioned configuration parameter that carries the identifier of its source; no value is built into the design. No listed source sets one, so the three limit fields are absent and the comparison is `NOT_CONFIGURED`. If the closure of DI-10 finds no source, the output remains a value with no limit by a recorded reviewer decision.

*Comparison of $P_c$.* The state is assigned in this order. (1) If the power validity state is `INVALID` or `NOT_EVALUABLE`, the state is `ASSESSMENT_UNAVAILABLE` and the value is not released. (2) If no limit is configured, the state is `NOT_CONFIGURED`. (3) Otherwise, with $P_c$ and $T$ in $\mathrm{dBm}$ and $U_{P,c}$ in dB, for an `UPPER` limit

$$
\text{state}=
 \begin{cases}
 \texttt{WITHIN\_LIMIT}, & P_c+U_{P,c}\le T,\\[2pt]
 \texttt{OUTSIDE\_LIMIT}, & P_c-U_{P,c}> T,\\[2pt]
 \texttt{INDETERMINATE}, & \text{otherwise,}
 \end{cases}
$$

and for a `LOWER` limit `WITHIN_LIMIT` when $P_c-U_{P,c}\ge T$, `OUTSIDE_LIMIT` when $P_c+U_{P,c}<T$, and `INDETERMINATE` otherwise. The states `INDETERMINATE`, `NOT_CONFIGURED` and `ASSESSMENT_UNAVAILABLE` are never converted to `WITHIN_LIMIT` or `OUTSIDE_LIMIT` by averaging, rounding, a small interval, or a default, and `NOT_CONFIGURED` is never displayed or counted as `WITHIN_LIMIT`; a state changes only through the result of a later scan. These states are screening observations for personnel review and are not compliance determinations. `INDETERMINATE` is distinct from the occupancy state Uncertain and from the formal decision states of the optional future framework in `zX`.

*Assignment-reference provenance (Ctx 00 issue).* The reference for $s_c$ must record the effective Appendix A amendment set, selected deployment date and area, channel-status terminology and source version. A planning entry marked projected is not automatically an authorized operating assignment. Until E-03 is closed, assignment comparisons remain technical screening indications for reviewer follow-up and shall not be used as findings of unauthorized transmission; the output states and equations below are unchanged.

*Comparison of $s_c$.* Each scan compares the released state with the assignment reference:

| $s_c$ | Assigned | `occupancy_comparison` |
|:----------|:---------|:-----------------------|
| Occupied | yes | `CONSISTENT` |
| Occupied | no | `UNASSIGNED_OCCUPIED` |
| Free | yes | `ASSIGNED_FREE` |
| Free | no | `CONSISTENT` |
| Uncertain | either | `INDETERMINATE` |

An Uncertain state is never counted as `CONSISTENT` or `ASSIGNED_FREE`.

*Screening and alert rules.* The screening rules of this system are the two comparisons above. Its alert rules are those of Phase 4 (Alerting Rules), which read the fields of this package. No other screening or alert rule is adopted for the admitted outputs; a rule that compares $P_c$ with a limit is added only when DI-10 closes.

Table 1.7 summarizes the top-level requirement material carried by this design document. These targets characterize screening/support performance; meeting them does not certify regulatory compliance. Their normative status is governed by the approved Requirements Baseline and its controlling Project Definition Baseline; this document does not independently admit, approve, or revise a requirement. Requirement identifiers shall match those of the approved Requirements Baseline. They are distinct from the R0–R3 change-control connectors of `Workflow`, and the bare form R$n$ shall not be used for requirements. Verification procedures and open-item status are mapped in Table 1.10.

| **ID** | **Requirement** | **Target** |
|:--------|:------------------------------------|:-----------------------------------------------------------------------------------------------------------------------------------------------|
| FRQ-001 | Frequency range | 87.5–108 $\mathrm{MHz}$ |
| SCN-001 | Full-band scan period | $\leq 10\,\mathrm{s}$ |
| OCC-001 | Occupancy detection | $P_{fa} \le 5\%$, $P_d \ge 95\%$ at SNR $\ge 0$ dB |
| OCC-002 | Free-state release guardrail | Sensitivity margin $\ge 10\,\mathrm{dB}$ (Section [sec:release]) |
| PWR-001 | Absolute power accuracy | $\pm 3$ dB (provisional design target, post-calibration) |
| MAP-001 | Channel-frequency mapping integrity | $\pm 5\,\mathrm{kHz}$ at 100 MHz (supporting acquisition criterion) |
| AVL-001 | Uptime | $\ge 95\%$ over a 30-day run |
| SCL-001 | Scalability | $\ge 5$ sensors feeding one central DB |

Top-level requirements.

### HackRF One Hardware Characterization

Gain chain: 
The HackRF receiver path provides three digitally controlled gain stages: RF amplifier (AMP, 0/14 dB, fixed step), LNA (0–40 dB, 8 dB steps), and VGA (0–62 dB, 2 dB steps). The current calibrated-screening baseline uses declared **fixed** gains. Individual gain settings and amplifier state shall be recorded with each acquisition, and clipping/integrity checks remain mandatory because a fixed gain value alone does not demonstrate valid acquisition. AGC is not part of the current baseline; it may be evaluated as an alternative only after separate validation and explicit admission into the Requirements Baseline. Recommended starting point for a moderate-signal urban/rooftop site: RF amp off (0 dB), $\text{LNA}=16\,\mathrm{dB}$, $\text{VGA}=20\,\mathrm{dB}$, then adjust per site using the overload checks in Section 1.10.

Noise figure and dynamic range: 
The noise figure is estimated in bench tests using the *gain method*:

$$
NF \approx P_{n,\text{out}} \;(\text{integrated in } B) \;-\; (-174 +
 10\log_{10} B) \;-\; G_{\text{total}}
 \quad [\mathrm{dB}],
$$

where $P_{n,\text{out}}$ is the measured output noise power with the input terminated in 50 Ω, $B$ the measurement bandwidth, and $G_{\text{total}}$ the total applied gain. The usable dynamic range and compression behavior shall be characterized empirically for the deployed gain configuration. No universal 60 dB dynamic-range requirement is imposed by the current baseline; adequacy is established by validation of the admitted occupancy and calibrated-power outputs under the intended signal environment.

Frequency-reference characterization. 
The stock crystal is specified at roughly $\pm 20$ ppm; at 100 $\mathrm{MHz}$ this is up to $\pm 2\,\mathrm{kHz}$. For the current occupancy/power baseline, the frequency-reference state and any correction needed to preserve channel-frequency mapping shall be recorded per device. Carrier-frequency error is not a current required measurand. A TCXO, GPSDO, or equivalent disciplined reference becomes mandatory only if a later admitted measurement objective requires accuracy or stability that cannot be demonstrated with the baseline reference/verification method.

Power Calibration: 
HackRF reports uncalibrated digital power; calibrated received-power screening therefore requires an amplitude-correction model tied to a defined receiver reference plane and to the active fixed-gain configuration. The correction is written $C_{\text{cal}}(f,g)$, in dB, where $g$ denotes the declared gain state (gain stages and amplifier state); this is the only name used for it in the document set. It is applied in the estimator of Phase 2 (Channel power integration), which is the single definition of $P_c$. The correction shall be established at enough frequencies and gain conditions to demonstrate the required power accuracy over the operating band; using at least five frequencies is a reference implementation, not a universal requirement. The calibration record identifier, applicable hardware/firmware configuration, reference plane, reference source, and validity state shall be retained. The correction shall be established against a signal source or power meter whose level at the receiver reference plane is traceable to a national or international standard, and its identifier, calibration date, and uncertainty are recorded in the calibration record. This calibration reference shall not be the T3 reference used to verify PWR-001 (Phase 2): the two shall be different instruments with independent traceability, and PWR-001 is not verified when they coincide. The identity of the traceable source is item DI-09 of the deferred-item register. Periodic verification compares the calibrated power $P_c$ (by the estimator of Phase 2) of a continuous-wave source of known level at the receiver reference plane, placed at the centre of a channel, with that level. The operator performs it, on the bench or in place, at the active gain state and at intervals not exceeding the declared interval $T_{\text{ver}}$ (item DI-09), with at least one verified frequency inside the served span of each capture that uses the record. The capture of a verification is diagnostic: it is made outside the scan plan while the scan is stopped, carries a verification identifier in its capture metadata, writes no admitted-output record, and is exempt from `CAL_INVALID`; a capture without the identifier is never exempt. Every verification, passed or not, is retained in an append-only log of the calibration record with its time, capture, gain state, frequency, source identifier, known level, $u_{\text{ver}}$, $U_{\text{cal}}$ in force, $r_{\text{ver}}$ and outcome. The verification residual $r_{\text{ver}}$, in dB, is the calibrated power minus the known level. Let $U_{\text{cal}}$ be the calibration term of $U_{P,c}$ in force (Uncertainty of $P_c$) and $u_{\text{ver}}$ the uncertainty of the known level at the reference plane in that verification, including the repeatability of the reading; the source may be the calibration source or another. A verification at a frequency counts for every capture whose served span contains it and is logged against each; the verified frequencies of a capture are those declared for it in the record, at least one in a channel that it serves, outside the DC guard. A verification with $u_{\text{ver}}\ge U_{\text{cal}}$ cannot demonstrate the correction and counts as not performed. The active correction can no longer be demonstrated when $|r_{\text{ver}}|>U_{\text{cal}}-u_{\text{ver}}$ at a verified frequency, or when no verification that passes this criterion has been performed within $T_{\text{ver}}$ before the start of the scan, counted from the first passing verification of the record or from the last such verification, separately for each capture and gain state; `CAL_INVALID` is then raised for the captures whose served span contains a failing frequency or, for a lapse, whose interval has expired, and calibrated-power reporting is not evaluable (`zV`). A record that declares no $T_{\text{ver}}$, or a verification that states no $u_{\text{ver}}$, cannot show that the correction is verified, and `CAL_INVALID` is raised. It clears when a valid record is activated after verification or, for a drift or a lapse, when a verification that passes the criterion is performed at every frequency that failed (for a lapse, at the verified frequencies of the capture); the absence of an active valid correction clears only by the activation of a valid record, and the flag clears when no cause remains. A record is activated only at a scan boundary and after its plan check, which rejects the activation if it fails; a candidate record is applied by the verification capture only. A verification interrupts the scan; it is announced by a health point with the state verification, which suppresses the sensor-offline alert, and it counts as downtime for AVL-001. A record applies only to the hardware and firmware configuration stated in it, and any other configuration has no active valid record.

Candidate future field-strength estimation — outside current baseline: 
If field strength is later admitted as a required measurand, a calibrated antenna factor $AF(f)$ for the monitoring antenna may support:

$$
E\,[\mathrm{dB}\mu\mathrm{V/m}] = P_r\,[\mathrm{dBm}] + 107 + AF(f)\,[\mathrm{dB/m}],
$$

since a 0 dBm signal in a 50 Ω system corresponds to 107 dB$\mu$V. $AF(f)$ is taken from the antenna datasheet or measured in an open-area test against a reference field.

