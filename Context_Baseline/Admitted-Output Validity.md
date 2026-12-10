# Admitted-Output Validity

*Short form in the document set: `zV` (see `00_sdr_sensor_design`, Table 1.2). This document covers the validity framework of the admitted outputs only; the candidate carrier-frequency procedure, validation program, commissioning, Verification Profile, operational eligibility, evidence integrity and assessment states are in `Technical architecture and design` (`zX`), not here.*

## Authoritative Project Boundary — Current Scope

The project is limited to calibrated screening and technical support to compliance assessment. The system may provide calibrated measurements, monitoring records, quality indicators, uncertainty information, alerts, and other technical evidence to support review by the responsible regulatory personnel. It shall not independently establish formal regulatory compliance or non-compliance.

The complete Compliance-Grade / Conditional Compliance-Grade / MQR / MCC qualification framework is not required by the current project scope and shall not be incorporated as a system requirement. References to that framework in supporting technical sources shall be treated as design or assurance proposals outside the current Requirements Baseline unless a future documented stakeholder-approved scope change explicitly introduces formal compliance-grade measurement certification.

Calibration, traceability, uncertainty or quality characterization, acquisition integrity, measurement-validity checks, hardware limitations, and reviewable technical evidence remain applicable where source-supported and necessary for screening/support. This boundary does not establish any new operational facts or approve additional measurands.

**Source role and interpretation.** The Project Definition Baseline (approved output of Ctx 00) fixes the project scope; the Requirements Baseline (approved output of Ctx 01) admits requirements within that scope (both defined in `Workflow`). The documents of the set supply supporting technical evidence within the Project Definition Baseline scope; they cannot expand that scope. Throughout the set, Compliance-Grade, Conditional Compliance-Grade, Measurand Qualification Register (MQR), Measurand Capability Certificate (MCC), and all associated certification, registry, certificate validity, renewal, revocation, independent qualification, and formal-decision eligibility provisions are optional future assurance proposals, not current mandatory system requirements. The measurement-validity states, the gates and the Admitted-Output Validity Matrix are current for the admitted outputs and are not among these provisions. References to formal regulatory decisions or certification-based state transitions describe that future proposal only, even where mandatory wording is retained. No local procedure, certificate, operator override, or validation result supersedes this boundary.

Compatible technical constraints and qualification evidence remain screening/support guidance, subject to source-supported requirements admission. Calibration certificates and calibration records provide measurement traceability; they do not imply MCC issuance or compliance-grade certification. Broader measurand lists, acquisition products, and reference configurations do not independently expand the current Project Definition Baseline scope.

## Current Requirements-Admission Interpretation

For the current project, only FM channel occupancy and calibrated received power are admitted as required measurement outputs. Alternative acquisition settings, gain strategies, calibration hierarchies, hardware-capability classifications, and additional measurands described elsewhere in the document set (in particular in `Technical architecture and design`) remain candidate implementation or validation evidence unless explicitly admitted into the versioned Requirements Baseline. The current operational baseline uses a deployment-validated sample rate, declared fixed receiver gain with acquisition-integrity checks, and only the minimum calibration/verification necessary for occupancy and calibrated received-power screening. AGC, additional measurands, and certification machinery remain non-baseline unless separately validated and explicitly admitted.

## Regulatory-coverage interface (R0-REG-01 accepted)

The Regulatory Source List, once verified, and any source-to-measurand coverage and scope-disposition register are owned by `00_sdr_sensor_design` and are governed by Ctx 00 of `Workflow`. The R0-REG-01 clarification (ACCEPT, 23 November 2026) distinguishes the full regulatory obligation inventory from the current admitted screening outputs $P_c$ and $s_c$; Ctx 00 freeze remains OPEN. Discovery of further regulatory measurands or technical obligations does not change the admitted-output set, the AOVM-2 classes, its flag precedence, or release rules. Any such impact requires a controlled baseline decision and, if relevant, a separately verified revision of this validity matrix. Occupancy assignment consistency is a screening comparison, not an autonomous formal compliance finding.

## Purpose

This document owns the measurement-validity gates, states and transition contract, the Admitted-Output Validity Matrix that assigns the validity state on which the release of each admitted output depends, and the current capability baseline. The release rule itself is owned by `00_sdr_sensor_design` (see *Release and retention*). It does not define the outputs or their estimators, which are defined in `00_sdr_sensor_design`.

**Definition ownership.** The acquisition capture plan, estimators, occupancy detector, calibration model, and release rule of the two admitted outputs are defined in `00_sdr_sensor_design`; their validity framework is the Admitted-Output Validity Matrix of this document (`zV`). Where any other document of the set restates either of them differently, those owners prevail and the difference is a defect to be corrected.

## Measurement-Acceptance Gates

The procedure shall evaluate the applicable deterministic measurement-validity gates before releasing an admitted output for calibrated screening and technical support to compliance assessment, subject to the Admitted-Output Validity Matrix and its output-specific release rules.

- **Gate A1 — Configuration Validity:** Supported receiver configuration, valid frequency span, and complete configuration metadata are required.

- **Gate A2 — Acquisition Integrity:** Clipping, sample loss, buffer overrun, or corrupted acquisition (for the admitted outputs, materialized by the flags `RX_OVERFLOW`, `FRAME_DROPPED`, `ADC_CLIP` and `HEADROOM_LOW`; no other corruption flag exists in AOVM-2) shall be classified according to the active controlled measurement-validity matrix. No acquisition-integrity condition shall be assigned a qualifying or invalidating consequence solely by implementation default.

- **Gate A3 — Calibration Validity:** A valid amplitude-calibration record for the frequency, gain state, and reference plane of the measurement, and a valid receiver noise-response template for the capture's sample rate, FFT grid, window, and gain state, are required (for the admitted outputs, the template is required for occupancy and qualifying for power: see `TEMPLATE_INVALID`). A valid frequency-reference state is additionally required for a carrier-frequency comparison; it does not enter the validity of the admitted outputs.

- **Gate A4 — Spectral-Estimate Validity:** Sufficient samples, complete FFT frames, finite spectral values, valid frequency mapping, and processing metadata are required.

- **Gate A5 — Candidate Validity** (candidate pipeline only; not applicable to the admitted outputs): At least one signal region shall satisfy the active candidate-validation criteria.

- **Gate A6 — Estimator Validity** (candidate pipeline only; not applicable to the admitted outputs): A finite estimate satisfying the selected estimator’s validity conditions is required.

- **Gate A7 — Evidence Completeness:** The mandatory evidence defined by the active operational monitoring profile shall be available.

## Measurement-Validity States

The measurement procedure shall assign one of:

- **`VALID`:** All mandatory measurement gates are satisfied.

- **`QUALIFIED`:** The measurement remains usable but one or more non-invalidating conditions shall accompany the result.

- **`INVALID`:** A configuration, acquisition, processing, or integrity failure prevents the result from being treated as a valid measurement.

- **`NOT_EVALUABLE`:** The declared measurand or required calibration cannot be established adequately.

The precedence is

$$
\boxed{
        \texttt{INVALID}
        >
        \texttt{NOT\_EVALUABLE}
        >
        \texttt{QUALIFIED}
        >
        \texttt{VALID}
    }
$$

where “$>$” denotes control precedence.

A diagnostic confidence score shall not alter this precedence.

## Measurement-Validity Transition Contract

Measurement-validity state shall be determined by a controlled transition function

$$
S_{\mathrm{meas}}
    =
    \Phi_{\mathrm{valid}}
    (
    G_{A1},\ldots,G_{A7},
    F_1,\ldots,F_q
    ),
$$

where $G_{Ai}$ are measurement-acceptance-gate results and $F_j$ are active quality conditions or flags. This is the generic contract; for the admitted outputs only $G_{A1},\ldots,G_{A4}$ and the flags of Table 1 enter $\Phi_{\mathrm{valid}}$ (see *Admitted-Output Validity Matrix*).

Each evaluated gate outcome and active flag condition shall resolve to exactly one control class for each output to which it applies under the active controlled validity matrix. The applicable class may depend on triggering thresholds or severity conditions fixed in that matrix:

$$
\{
    \texttt{INFORMATIONAL},
    \texttt{QUALIFYING},
    \texttt{INVALIDATING},
    \texttt{NOT\_EVALUABLE}
    \}.
$$

The controlled validity matrix shall define, for every gate or flag:

- triggering condition;

- control class;

- producer and scope (scan, capture, or channel);

- resulting minimum measurement-validity state, fixed by the class: `INVALIDATING` gives `INVALID`, `NOT_EVALUABLE` gives `NOT_EVALUABLE`, `QUALIFYING` gives `QUALIFIED`, and `INFORMATIONAL` gives none;

- clearing or recovery condition; and

- validation source or criterion identifier.

The state shall then be assigned using the following precedence:

$$
\texttt{INVALID}
    >
    \texttt{NOT\_EVALUABLE}
    >
    \texttt{QUALIFIED}
    >
    \texttt{VALID}.
$$

Accordingly:

- any active `INVALIDATING` condition shall produce `INVALID`;

- in the absence of an invalidating condition, any active `NOT_EVALUABLE` condition shall produce `NOT_EVALUABLE`;

- in the absence of the above, any active `QUALIFYING` condition shall produce `QUALIFIED`;

- otherwise the measurement shall be `VALID`.

Informational conditions shall not alter the measurement-validity state. The classification of a quality flag shall not be inferred from its name; it shall be taken only from the active controlled validity matrix.

If the applicable controlled validity matrix is absent or inactive, no flag can be classified, both validity states are `NOT_EVALUABLE`, and `validity_matrix_rev` records `none`. If the matrix cannot resolve an active gate (A1 to A4) or flag condition of its table for an output, that condition counts as an active `NOT_EVALUABLE` condition for that output only, with the scope and pass of its row when the row is known and scan scope and pass 1 otherwise, and is combined with the others by the precedence above, so that an active `INVALIDATING` condition still gives `INVALID`. It is carried in `validity_flags` under the reserved name `UNRESOLVED_CONDITION`. The flags of the last row of the table are informational and are never unresolved. No unresolved condition gives `VALID`.

The measurement record shall retain the validity-matrix identifier and revision used to obtain the state. A matrix is controlled when it carries a revision identifier, is approved under change control, and is stored with every record; a row whose Basis is Proposal, or whose trigger uses a number with an open item in the deferred-item register of `00_sdr_sensor_design` (Basis marked "… open"), is provisional until that item closes (DI-12 for `HEADROOM_LOW`, DI-01 for `DC_GUARD`, DI-05 for `VACANT_SET_INSUFFICIENT`, DI-02 for `IMAGE_SUSPECT`). The matrix is verified by the AOVM-2 fault-injection verification of `00_sdr_sensor_design`, which compares the stored flags and states with those the matrix prescribes.

## Admitted-Output Validity Matrix

The measurement-validity states, their precedence, and the transition contract defined above apply to the two admitted outputs. Each output is evaluated separately for every channel and full-band scan. This subsection is the controlled validity matrix those definitions require; its identifier and revision shall be stored with every record as `validity_matrix_rev`.

For the admitted outputs, this matrix replaces the suppression dispositions of `zX`, the release conditions and flag precedence of `zX`, and any implementation default. Gates A5 (candidate validity), A6 (estimator validity) and A7 (evidence completeness) do not apply to them; for the admitted outputs, A7 is a separate state domain and $G_{A7}$ is not an input to their measurement validity. The remaining gates map to the flags of the table: A1 to `CONFIG_INVALID` and `GAIN_STATE_MISSING`; A2 to `RX_OVERFLOW`, `FRAME_DROPPED`, `ADC_CLIP` and `HEADROOM_LOW`; A3 to `CAL_INVALID` and `TEMPLATE_INVALID`; A4 to `SPECTRUM_INVALID`. The tests that raise these flags are defined in `00_sdr_sensor_design` (Acquisition and calibration checks).

| **Flag (aliases)**                                       | **Producer; scope; pass**                 | **Trigger**                                                                                                                                                                                                                                                             | **Clears when**                                                                                                                                                                                                                    | **Occ.** | **Power** | **Basis**                                                  |
|:------------------------|:------------|:---------------------|:-----------------|:----:|:-----:|:--------|
| `CONFIG_INVALID`                                         | Gate A1 check at scan start; scan; 1      | Sample rate, FFT size, window, or averaging count not that of the active calibration record; AGC enabled; channel assigned to a capture that does not serve it for the reason of the span or of the image under the active record; or incomplete configuration metadata | The next scan whose configuration passes the check                                                                                                                                                                                 |   INV    |    INV    | `00` acquisition checks                                    |
| `RX_OVERFLOW` (`SAMPLE_LOSS`)                            | Driver stack, writer; scan; 1             | Receive overflow during the scan                                                                                                                                                                                                                                        | The next scan without one                                                                                                                                                                                                          |   INV    |    INV    | `00` writer                                                |
| `FRAME_DROPPED`                                          | Writer; scan; 1                           | Sequence gap in published frames                                                                                                                                                                                                                                        | The next scan without one                                                                                                                                                                                                          |   INV    |    INV    | `00` writer                                                |
| `GAIN_STATE_MISSING`                                     | Acquisition; capture; 1                   | LNA gain, VGA gain, or amplifier state of the capture absent from its record, unknown, or not traceable to it                                                                                                                                                           | The next capture with the state recorded                                                                                                                                                                                           |   INV    |    INV    | `00` acquisition checks                                    |
| `ADC_CLIP` (`GAIN_SATURATION`)                           | Acquisition; capture; 1                   | A retained raw sample of the capture equals 127 or $-128$                                                                                                                                                                                                               | The next capture with none                                                                                                                                                                                                         |   INV    |    INV    | `00` acquisition checks                                    |
| `HEADROOM_LOW`                                           | Acquisition; capture; 1                   | $H_{\mathrm{ADC}}<6$ dB of the capture, `ADC_CLIP` not raised                                                                                                                                                                                                           | The next capture with $H_{\mathrm{ADC}}\ge 6$ dB                                                                                                                                                                                   |    I     |     Q     | Proposal                                                   |
| `SPECTRUM_INVALID`                                       | Spectral estimation; capture; 1           | Fewer than $M$ complete FFT frames, or a non-finite PSD value in the allocation of a channel assigned to the capture (Gate A4)                                                                                                                                          | The next capture without either                                                                                                                                                                                                    |   INV    |    INV    | `00` acquisition checks                                    |
| `CAL_INVALID`                                            | Calibration supervision; capture; 1       | No active valid amplitude correction $C_{\mathrm{cal}}$ for the frequency, gain state, and reference plane, or periodic verification has found that the active correction can no longer be demonstrated, including the lapse of the verification interval               | A valid record is activated after verification, or, for a drift or a lapse, a verification that passes the criterion of `00` is performed at every frequency that failed (for a lapse, at the verified frequencies of the capture) |    NE    |    NE     | `00` power calibration                                     |
| `TEMPLATE_INVALID`                                       | Calibration supervision; capture; 1       | No active valid noise-response template $S_j$ for the capture’s sample rate, FFT grid, window, and gain state                                                                                                                                                           | A valid template is activated after verification (`00`)                                                                                                                                                                            |    NE    |     Q     | `00` occupancy detection                                   |
| `DC_GUARD`                                               | Capture plan; channel; 1                  | Channel allocation intersects the DC guard of the capture to which the plan assigns it                                                                                                                                                                                  | The next scan in which the plan assigns the channel to a capture whose guard it does not intersect                                                                                                                                 |   INV    |    INV    | `00` capture-plan rules; DI-01 open                        |
| `VACANT_SET_INSUFFICIENT`                                | Detector; capture; 2                      | The detector has run on the capture and $\lvert\mathcal{V}_j\rvert<V_{\min}$                                                                                                                                                                                            | The next capture with $\lvert\mathcal{V}_j\rvert\ge V_{\min}$                                                                                                                                                                      | NE       | Q         | `00` detector; DI-05 open                                  |
| `IMAGE_SUSPECT`                                          | Capture plan; channel; 2                  | Expected image residual exceeds $P_{nf,c}-\Delta_{\mathrm{img}}$; not evaluated, and not raised, when the capture floor is not established ($\lvert\mathcal{V}_j\rvert<V_{\min}$, which includes an empty set) or `CAL_INVALID` is active                               | The next scan in which the condition does not hold                                                                                                                                                                                 | INV      | Q         | `00` capture-plan rules; DI-02 open                        |
| Flags of the candidate carrier-frequency pipeline (note) | `zX` single-target pipeline; record; none | Any of these flags present on an admitted-output record                                                                                                                                                                                                                 | The flag is removed                                                                                                                                                                                                                |    I     |     I     | The admitted outputs do not come from that pipeline (`00`) |

**Table 1.** Admitted-Output Validity Matrix (revision AOVM-2). The rows are in evaluation order. INV: `INVALIDATING`; NE: `NOT_EVALUABLE`; Q: `QUALIFYING`; I: `INFORMATIONAL`. Scope: scan, capture (the channels assigned to it), or channel in its home capture. Pass: see the evaluation order below.

The flags of the candidate carrier-frequency pipeline are `DC_PROXIMITY`, `IQ_RESIDUAL`, `IQ_RESIDUAL_UNVERIFIED`, `BLOCK_REPEATABILITY`, `METHOD_DISAGREEMENT`, `FALLBACK_ESTIMATOR_USED`, `UNCALIBRATED_REFERENCE`, `LOW_SNR`, `HARMONIC_UNVERIFIED`, `AGC_STATE_MISSING`.

The Trigger column gives the trigger of each flag in condensed form. The trigger of a flag is the one stated in `00_sdr_sensor_design` under the name of the flag (acquisition and calibration checks, capture-plan rules, occupancy detection, and writer rules); the triggering condition that the transition contract requires of the matrix is therefore that test, named by the flag and restated here in condensed form; a condensed form that differs from it does not change it, and a difference is a defect of this table.

### Scope and evaluation order

A scan flag affects every channel of the full-band scan. Each channel is assigned to exactly one capture that serves it, its home capture (`00_sdr_sensor_design`, Capture-plan rules); the states of a channel are those of the channel in that capture. A capture flag affects only the channels assigned to the capture; it does not apply to a channel reported by another capture, even one that also serves it. A channel flag affects one channel in one capture. The state of each output of each channel is assigned in a single pass over the rows of the table in table order, except that the detector is placed between two passes:

1. the pass-1 flags (rows 1 to 10) are evaluated; they depend on the acquisition, the configuration, the calibration records and the capture plan only;

2. the occupancy state resulting from pass 1 gives the pre-detector value $v^{(0)}_c$, equal to 1 exactly when that state is `VALID` or `QUALIFIED`;

3. the detector of `00_sdr_sensor_design` forms its provisional floor, its vacant reference set $\mathcal{V}_j$ and $P_{nf,c}$ from the channels assigned to the capture with $v^{(0)}_c=1$ only, and runs on a capture only if at least one channel assigned to it has $v^{(0)}_c=1$;

4. the pass-2 flags (`VACANT_SET_INSUFFICIENT`, `IMAGE_SUSPECT`) are evaluated only for a capture on which the detector ran, from its results; for any other capture they are not evaluated and not raised, and the states follow from the pass-1 flags alone;

5. the final state of each output follows from all active flags by the precedence above, and $v_c$ is 1 exactly when the final occupancy state is `VALID` or `QUALIFIED`; $v_c$ is not fed back into $\mathcal{V}_j$.

No flag depends on a later row or on a state assigned after it, so every assignment is reached in one evaluation. A pass-1 flag that makes occupancy `INVALID` or `NOT_EVALUABLE` for a whole capture cannot co-occur in that capture with a pass-2 flag, because the detector has no input there. Which channels a capture serves is fixed by the capture plan and the active calibration record (its usable span and image rejection) and does not depend on the pass-1 states.

### Primary reason

The field `validity_flags` carries every active flag. The primary reason of a state is the first active flag, in table order, among the flags of the class that fixed the state; informational flags are never primary. `UNRESOLVED_CONDITION` stands after the last row of the table for this purpose, so it is primary when it is the only `NOT_EVALUABLE` condition. This order replaces the reason precedence of `zX`.

### Release and retention

The release rule is owned by `00_sdr_sensor_design`; this subsection restates it for use with the matrix, and where the two differ, `00_sdr_sensor_design` prevails and the difference is a defect of this subsection.

Every record of every scan is retained with its flags, its validity states, and the matrix revision, whatever the state. In this document an output is *released* when the consumers of the output package may use it: the power value when its validity state is `VALID` or `QUALIFIED`, and the occupancy state $s_c$ in every record, as `Uncertain` unless $v_c=1$. Dashboards and reports use released outputs only and identify the others by the validity states and flags; a value that is retained and not released stays in its record for diagnosis.

Release for regulatory assessment does not occur in the current scope, because every record is screening evidence by the Authoritative Project Boundary (stated in `00_sdr_sensor_design` and restated at the head of this document). A calibrated-power value is released for screening only when the power validity state is `VALID` or `QUALIFIED`, with its qualifying flags carried in the record; an `IMAGE_SUSPECT` power value, and a power value whose image test is not evaluated (except when `CAL_INVALID` is active), also records the image residual as an uncertainty contributor. Otherwise the power value is retained and not released. The occupancy state $s_c$ is always released: it is `Uncertain` unless $v_c=1$ (`00_sdr_sensor_design`), and the detector decision and the release inputs are retained for every record.

An output in state `INVALID` or `NOT_EVALUABLE` is not used as verification evidence for that output in the acceptance statistics of the requirements; the other output of the record is judged by its own state, and the records of the AOVM-2 fault-injection verification are the evidence for the matrix itself and are all used.

The processing disposition is derived separately for each output from the validity state of that output, so a record has one disposition for occupancy and one for power: `SCREENING_ONLY` when the state is `VALID` or `QUALIFIED`, and `SUPPRESSED` when it is `INVALID` or `NOT_EVALUABLE`. `SUPPRESSED` applies to the determined value, not to the record: for power, the value is withheld; for occupancy, the determined state is suppressed and $s_c$ is still released, as `Uncertain`. The two can differ, for example occupancy `INVALID` through `IMAGE_SUSPECT` with power `QUALIFIED`; there is no record-level disposition.

Every number that a trigger of the table uses has a value or an item in the deferred-item register of `00_sdr_sensor_design`, and the value applies as declared until its item closes, so that no admitted-output flag receives a consequence by implementation default. The headroom limit of $6$ dB (`HEADROOM_LOW`, DI-12), $\Delta_{\mathrm{img}}$ (`IMAGE_SUSPECT`, proposed $6$ dB, DI-02) and $V_{\min}$ (`VACANT_SET_INSUFFICIENT`, proposed 10 per capture, DI-05) have proposed values.

$W_{\mathrm{DC}}$ (`DC_GUARD`, DI-01) has no proposed value: it is declared in the capture-plan record as a positive width, and a record that declares none has incomplete configuration metadata (`CONFIG_INVALID`). The averaging count $M$ and the validated usable span are values of the active calibration record, and their absence is likewise an incomplete configuration. The verification interval $T_{\mathrm{ver}}$ (DI-09) is declared in the calibration record and the uncertainty $u_{\mathrm{ver}}$ of the source is stated with each verification, and a record that declares no interval, or a verification that states no uncertainty, cannot show that the correction is verified, which is `CAL_INVALID`.

The row whose Basis is Proposal (`HEADROOM_LOW`) is provisional until DI-12 closes; the rows marked DI-01, DI-02 and DI-05 open are provisional until those items close. The occupancy class I of `HEADROOM_LOW` rests on the occupancy decision using ratios to the capture floor and not the absolute level (`00_sdr_sensor_design`); that low headroom without clipping leaves those ratios unaffected is not validated and belongs to the same open item.

The matrix has no flag for overload before the converter; this is a limitation stated in `00_sdr_sensor_design` (acquisition and calibration checks).

For the admitted outputs, the carrier-frequency procedure, the validation program V1–V10, commissioning, the Verification Profile, operational eligibility, evidence integrity, and the assessment states, which are described in `Technical architecture and design` (`zX`) and not in this document, are candidate guidance until admitted. The periodic-verification obligation for the admitted outputs is stated in `00_sdr_sensor_design`.

### Current Practical Capability Baseline

For the present Requirements Baseline, capability claims are required only for the two admitted outputs:

- **Channel occupancy:** supported for screening when the occupancy validity state assigned by the matrix is `VALID` or `QUALIFIED`.

- **Calibrated received power:** supported for screening when the power validity state assigned by the matrix is `VALID` or `QUALIFIED`.

All other quantities discussed in the document set (in particular the candidate measurands of `Technical architecture and design`) are outside the current Requirements Baseline unless later explicitly admitted. “Outside current baseline” shall not be interpreted as “technically impossible”; hardware limitations may still be retained as supporting evidence for future admission decisions. The flags, tests, and consequences behind those states are those of the matrix above and of `00_sdr_sensor_design` (Acquisition and calibration checks); this paragraph adds no condition.
