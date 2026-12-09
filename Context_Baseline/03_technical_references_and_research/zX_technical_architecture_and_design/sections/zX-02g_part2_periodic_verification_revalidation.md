<!-- CONTEXT-SECTION (cabecera de navegación añadida en la reorganización; no es contenido del documento)
documento: zX — Technical architecture and design
documento_madre: ../zX_technical_architecture_and_design.md
seccion: 9 de 19  |  anterior: zX-02f_part2_regulatory_assessment_decision_logic.md  |  siguiente: zX-02h_part2_carrier_frequency_and_obw_procedures.md
origen: "Technical architecture and design.md", líneas 1731-1993 (corte literal, sin cambios)
autoridad: NO VINCULANTE: guía de apoyo, procedimientos candidatos, propuestas de aseguramiento futuro y reformulaciones de 00 ("binds nothing").
reglas: ver Context_Baseline/CONTEXT_INDEX.md (precedencia §6, modificación §7)
-->

## Periodic Verification, Surveillance, and Revalidation

Validation and commissioning do not establish indefinitely that field performance remains unchanged.

The monitoring lifecycle therefore includes:

$$
\boxed{
        \text{Validation}
        \rightarrow
        \text{Commissioning}
        \rightarrow
        \text{Operation}
        \rightarrow
        \text{Verification}
        \rightarrow
        \begin{cases}
            \text{Continue Operation},\\
            \text{Corrective Action},\\
            \text{Revalidation}.
        \end{cases}
    }
$$

#### Verification Classes

- **Routine Operational Check:** Frequent automated or operator-assisted health verification.

- **Intermediate Performance Verification:** Controlled measurement against a known reference.

- **Formal Revalidation:** Structured repetition of relevant validation activities following a material change or performance failure.

#### Intermediate Verification

For known reference frequency $f_{\mathrm{ver}}$,

$$
e_{\mathrm{ver}}
    =
    \hat{f}_{c}
    -
    f_{\mathrm{ver}}.
$$

Where frequency-error verification is required by the active Verification Profile, the criterion shall be expressed as

$$
|e_{\mathrm{ver}}|
    \leq
    L_{\mathrm{ver}},
$$

where $L_{\mathrm{ver}}$ shall be taken from the active Verification Profile and shall be traceable to validated performance and the measurement objective.

For repeated verification observations,

$$
\overline{e}_{\mathrm{ver}}
    =
    \frac{1}{R}
    \sum_{r=1}^{R}
    e_{\mathrm{ver},r},
$$

$$
s_{\mathrm{ver}}
    =
    \operatorname{std}
    \{
    e_{\mathrm{ver},1},
    \ldots,
    e_{\mathrm{ver},R}
    \}.
$$

#### Verification States

- **`VERIFIED`:** All mandatory criteria are satisfied.

- **`VERIFIED_WITH_WARNING`:** Mandatory criteria remain satisfied but one or more warning conditions are active.

- **`VERIFICATION_FAILED`:** At least one mandatory criterion is not satisfied.

- **`VERIFICATION_INCONCLUSIVE`:** Available evidence is insufficient to evaluate the criteria.

- **`VERIFICATION_OVERDUE`:** The required verification interval has expired.

#### Determination of the Verification State

The verification state is the first of the following that holds, in this order: `VERIFICATION_FAILED` (the latest completed verification left a mandatory criterion unsatisfied, until a later verification satisfies it), `VERIFICATION_INCONCLUSIVE` (the latest completed verification had insufficient evidence), `VERIFICATION_OVERDUE` (the interval has expired without a completed verification), `VERIFIED_WITH_WARNING` (the criteria are satisfied and a warning condition is active), and `VERIFIED`. Expiry of the interval is retained as a separate indicator, so that when the state is `VERIFICATION_FAILED` or `VERIFICATION_INCONCLUSIVE` an expired interval remains visible and its obligation is not lost behind the state. All states other than the two `VERIFIED` states make $E_{\mathrm{verify}}$ false.

#### Failed-Verification Response

$$
\boxed{
        \text{Failure Detection}
        \rightarrow
        \text{Capability Restriction}
        \rightarrow
        \text{Cause Investigation}
        \rightarrow
        \text{Corrective Action}
        \rightarrow
        \text{Verification}
        \rightarrow
        \text{Return-to-Service Decision}
    }
$$

#### Retrospective Impact Assessment

Let

$$
t_{\mathrm{last\_valid}}
$$

denote the most recent acceptable verification and

$$
t_{\mathrm{fail}}
$$

the failure-detection time.

The initial review interval is

$$
\mathcal{T}_{\mathrm{review}}
    =
    [
    t_{\mathrm{last\_valid}},
    t_{\mathrm{fail}}
    ].
$$

Potentially affected measurements shall not be silently deleted or rewritten.

Retrospective states may include:

- `UNAFFECTED`;

- `POTENTIALLY_AFFECTED`;

- `AFFECTED`;

- `REPROCESSED`.

#### Return-to-Service Gate

Return to service requires

$$
E_{\mathrm{return}}
    =
    E_{\mathrm{corrective}}
    \land
    E_{\mathrm{baseline}}
    \land
    E_{\mathrm{validation}}
    \land
    E_{\mathrm{cal}}
    \land
    E_{\mathrm{verify}}
    \land
    E_{\mathrm{evidence}}.
$$

For this gate, $E_{\mathrm{corrective}}$ is True only when the required corrective-action record is complete and its closure is authorized; $E_{\mathrm{baseline}}$, $E_{\mathrm{validation}}$, $E_{\mathrm{cal}}$, and $E_{\mathrm{verify}}$ shall use the explicit state mappings defined for operational eligibility; and $E_{\mathrm{evidence}}$ is True only when the required return-to-service evidence state is `COMPLETE`. Successful corrective action alone shall not restore an affected capability.

Only when

$$
E_{\mathrm{return}}=\mathrm{True}
$$

may the affected capability return to its approved operational state. A successful return-to-service decision does not by itself make a later observation eligible; each observation shall still satisfy $E_{\mathrm{op}}$.

#### Revalidation Scope

Revalidation shall be classified as:

- **No Revalidation Required:** The validated chain is unchanged and post-correction verification confirms restoration.

- **Targeted Revalidation:** An identifiable subset of measurement functions or operating conditions is affected.

- **Full Revalidation:** The fundamental measurement model, hardware path, calibration method, estimator architecture, validity logic, or claimed operating domain has changed materially.

#### Lifecycle-State Separation

The framework shall maintain independently:

$$
\boxed{
        \begin{array}{ll}
            \text{Procedure validation}
            &
            \{
            \texttt{VALIDATED},
            \texttt{CONDITIONALLY\_VALIDATED},
            \texttt{NOT\_VALIDATED},
            \texttt{VALIDATION\_INCOMPLETE}
            \}
            \\[2ex]

            \text{Node operation}
            &
            \{
            \texttt{OPERATIONAL},
            \texttt{DEGRADED},
            \texttt{MAINTENANCE},
            \texttt{OUT\_OF\_SERVICE},
            \texttt{CONFIGURATION\_MISMATCH}
            \}
            \\[2ex]

            \text{Verification}
            &
            \{
            \texttt{VERIFIED},
            \texttt{VERIFIED\_WITH\_WARNING},
            \texttt{VERIFICATION\_FAILED},
            \texttt{VERIFICATION\_INCONCLUSIVE},
            \texttt{VERIFICATION\_OVERDUE}
            \}
            \\[2ex]

            \text{Measurement validity}
            &
            \{
            \texttt{VALID},
            \texttt{QUALIFIED},
            \texttt{INVALID},
            \texttt{NOT\_EVALUABLE}
            \}
            \\[2ex]

            \text{Evidence}
            &
            \{
            \texttt{COMPLETE},
            \texttt{PARTIAL},
            \texttt{INCOMPLETE},
            \texttt{INTEGRITY\_FAILURE}
            \}
            \\[2ex]

            \text{Regulatory assessment}
            &
            \{
            \texttt{WITHIN\_LIMIT},
            \texttt{OUTSIDE\_LIMIT},
            \texttt{INDETERMINATE},
            \texttt{ASSESSMENT\_UNAVAILABLE},
            \texttt{ASSESSMENT\_NOT\_APPLICABLE},
            \texttt{ASSESSMENT\_UNRESOLVED}
            \}
        \end{array}
    }
$$

No state shall be inferred automatically from another unless an explicit transition rule has been defined. The rules for the node and verification states are those stated with their definitions; the measurement-validity state of the admitted outputs follows the matrix of `zV`.

