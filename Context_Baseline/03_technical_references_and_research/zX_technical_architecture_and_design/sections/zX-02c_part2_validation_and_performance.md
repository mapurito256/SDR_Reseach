<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 5 de 19  |  anterior: zX-02b_part2_reference_implementation_parameters.md  |  siguiente: zX-02d_part2_operational_monitoring_profile.md
origen: "Technical architecture and design.md", líneas 846-1104 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Validation and Performance Characterization of the Measurement Procedure

The carrier-centre-frequency procedure shall be validated before its outputs are used as technical support to compliance assessment.

Validation applies to a defined configuration baseline

$$
\mathcal{B}_{\mathrm{meas}}
    =
    \{
    B_{\mathrm{HW}},
    B_{\mathrm{FW}},
    B_{\mathrm{SW}},
    B_{\mathrm{PROC}},
    B_{\mathrm{PARAM}},
    B_{\mathrm{CAL}}
    \}.
$$

#### Validation Objectives

Validation shall determine whether the procedure:

1.  produces acceptable carrier-frequency error;

2.  provides adequate repeatability;

3.  correctly detects and selects the intended signal;

4.  identifies invalid or qualified measurement conditions;

5.  behaves predictably when fallback estimators are required;

6.  preserves measurement traceability;

7.  supports an adequate uncertainty model;

8.  rejects or qualifies observations outside the validated domain.

#### Declared Validation Domain

The validation domain shall specify at least:

- RF frequency;

- input power;

- SNR;

- sample rate;

- receiver gain;

- modulation condition;

- observation duration;

- frequency-reference state;

- tuning offset;

- adjacent-channel and interference conditions.

It may be represented as a Cartesian product over the declared validation dimensions:

$$
\mathcal{D}_{\mathrm{val}}
    =
    \prod_{q\in\mathcal{Q}_{\mathrm{val}}}\mathcal{X}_q,
$$

where $\mathcal{Q}_{\mathrm{val}}$ indexes every validation dimension listed above and $\mathcal{X}_q$ is its declared set of tested values or conditions. No listed dimension shall be omitted from the domain representation.

Operational measurements outside this domain shall not automatically inherit the validated performance claim.

#### Reference Measurement Chain

Validation shall identify:

- reference signal source;

- reference frequency source;

- calibration identifiers;

- reference uncertainty;

- RF interconnection path;

- intermediate RF components;

- environmental conditions where relevant.

Let the reference frequency be

$$
f_{\mathrm{ref}}
$$

with standard uncertainty

$$
u_{\mathrm{ref}}.
$$

#### Validation Test Classes

The minimum validation programme shall include:

- **V1 — Frequency-Accuracy Characterization:** For observation $i$,

$$
e_i
          =
          \hat{f}_{c,i}
          -
          f_{\mathrm{ref},i}.
$$

Characterize mean error, standard deviation, and maximum absolute error.

- **V2 — Repeatability:** Use repeated independent acquisitions under nominally unchanged conditions.

- **V3 — SNR and Input-Level Sensitivity:** Measure candidate detection, measurement availability, frequency error, fallback rate, and invalidating conditions over the declared signal domain.

- **V4 — Receiver-Gain Robustness:** Identify inadequate-sensitivity, usable-gain, and overload regions.

- **V5 — Offset-Tuning and Frequency-Axis Validation:** Verify invariance of the reconstructed RF frequency under permitted tuning offsets and detect sign, indexing, or double-offset errors.

- **V6 — Modulation-Condition Robustness:** Compare estimator behaviour under representative FM modulation conditions.

- **V7 — Adjacent-Signal and Interference Robustness:** Evaluate incorrect candidate selection, merging, carrier bias, edge bias, and centroid displacement.

- **V8 — DC and I/Q Artefact Validation:** Characterize artefact-detection effectiveness and false rejection.

- **V9 — Acquisition-Failure Detection:** Verify controlled clipping, sample-loss, or related integrity failures.

- **V10 — Fallback-Estimator Validation:** Establish the permitted operating domain, error, repeatability, and failure modes of every authorized fallback estimator.

#### Performance Metrics

For condition $d$,

$$
P_{\mathrm{det}}(d)
    =
    \frac{
        N_{\mathrm{candidate\ detected}}
    }{
        N_{\mathrm{trials}}
    },
$$

$$
P_{\mathrm{meas}}(d)
    =
    \frac{
        N_{\mathrm{VALID}}
        +
        N_{\mathrm{QUALIFIED}}
    }{
        N_{\mathrm{trials}}
    },
$$

and

$$
P_{\mathrm{invalid}}(d)
    =
    \frac{
        N_{\mathrm{INVALID}}
    }{
        N_{\mathrm{trials}}
    }.
$$

Where false selection is possible,

$$
P_{\mathrm{false\ select}}(d)
    =
    \frac{
        N_{\mathrm{incorrect\ candidate}}
    }{
        N_{\mathrm{trials}}
    }.
$$

`NOT_EVALUABLE` observations shall not be silently removed from performance reporting.

#### Measurement-Uncertainty Evaluation

A generic model may be expressed as

$$
\hat{f}_{c}
    =
    f_{\mathrm{obs}}
    +
    \delta_{\mathrm{ref}}
    +
    \delta_{\mathrm{proc}}
    +
    \delta_{\mathrm{bias}}.
$$

Where justified, a combined standard uncertainty may be written as

$$
u_c
    =
    \sqrt{
        u_{\mathrm{ref}}^2
        +
        u_{\mathrm{repeat}}^2
        +
        u_{\mathrm{resolution}}^2
        +
        u_{\mathrm{bias}}^2
        +
        u_{\mathrm{other}}^2
    }.
$$

Covariance terms shall be included when contributions are correlated.

Expanded uncertainty may be expressed as

$$
U=ku_c,
$$

with the coverage factor $k$ reported explicitly.

#### Validation States

Criterion-level states are

$$
\{
    \texttt{SATISFIED},
    \texttt{NOT\_SATISFIED},
    \texttt{NOT\_TESTED}
    \}.
$$

Procedure-level states are:

- **`VALIDATED`:** All mandatory criteria are satisfied throughout the declared validation domain.

- **`CONDITIONALLY_VALIDATED`:** All mandatory criteria are satisfied only within an explicitly documented restricted subset of the declared validation domain or under additional recorded operating restrictions.

- **`NOT_VALIDATED`:** One or more mandatory criteria are not satisfied.

- **`VALIDATION_INCOMPLETE`:** One or more mandatory criteria remain untested.

A missing test shall not be interpreted as successful validation.

