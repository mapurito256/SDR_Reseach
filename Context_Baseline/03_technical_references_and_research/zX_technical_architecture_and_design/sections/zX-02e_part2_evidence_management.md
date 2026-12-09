<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 7 de 19  |  anterior: zX-02d_part2_operational_monitoring_profile.md  |  siguiente: zX-02f_part2_regulatory_assessment_decision_logic.md
origen: "Technical architecture and design.md", líneas 1401-1552 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Evidence Management, Audit Trail, and Record Integrity

The evidence subsystem shall preserve the applicable provenance relationships across the lifecycle, including the following sequence when those stages occur:

$$
\boxed{
        \text{Observation}
        \rightarrow
        \text{Processing}
        \rightarrow
        \text{Measurement}
        \rightarrow
        \text{Assessment}
        \rightarrow
        \text{Operational Action}
    }
$$

without silently overwriting earlier records.

#### Evidence Object Model

Evidence objects shall include the object types applicable to the observation lifecycle and required by the active evidence-retention profile, drawn from:

- **Observation Record:** Original acquisition and acquisition conditions.

- **Raw Observation Artifact:** Retained I/Q samples or declared retained subset.

- **Derived Processing Artifact:** PSD, baseline, candidate regions, estimator values, and diagnostics.

- **Measurement Record:** Measurand, applicable uncertainty or quality characterization, validity, calibration, and processing provenance.

- **Assessment Record:** Applicable regulatory requirement and decision rule when resolved; otherwise the unresolved-authority evidence or state that prevented resolution; and the assessment result.

- **Review or Action Record:** Authorized review, annotation, escalation, or disposition.

Each object shall have a unique identifier.

#### Evidence Relationships

$$
\mathrm{measurement\_id}
    \longrightarrow
    \mathrm{observation\_id},
$$

$$
\mathrm{assessment\_id}
    \longrightarrow
    \mathrm{measurement\_id},
$$

$$
\mathrm{action\_id}
    \longrightarrow
    \mathrm{source\_record\_id}.
$$

The source record shall identify the retained assessment, verification, review, health, or other lifecycle record that triggered the action.

Derived artifacts shall also reference the processing execution that produced them.

#### Time Reference

The system shall distinguish:

- acquisition time;

- processing time;

- measurement-record creation time;

- assessment time;

- operator-review or action time.

These shall not be collapsed into a single generic timestamp.

#### Raw-I/Q Retention Classes

The monitoring profile may define:

- **`FULL_IQ`:** Complete retained acquisition.

- **`EVENT_IQ`:** I/Q retained for configured events.

- **`WINDOWED_IQ`:** Bounded interval surrounding an event.

- **`DERIVED_ONLY`:** Only approved derived evidence retained.

#### Evidence Integrity

For evidence object $E_i$,

$$
h_i
    =
    H(E_i),
$$

where $H(\cdot)$ is an approved cryptographic hash function.

The record shall identify the hash algorithm, value, object identifier, object version, and generation time.

A hash establishes content integrity but does not by itself establish authorship or legal chain of custody.

#### Immutability and Supersession

Retained evidence records shall not be silently overwritten.

A revised record shall preserve:

- the original;

- the replacement;

- the relationship between them;

- reason for supersession;

- responsible actor or subsystem;

- transition time.

#### Reprocessing and Reinterpretation

Reprocessing the same observation shall generate a new measurement:

$$
M_1\neq M_2.
$$

Reinterpreting an existing measurement under a revised rule shall generate a new assessment while retaining the same measurement reference:

$$
A_1\rightarrow M,
    \qquad
    A_2\rightarrow M.
$$

#### Evidence-Completeness States

- **`COMPLETE`:** All evidence required for the record by the active evidence-retention profile exists and applicable integrity checks succeed.

- **`PARTIAL`:** All mandatory evidence exists and applicable integrity checks succeed, but one or more non-mandatory evidence objects expected by the active profile are missing.

- **`INCOMPLETE`:** Mandatory evidence is unavailable.

- **`INTEGRITY_FAILURE`:** One or more mandatory integrity checks fail.

Measurement validity, evidence completeness, and regulatory assessment shall remain independent state domains.

