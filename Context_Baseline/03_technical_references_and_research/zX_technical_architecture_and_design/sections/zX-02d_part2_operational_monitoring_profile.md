<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 6 de 19  |  anterior: zX-02c_part2_validation_and_performance.md  |  siguiente: zX-02e_part2_evidence_management.md
origen: "Technical architecture and design.md", líneas 1105-1400 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Operational Monitoring Profile and Deployment Controls

The operational monitoring profile defines how a validated monitoring node is configured, commissioned, operated, supervised, maintained, and withdrawn from service.

Each deployment shall operate under an identified profile

$$
\mathcal{P}_{\mathrm{mon}}.
$$

The profile shall define:

- monitoring purpose and jurisdiction;

- service and frequency range;

- applicable measurands;

- approved hardware;

- software and parameter baseline;

- acquisition policy;

- calibration requirements;

- evidence-retention profile;

- communication and health requirements;

- applicable assessment rules.

#### Verification Profile

Each operational monitoring profile shall reference a controlled Verification Profile

$$
\mathcal{P}_{\mathrm{ver}}.
$$

For every measurement capability permitted to enter the routine regulatory- assessment path, $\mathcal{P}_{\mathrm{ver}}$ shall define:

- verification class;

- verification method;

- required reference source;

- verification interval;

- warning interval or warning condition, when applicable;

- mandatory acceptance criteria;

- warning criteria;

- minimum number of valid verification observations;

- treatment of inconclusive verification;

- action required after verification failure;

- action required after verification expiry; and

- Verification Profile identifier and revision.

The interval shall be measured from the latest accepted verification event applicable to the active operational baseline. Let

$$
t_{\mathrm{last\_verify}}
$$

denote the time of the latest accepted verification and let

$$
\Delta t_{\mathrm{ver}}
$$

denote the required interval in the active Verification Profile. The verification becomes overdue when

$$
t_{\mathrm{now}}-t_{\mathrm{last\_verify}}>\Delta t_{\mathrm{ver}}.
$$

A value of $\Delta t_{\mathrm{ver}}$ shall not be supplied by an implementation default unless that value is explicitly authorized by the active Verification Profile. If no applicable active Verification Profile can be resolved, the verification state shall be `VERIFICATION_INCONCLUSIVE` and the affected capability shall not enter the routine regulatory-assessment path.

#### Operational Baseline

$$
\mathcal{B}_{\mathrm{op}}
    =
    \{
    B_{\mathrm{HW}},
    B_{\mathrm{FW}},
    B_{\mathrm{SW}},
    B_{\mathrm{PROC}},
    B_{\mathrm{PARAM}},
    B_{\mathrm{CAL}},
    B_{\mathrm{PROFILE}}
    \}.
$$

An unapproved configuration shall not silently inherit the validated status of an approved baseline.

#### Commissioning

Commissioning shall verify:

1.  node and hardware identity;

2.  RF-path installation;

3.  receiver configuration;

4.  software/procedure versions;

5.  parameter-set version;

6.  frequency-reference operation;

7.  calibration validity;

8.  time reference;

9.  sample-stream integrity;

10. absence of persistent overload;

11. evidence generation;

12. communication with supervision;

13. successful test observation.

The commissioning states are:

$$
\{
    \texttt{COMMISSIONED},
    \texttt{CONDITIONALLY\_COMMISSIONED},
    \texttt{NOT\_COMMISSIONED}
    \}.
$$

#### Node Operational States

- **`OPERATIONAL`:** Approved configuration and mandatory measurement capabilities are available.

- **`DEGRADED`:** Limited capability remains available under explicit qualification.

- **`MAINTENANCE`:** The node is intentionally removed from routine monitoring.

- **`OUT_OF_SERVICE`:** The node shall not produce measurements for routine regulatory assessment.

- **`CONFIGURATION_MISMATCH`:** The active configuration differs from the approved baseline.

#### Determination of the Node Operational State

The node state is the first of the following that holds, in this order. `CONFIGURATION_MISMATCH`: the identifier of the active configuration differs from that of the approved baseline. `OUT_OF_SERVICE`: a health condition classified `NODE_BLOCKING` is active. `MAINTENANCE`: an operator action recorded with the state has removed the node from routine monitoring; this state is never inferred from a health condition. `DEGRADED`: a health condition classified `MEASUREMENT_BLOCKING` or `QUALIFYING` is active, and the affected capability is declared by the active monitoring profile. `OPERATIONAL`: otherwise. A condition classified `INFORMATIONAL` does not change the node state. The order and the mapping of health classes to states are defaults of this document.

#### Acquisition Policies

Supported policies may include:

- `CONTINUOUS`;

- `PERIODIC`;

- `SCHEDULED`;

- `EVENT_TRIGGERED`;

- `OPERATOR_REQUESTED`.

The active acquisition mode shall be retained with each observation.

#### Node Health Model

$$
\mathcal{H}
    =
    \{
    H_{\mathrm{RF}},
    H_{\mathrm{SDR}},
    H_{\mathrm{REF}},
    H_{\mathrm{TIME}},
    H_{\mathrm{HOST}},
    H_{\mathrm{STORE}},
    H_{\mathrm{COMM}},
    H_{\mathrm{SW}}
    \}.
$$

Each health condition shall be classified as:

- `INFORMATIONAL`;

- `QUALIFYING`;

- `MEASUREMENT_BLOCKING`;

- `NODE_BLOCKING`.

#### Frequency-Reference Supervision

The frequency-reference state shall be represented as:

$$
\{
    \texttt{REFERENCE\_VALID},
    \texttt{REFERENCE\_DEGRADED},
    \texttt{REFERENCE\_INVALID}
    \}.
$$

A carrier-frequency measurement requiring calibration shall not receive `VALID` status when the reference is `REFERENCE_INVALID`.

#### Degraded Operation

Node capability may be represented as

$$
\mathcal{C}_{\mathrm{node}}
    =
    \{
    C_{\mathrm{acquire}},
    C_{\mathrm{frequency}},
    C_{\mathrm{power}},
    C_{\mathrm{store}},
    C_{\mathrm{assess}},
    C_{\mathrm{communicate}}
    \}.
$$

Each capability may independently be available, qualified, or unavailable.

#### No Automatic Regulatory Actuation

The system shall not independently establish formal regulatory compliance or non-compliance. This restriction applies even when all measurement, validation, and authorization checks pass.

A node may automatically acquire observations, process measurements, apply configured decision rules, generate evidence-backed alerts, and request review.

It shall not independently initiate enforcement, transmitter control, countermeasures, or other external regulatory actuation solely from an automated assessment result.

#### Operational Measurement Eligibility

An observation may enter the routine regulatory measurement path only when all independently controlled lifecycle conditions required for that measurand are satisfied. Define

$$
E_{\mathrm{op}}
    =
    E_{\mathrm{profile}}
    \land
    E_{\mathrm{baseline}}
    \land
    E_{\mathrm{validation}}
    \land
    E_{\mathrm{domain}}
    \land
    E_{\mathrm{node}}
    \land
    E_{\mathrm{cal}}
    \land
    E_{\mathrm{verify}}
    \land
    E_{\mathrm{acq}}.
$$

The predicates shall be evaluated as follows:

- **$E_{\mathrm{profile}}$** True only when an approved operational monitoring profile is active.

- **$E_{\mathrm{baseline}}$** True only when the active hardware, firmware, software, procedure, parameter, calibration, and profile baseline matches an approved operational baseline.

- **$E_{\mathrm{validation}}$** True only when the applicable measurement procedure is `VALIDATED`, or is `CONDITIONALLY_VALIDATED` and the requested observation lies within the explicitly restricted validated domain.

- **$E_{\mathrm{domain}}$** True only when the observation conditions lie within the applicable declared validation domain or an explicitly validated extension.

- **$E_{\mathrm{node}}$** True for `OPERATIONAL` operation when the requested capability is available. For `DEGRADED` operation, it is True only when the requested capability is explicitly available or qualified and the active monitoring profile permits that qualified use. It is False for `MAINTENANCE`, `OUT_OF_SERVICE`, and `CONFIGURATION_MISMATCH`.

- **$E_{\mathrm{cal}}$** True only when all calibration states required by the measurand are current and valid.

- **$E_{\mathrm{verify}}$** True only when the verification state is `VERIFIED`, or `VERIFIED_WITH_WARNING` when the active Verification Profile explicitly permits continued use of the affected capability. It is False for `VERIFICATION_FAILED`, `VERIFICATION_INCONCLUSIVE`, and `VERIFICATION_OVERDUE`.

- **$E_{\mathrm{acq}}$** True only when acquisition conditions satisfy the applicable measurement-acceptance requirements.

The states `NOT_VALIDATED` and `VALIDATION_INCOMPLETE` shall set $E_{\mathrm{validation}}=\mathrm{False}$.

If

$$
E_{\mathrm{op}}=\mathrm{False},
$$

the observation may be retained for diagnostics or other explicitly authorized non-regulatory purposes but shall not enter the routine regulatory-assessment workflow.

