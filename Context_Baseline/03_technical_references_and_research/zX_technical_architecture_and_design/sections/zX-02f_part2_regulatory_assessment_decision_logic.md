<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 8 de 19  |  anterior: zX-02e_part2_evidence_management.md  |  siguiente: zX-02g_part2_periodic_verification_revalidation.md
origen: "Technical architecture and design.md", líneas 1553-1730 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Regulatory Assessment and Decision Logic

This is a screening/support comparison workflow. For the two admitted outputs the limit, the decision rule, the assessment states, and the record fields are those of the Output Package of `00_sdr_sensor_design`, whose rule for an upper limit is the rule of this subsection; this subsection is guidance for other comparisons. Its states describe technical comparisons for responsible personnel; none is a formal regulatory compliance or non-compliance determination. Measurement validation and lifecycle qualification do not create Compliance-Grade status or require an MQR/MCC framework.

Regulatory assessment begins only after a traceable measurement record has been produced.

The assessment sequence is

$$
\boxed{
        \text{Measurement Record}
        \rightarrow
        \text{Applicability Check}
        \rightarrow
        \text{Regulatory Limit}
        \rightarrow
        \text{Uncertainty Treatment}
        \rightarrow
        \text{Assessment State}
    }
$$

#### Assessment Inputs

The assessment input record shall identify the following when available. Any required item that cannot be resolved shall be explicitly marked unresolved so that the applicable unresolved or unavailable assessment state can be produced:

- measurement identifier;

- measurement-validity state;

- evidence-completeness state;

- measured value;

- measurement uncertainty where required;

- measurand definition;

- assigned or authorized channel information where applicable;

- jurisdiction;

- regulatory source;

- regulatory limit;

- decision rule;

- assessment-procedure version.

#### Applicability Gate

The assessment layer shall confirm:

1.  jurisdiction;

2.  radio service;

3.  frequency band or channel;

4.  measurand;

5.  transmitter or station class where relevant;

6.  applicable operating conditions;

7.  effective regulatory version.

The applicability gate shall distinguish confirmed non-applicability from unresolved applicability.

If the authoritative applicability conditions have been identified and evaluated, and they demonstrate that the selected regulatory requirement does not apply to the observation, the result shall be

$$
\boxed{\texttt{ASSESSMENT\_NOT\_APPLICABLE}}.
$$

If applicability cannot be established because one or more required authoritative inputs are absent, ambiguous, conflicting, or otherwise unresolved, the result shall be

$$
\boxed{\texttt{ASSESSMENT\_UNRESOLVED}}.
$$

`ASSESSMENT_NOT_APPLICABLE` shall not be used as a substitute for missing applicability evidence. `ASSESSMENT_NOT_APPLICABLE` and `ASSESSMENT_UNRESOLVED` are terminal applicability outcomes for the current assessment evaluation; measurement-validity and evidence-completeness states remain recorded independently and shall not replace either outcome.

#### Evidence-Completeness Gate

`COMPLETE` and `PARTIAL` evidence states may proceed to technical comparison because `PARTIAL` denotes only missing non-mandatory evidence. `INCOMPLETE` or `INTEGRITY_FAILURE` evidence shall produce

$$
\boxed{\texttt{ASSESSMENT\_UNAVAILABLE}}.
$$

The evidence-completeness state shall remain recorded independently from the measurement-validity and assessment states.

#### Measurement-Validity Gate

`VALID` measurements may proceed to regulatory comparison.

`QUALIFIED` measurements may proceed only when the qualification does not conflict with the applicable decision rule.

`INVALID` or `NOT_EVALUABLE` measurements shall produce

$$
\boxed{\texttt{ASSESSMENT\_UNAVAILABLE}}.
$$

#### Decision Rule

For an upper limit $L$, an example conservative rule is

$$
y+U\leq L.
$$

A result may be clearly outside the limit when

$$
y-U>L.
$$

When

$$
y-U
    \leq
    L
    <
    y+U,
$$

the outcome shall be treated as indeterminate unless the applicable authority defines another decision rule.

#### Assessment States

The minimum assessment-state model is:

- **`WITHIN_LIMIT`:** The measurement satisfies the applicable limit under the declared decision rule.

- **`OUTSIDE_LIMIT`:** The measurement fails the applicable limit under the declared decision rule.

- **`INDETERMINATE`:** The measurement and uncertainty do not support an unambiguous classification.

- **`ASSESSMENT_UNAVAILABLE`:** The underlying measurement is unsuitable for comparison.

- **`ASSESSMENT_NOT_APPLICABLE`:** The selected regulatory requirement does not apply.

- **`ASSESSMENT_UNRESOLVED`:** Insufficient authoritative information exists to determine the applicable requirement or decision rule.

  For the admitted outputs the states produced are `WITHIN_LIMIT`, `OUTSIDE_LIMIT`, `INDETERMINATE`, `ASSESSMENT_UNAVAILABLE`, and, while no limit is configured, `NOT_CONFIGURED`; `ASSESSMENT_NOT_APPLICABLE` and `ASSESSMENT_UNRESOLVED` are not produced for them.

These states shall not be represented as formal regulatory compliance or non-compliance determinations, legal findings, or enforcement decisions by the system.

#### Authorization Boundary

Detection of an RF emission and measurement of its technical characteristics shall remain separate from determination of transmitter authorization.

Absence of a station from a local database shall not independently establish unauthorized operation.

Where authoritative licensing information is unavailable, the system may record

$$
\boxed{\texttt{AUTHORIZATION\_UNRESOLVED}}.
$$

#### Alert Generation

Alerts may be generated from assessment or operational states, including:

- repeated `OUTSIDE_LIMIT` assessments;

- persistent `INDETERMINATE` results;

- recurring calibration failures;

- unresolved authorization state.

An alert is an operational notification and shall not constitute automatic regulatory enforcement.

