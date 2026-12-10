# Prototype-development Engine

> **Derived copy.** This Markdown file is a non-canonical copy of [`zz_Workflow.pdf`](zz_Workflow.pdf), the canonical source of `Workflow` (decision of 2026-12-09). If the two differ, the PDF governs. The LaTeX source of the PDF is not in the repository. Changes made here after the 2026-12-09 audit and still to be carried into the PDF are listed in [`Doc_Audits/zz_Workflow_pending_changes.md`](Doc_Audits/zz_Workflow_pending_changes.md). Short forms and acronyms are defined under *Terms used* at the end.

The prototype-development engine is an engineering lifecycle for developing, building, and verifying the SDR-based FM spectrum-monitoring sensor used for calibrated FM-channel occupancy and received-power screening and technical support to compliance assessment in Colombia. The lifecycle is assisted by an LLM where language-model support can assist in analysis, drafting, comparison, traceability, retrieval, or revision, but engineering decisions, requirements, architecture, implementation constraints, and acceptance remain controlled by the project artifacts, human review, and recorded evidence.

Development proceeds through four engineering stages, Ctx 00–Ctx 03. Ctx 00 establishes the Project Definition Baseline; Ctx 01 establishes the Requirements Baseline; Ctx 02 resolves the system architecture and design; and Ctx 03 produces the Build and Verification Specification used to build the prototype. The prototype is then built and verified against the declared requirements using recorded measurements and test evidence.

The LLM operates within these stages as an assisting mechanism. It may generate, analyze, compare, restructure, or review candidate content, but it does not establish project scope, approve requirements, select architecture by its own authority, certify implementation correctness, or determine prototype acceptance. Human engineering decisions and objective verification evidence remain authoritative.

## Engineering lifecycle backbone

The engine shall preserve the following development chain:

$$
\text{Project Definition}
\rightarrow
\text{Requirements}
\rightarrow
\text{Architecture and Design}
\rightarrow
\text{Build and Verification Specification}
\rightarrow
\text{Prototype}
\rightarrow
\text{Measured Verification}.
$$

The links name the artifacts of Table 1 in short form; the last two links (Prototype, Measured Verification) together form artifact 5, *Prototype and recorded verification evidence*. Each downstream artifact shall remain consistent with the approved upstream artifacts from which it derives. LLM-specific mechanisms such as prompting, retrieval, automated critique, or model-output evaluation are supporting mechanisms and shall not replace this engineering chain or introduce an independent approval path.

Each stage operates from a controlled engineering context (Ctx $N$) containing the approved upstream artifacts, applicable source material, unresolved items, and stage-specific constraints required to perform that stage. The context is defined by the engineering task; it is not a model-specific artifact. When an LLM is used, the relevant subset of this context may be supplied to the model through direct input, retrieval, or another suitable mechanism.

Two stage transitions (Ctx $01 \to 02$ and Ctx $02 \to 03$) are protected by an explicit readiness gate in Figure 2; the Ctx 00 output freezes the project scope; the Ctx 03 output is checked against the build-readiness conditions defined below before the prototype is built; and the prototype built from the Ctx 03 output is checked against acceptance criteria in the build and verification phase (Figure 3). At every transition, whether or not a gate diamond is drawn, the human reviewer decides whether to proceed.

Readiness gates evaluate the engineering artifact produced by a stage, not the quality or confidence of an LLM response. A gate may therefore be passed even when no LLM was used, provided that the engineering artifact satisfies its declared readiness conditions. Acceptance is decided by pre-declared criteria applied to recorded measurements and test evidence, never by model judgment.

## Ctx 01 execution-readiness interpretation

The Ctx $01 \to 02$ gate determines whether the Requirements Baseline is sufficiently complete, bounded, and verifiable to constrain architecture and design. The Requirements Baseline shall identify which requirements materially affect prototype acceptance. Every requirement on an admitted operational output (defined under Compliance-assessment basis) is a requirement that materially affects prototype acceptance, as is every requirement that determines whether an admitted operational output is valid (for example, calibration and acquisition integrity). The Requirements Baseline is complete for this gate only if each admitted operational output is covered by at least one requirement stating the output, its measurement or assignment rule, applicability boundary and validity/evidence conditions. For an admitted numerical compliance-relevant measurand, the requirement shall also state the limit or tolerance set by the cited regulatory instrument, where that instrument sets one; the rule by which a measured value is compared with that limit or tolerance, where one is set, with a distinct indeterminate outcome when the uncertainty interval of the value contains the limit or tolerance; the condition under which a measurement is valid for that comparison; and the measurement method, either stated or cited to the instrument or standard that specifies it. An unresolved item may be deferred only when:

1. the governing requirement remains unambiguous;

2. architecture alternatives can be evaluated without inventing the missing information; and

3. the responsible downstream stage and objective closure condition are recorded in the deferred-item register.

If a deferred item is later found to affect project scope, it shall return through R0 to Ctx 00. If it affects architecture selection, or a mandatory acceptance condition other than through its recorded closure condition, without changing project scope, a deferral condition above was not in fact satisfied; the item shall return through R1 to Ctx 01. In either case, every Ctx 02 or Ctx 03 artifact that depends on the item shall be marked invalid and shall satisfy its readiness conditions again after the item is resolved. Any built prototype or recorded verification evidence derived from such an artifact shall likewise be marked invalid and re-established. Both obligations are subject to the confirmation rule stated for connectors R0–R3 (an invalidated item may instead be confirmed unaffected by a human reviewer who is not the author of the correction). Passing this gate authorizes architecture development only; it does not imply prototype acceptance, compliance of the system with the regulatory instruments applicable to it, or closure of unresolved verification, calibration, metrological, security, or evidence obligations.

## Ctx 01 interface under R0-REG-01

Under the R0-REG-01 ACCEPT decision of 23 November 2026, Ctx 01 shall derive prototype acceptance requirements from the approved admitted-output set and from the calibration, acquisition-integrity and validity controls necessary to support it. The regulatory coverage inventory shall be complete before Ctx 00 freeze, independently of whether a listed measurand is implementable by this prototype. For an admitted compliance-relevant numerical measurand, the original limit/tolerance, valid-comparison and indeterminate-uncertainty requirements continue to apply. Screening-only outputs require an identified measurement or assignment rule, applicability boundary and validity/evidence treatment appropriate to the output type, including uncertainty for numerical measurements, without presenting screening thresholds as regulatory limits. The approved distinction governs the Ctx 01 completeness condition; it does not authorize progression before Ctx 00 freeze.

## Ctx 02 technical-feasibility basis

Before the Ctx 02 architecture and design are considered ready for Ctx 03, material technical decisions shall have an engineering basis appropriate to their consequence and uncertainty. That basis may include, as applicable, calculations, authoritative technical documentation, interface checks, resource or timing budgets, simulation, prototype evidence, measurement, or other engineering analysis sufficient to show that the proposed design is feasible within the declared requirements and constraints. Not every design detail requires separate formal evidence. The depth of the feasibility check shall be proportional to the risk, uncertainty, and downstream consequence of the decision. Where feasibility cannot yet be established without inventing missing information, the affected item shall be recorded in the deferred-item register and shall remain unresolved or be routed to the appropriate upstream stage rather than being promoted to the Build and Verification Specification.

## Deferred-item register

Every item deferred under the Ctx 01 rule, and every item left unresolved under the Ctx 02 rule, shall be recorded with an identifier, the governing requirement, the reason it is open, the responsible stage, the objective closure condition, and its status (open, closed, or rerouted). A table is sufficient. The register shall be reviewed at each later transition:

1. at the Ctx $02 \to 03$ gate, every item whose responsible stage is Ctx 02, and every unresolved item needed to establish the feasibility of a material architecture decision, shall be closed before the gate is passed. Only implementation or verification items whose deferral does not undermine the established feasibility basis may be rerouted to a later stage under the recorded closure conditions; an item returned upstream through R0 or R1 is not rerouted for this purpose, and the gate is not passed while it is open;

2. at Ctx 03 build readiness, every item whose responsible stage is Ctx 03 shall be closed; an item may remain open only if its responsible stage is the build-and-verification phase (Figure 3) and its closure condition is a verification activity defined in the Build and Verification Specification (for example, a calibration constant determined by measurement on the built prototype);

3. at acceptance, no item affecting a requirement that materially affects prototype acceptance shall remain open or rerouted; any other open or rerouted item shall be reported in the verification record.

## Ctx 03 build-readiness conditions

Before the prototype is built, the human reviewer shall confirm that the Build and Verification Specification is sufficient to build and verify the prototype without inventing missing information. As a minimum:

1. every requirement that materially affects prototype acceptance has a verification procedure with an objective pass/fail criterion and, where applicable, its acceptance calculation;

2. the configuration to be built and verified is identified, including hardware, software or firmware versions, and operating parameters;

3. where acceptance depends on measurement, the measurement setup and the required reference or calibration state are specified;

4. the traceability chain is complete from requirement to verification procedure, leaving only the recorded-evidence link to be completed during verification; and

5. the deferred-item register satisfies its Ctx 03 condition.

A failed condition returns through R3 to Ctx 03, or through the connector of the stage to which the cause is traced. These conditions are applied at the Ctx 03$\to$build transition without a separate gate diamond in Figure 2.

Figure 1 gives the overview, Figure 2 the definition phase (Ctx 00–03) with its readiness gates, and Figure 3 the build, verification, and failure-routing phase, closing with the Critical Reflection step (a formal post-verification review) on the verified prototype. Solid blue arrows show the nominal flow; dashed gray arrows show feedback after a failed gate or a classified defect; diamonds are gates; the red box marks the terminal output.

The figures label the stage outputs with working names; they are the artifacts of Table 1: in Figure 2, “Selected Architecture + Implementation Plan” is the Architecture and Design Baseline, and “Executable Prototype Build Package”, the output of Ctx 03 (labelled “Executable Implementation Contract”), is the Build and Verification Specification; “Build Package” in Figure 1 is the same artifact. Connector A carries the Ctx 03 Build and Verification Specification from Figure 2 to Figure 3. Connectors R0–R3 identify the engineering stage whose approved artifact must be reconsidered when a downstream defect is traced to that stage. They are change-control paths for engineering artifacts, not LLM error categories.

Once frozen, the project scope is reopened only through R0, as a controlled change. A defect routed through any of R0–R3 invalidates every downstream artifact, built prototype, and recorded verification evidence that depends on the defective content. Each remains invalid until it is re-established (re-approved, rebuilt, or re-measured, as applicable) or the human reviewer, who is not the author of the correction, confirms that it is unaffected by the correction and records the basis for that confirmation.

## Minimum traceability

For requirements that materially affect prototype acceptance, the workflow shall preserve sufficient traceability to reconstruct:

$$
\text{Requirement}
\rightarrow
\text{Design allocation}
\rightarrow
\text{Implementation element}
\rightarrow
\text{Verification procedure}
\rightarrow
\text{Recorded evidence}.
$$

For every other requirement, the links to the design and implementation elements that depend on it shall be preserved to the extent needed to apply the invalidation rule for R0–R3. The mechanism may be a table, identifier linkage, structured document reference, or another lightweight representation. A dedicated requirements management platform is not required unless project scale justifies it.

![Engine overview](Figures/engine-overview.png)

**Figure 1.** Overview of the LLM-assisted prototype-development engine: four context-bounded stages (Ctx 00–03) lead from the problem baseline to a verified prototype; defects are fed back to the stage responsible. Node names are abbreviated here for legibility; see Figures 2–3 for the full output names. Rendered from `zz_Workflow.pdf`, page 4.

## Project Definition Baseline

The Project Definition Baseline is the agreed and stable definition of the problem that the project is intended to solve before detailed requirements or architecture are developed. It corresponds mainly to the output of Ctx 00 and establishes the compliance-assessment basis defined below and, as applicable, the project purpose and monitoring objective, intended users and operational environment, system boundary, declared scope, authoritative technical sources, and the recorded Ctx 00 freeze/approval decision.

## Compliance-assessment basis

The project purpose is calibrated FM-channel occupancy and received-power screening and technical support to compliance assessment in Colombia. The competent authority may consider the resulting measurements and supporting evidence; the prototype does not make an autonomous legal determination of compliance or non-compliance. Its present admitted outputs are the calibrated receiver-plane channel power $P_c$ and the released three-valued occupancy state $s_c$, as defined in `00_sdr_sensor_design` and governed for validity by `zV`.

## Regulatory coverage versus admitted outputs (R0-REG-01)

Two distinct controlled objects are required: the regulatory coverage inventory $\mathcal{M}_{\mathrm{reg}}$, derived from all applicable source clauses, and the current operational output set $\mathcal{O}_{\mathrm{adm}}$. The former records compliance-relevant measurands and separately identifies other regulatory technical obligations (e.g., transmitter configuration and planning conditions); the latter contains only the prototype outputs explicitly admitted by the approved scope interpretation and controlled through the Project Definition and Requirements Baselines. The current set is $\mathcal{O}_{\mathrm{adm}}=\{P_c,s_c\}$. Identification in $\mathcal{M}_{\mathrm{reg}}$ does not automatically admit a new output, impose a new receiver capability, or confer compliance-grade status. An admitted screening output need not be a compliance-relevant measurand if no applicable limit, tolerance, or prescribed method governs that output.

For each admitted numerical output, the output package retains the value, calibration/uncertainty evidence, applicable limit where one exists, and a comparison only when justified by a governing source and a valid measurement. For categorical occupancy $s_c$, its three-valued state, assignment-consistency comparison, and validity/evidence metadata serve this purpose without inventing a numerical uncertainty interval. Missing limits remain expressly unconfigured; screening comparisons are never formal compliance findings. No additional output, AOVM-2 revision, formal compliance determination, or Compliance-Grade / MQR / MCC obligation is admitted. Existing lower-level readiness and measurement-verification obligations remain in force. This decision does not freeze Ctx 00.

> *Change note.* The paragraph above replaces the earlier all-measurands output obligation (its text is not retained in this document), under the designated project authority’s R0-REG-01 ACCEPT decision of 23 November 2026 (RGC-20261123).

Before Ctx 00 is frozen, the Project Definition Baseline shall contain:

1. a Regulatory Source List (RSL) naming every regulatory instrument, recommendation, or standard that sets a limit, tolerance, or measurement method for the assessed emissions, or that governs how a measured value is expressed or relied on as evidence (uncertainty, calibration, traceability), with, for each entry, the issuing body, the identifier, the edition or date applied, the clauses used, and the measurand or requirement it governs, each read from the published text of the instrument;

2. the compliance-relevant measurand set: the measurands whose measured values are compared with limits or tolerances in, or measured by a method specified in, the Regulatory Source List, each with the entry that governs it; and

3. a clause-to-requirement and measurand coverage/disposition matrix recording, for every potentially applicable obligation, its source, clause, version, applicability and evidence status, quantity or non-measurand technical obligation, and disposition as admitted, excluded, outside the current system boundary, or screening-only; an unresolved applicability judgment shall not be represented as an approved exclusion.

The measurand set shall be derived from the Regulatory Source List, not from what the sensor is able to measure. The following measurand classes shall be considered as a minimum: carrier frequency and frequency error; frequency deviation; occupied bandwidth; field strength at the measurement point; out-of-band and spurious emissions; and channel occupancy and emission presence. A class that is not adopted shall be recorded as excluded, with the reason and the Regulatory Source List entry, or the absence of one, on which the exclusion rests. A measurand governed by a Regulatory Source List entry that the system cannot measure shall be recorded as outside the system boundary, with the reason; it shall not be omitted without record. Completeness of the Regulatory Source List is part of the problem-definition and requirements validity check below, but the proportionality allowance of that check does not apply to it: stakeholder confirmation alone does not establish that the list is complete or that an entry was read from the published text. A change to an instrument in the list (new edition, amendment, or withdrawal) is a controlled change. It returns through R0 if it alters the project scope or the measurand set, and through R1 if it alters only a limit, tolerance, or method. The invalidation rule stated for connectors R0–R3 applies as if the change were a defect traced to that stage.

## Ctx 00 regulatory-evidence closure

Before freezing the regulatory basis, the reviewer shall check the controlled Regulatory Source List in `00_sdr_sensor_design` against the published instruments, effective dates, amendment history, relevant annexes, and clauses, including methods and evidence/uncertainty provisions when used. Each entry shall identify its publication locator, read/verification status, reviewer and date. The coverage matrix shall trace each source-based measurand and other technical obligation to its project disposition and justification. No missing clause, unverified version, or unresolved applicability that could alter project scope may be declared closed by inference from sensor capability, by a default threshold, or by stakeholder affirmation alone. The reviewer shall record a completeness assessment, outstanding evidence, change-control impact, and the Ctx 00 freeze decision. The R0-REG-01 ACCEPT decision approves the two-output interpretation only. The RSL’s completeness and regulatory evidence work E-01–E-05 remain OPEN until closed by recorded evidence. The provisional M-01–M-16 table is not a complete or approved regulatory measurand set. Ctx 00 freeze remains OPEN; this decision does not independently establish legal applicability, transmitter authorization, station parameters, laboratory competence, or prototype correctness.

## Problem-definition and requirements validity

Before Ctx 00 is frozen and before requirements are admitted to the Requirements Baseline, the project definition and resulting requirements shall be checked for sufficient justification against the intended users, operational context, applicable authoritative sources, stated assumptions, and known constraints. The purpose of this check is to establish that the project is addressing the intended problem and that the requirements are adequately grounded before they are propagated downstream. The check shall be proportional to project risk and scope; it may rely on stakeholder confirmation, authoritative source review, engineering rationale, prior evidence, or another suitable basis. Where the available basis is insufficient or conflicting, the affected item shall remain unresolved rather than being treated as validated by model output or document completeness alone. An item left unresolved at Ctx 00 shall be recorded: as a finding of this check where it can be stated as one (for example, that no governing instrument was found) and, where a requirement depends on it, as an item in the deferred-item register under the Ctx 01 rule. Ctx 00 shall not be frozen while an unresolved item affects project scope.

![Definition phase (Ctx 00–03)](Figures/engine-definition.png)

**Figure 2.** Definition phase of the engine (Ctx 00–03): context packages, stage outputs, and readiness gates. Connector A continues in Figure 3; R0–R3 receive classified defects from it. Rendered from `zz_Workflow.pdf`, page 6.

![Build, verification, and failure routing](Figures/engine-verification.png)

**Figure 3.** Build, verification, and failure-routing phase of the engine for the SDR-based FM spectrum-sensing sensor, closing with the Critical Reflection step on the verified prototype. Connectors R0–R3 re-enter Figure 2 at the stage responsible for the defect. Rendered from `zz_Workflow.pdf`, page 7.

## Engineering Artifacts and LLM Support

The engine is governed primarily by the engineering artifacts produced by the development lifecycle. Obligations attached to those artifacts apply whether or not an LLM is used. A small set of minimum controls applies whenever an LLM contributes to an engineering artifact. All other LLM-specific mechanisms are supporting facilities, introduced only when they materially affect development quality, traceability, or efficiency. The mandatory engineering artifact chain is:

1. Project Definition Baseline;

2. Requirements Baseline;

3. Architecture and Design Baseline;

4. Build and Verification Specification;

5. Prototype and recorded verification evidence.

Beyond the minimum LLM controls, additional mechanisms for prompting, retrieval, automated evaluation, telemetry, privacy, or model governance are conditional support mechanisms. They shall be introduced only when required by project scale, information volume, data sensitivity, model variability, or a demonstrated development risk.

**Table 1.** *Primary engineering artifacts of the prototype-development engine.*

| Artifact                             | Engineering role                                                                                                                                                                                                                                                                                                                    |
|:-------------------------------------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Project Definition Baseline          | Defines the problem, purpose, system boundary, intended use, authoritative sources, Regulatory Source List, regulatory coverage inventory (including the compliance-relevant measurand set), admitted operational output set, and recorded project scope freeze.                                                                    |
| Requirements Baseline                | Converts the approved project definition into bounded, traceable, and verifiable technical requirements and acceptance criteria, including requirements on each admitted operational output and the controls necessary for its validity, without imposing non-admitted regulatory quantities as prototype measurement requirements. |
| Architecture and Design Baseline     | Defines the selected system decomposition, interfaces, processing architecture, major design decisions, and allocation of requirements.                                                                                                                                                                                             |
| Build and Verification Specification | Defines the implementation contract, configuration, test procedures, required evidence, and acceptance calculations needed to build and verify the prototype.                                                                                                                                                                       |
| Prototype and recorded verification evidence | Records measurements, test results, configuration state, deviations, and requirement-level verification outcomes.                                                                                                                                                                                                                   |

### Lifecycle Obligations

The following obligations belong to the engineering lifecycle. They apply whether or not an LLM is used, and they remain in force if the LLM is removed.

**Stage context.** Each stage shall have access to the approved upstream artifacts and the authoritative technical sources needed for its engineering task.

**Prototype verification.** Prototype verification shall be derived from the Requirements Baseline, shall cover every admitted operational output and its applicable validity controls as specified in that baseline, and shall use objective test procedures and recorded engineering evidence. For the SDR sensor, it may also include, as applicable, measured acquisition integrity, calibrated power error, channel-frequency mapping, full-band scan period, and sustained-run availability; verification of admitted channel occupancy includes occupancy $P_d/P_{fa}$ and its categorical assignment-consistency and validity/evidence contract, as applicable under the Requirements Baseline.

**Engineering records.** The project shall retain the engineering records necessary to reconstruct important decisions, revisions, verification results, deferred-item status, and defect routing.

**Project data handling.** Project data shall be handled according to the technical, legal, contractual, and privacy constraints applicable to the SDR development activity.

### Minimum LLM Controls

The following controls apply whenever an LLM contributes content to an engineering artifact. They require review discipline, not additional infrastructure.

**Candidate status of model output.** Model-generated content shall be treated as candidate engineering content until reviewed against the applicable project artifacts and evidence. Unsupported technical claims, invented requirements, unverified source attributions, or model-generated acceptance decisions shall not enter an approved baseline.

**External model services.** When an external LLM service is used, information supplied to that service shall comply with the project data-handling constraints. Local processing shall be used when the data cannot appropriately leave the controlled project environment.

**Separation from prototype verification.** Evaluation of LLM output shall never substitute for verification of the physical or software prototype.

### Conditional LLM-Support Mechanisms

The following mechanisms support the engineering lifecycle when justified. They are not independent lifecycle stages and are not mandatory merely because an LLM is used.

**LLM task instructions.** Stage-specific instructions may define the task to be performed by the model, the authoritative inputs, required output structure, prohibited assumptions, and review expectations. A separate prompt architecture, agent-routing system, or fallback graph is required only when the complexity of the LLM interaction justifies it. Otherwise, concise stage-specific instructions are sufficient.

**Context-management infrastructure.** The mechanism that supplies stage context to the model shall be no more complex than required by the source volume and retrieval problem. Direct document inclusion, controlled source lists, structured references, or manual retrieval may be sufficient. RAG, embeddings, vector databases, chunking strategies, or automated retrieval may be introduced when the information volume or retrieval complexity presents a documented technical requirement for them.

**LLM-output evaluation.** LLM-output evaluation may be used when a change in model, prompt, retrieval method, or context construction could materially alter the quality of engineering artifacts. Such evaluation should be proportional to the consequence of the change and need not be executed after every textual edit.

**Additional output guardrails.** Automated guardrails or confidence mechanisms beyond the minimum LLM controls may be introduced when a demonstrated failure mode justifies them.

**LLM telemetry.** LLM-specific telemetry such as retry counts, rejected drafts, reviewer edit distance, or prompt-performance histories is optional. It should be collected only when it supports a defined improvement or diagnostic objective.

**AI-governance subsystem.** A separate AI-governance subsystem is not required unless project policy, deployment conditions, or applicable obligations explicitly require one.

### Proportionality Rule

Beyond the minimum LLM controls, no LLM-specific support mechanism shall be mandatory solely because a language model participates in the workflow. Prompt orchestration, multi-agent decomposition, retrieval infrastructure, automated evaluators, telemetry, governance controls, and similar mechanisms shall be introduced only when they address a demonstrated project need or material development risk. When a simpler mechanism provides equivalent engineering assurance, the simpler mechanism shall be preferred.

#### LLM-independence criterion

The engineering lifecycle shall remain conceptually executable without an LLM. Removing the LLM may reduce development speed, drafting assistance, or review capacity, but shall not remove the definitions of scope, requirements, architecture, verification criteria, engineering authority, or prototype acceptance.

## Terms used

The glossary of the document set is Table 1.1 of [`00_sdr_sensor_design.md`](00_sdr_sensor_design.md).

| Term | Meaning |
|---|---|
| `Workflow` | Short form of this lifecycle document: `zz_Workflow.pdf` (canonical) and this derived copy |
| `zV` | Short form of `Admitted-Output Validity.md`, owner of the validity framework of the admitted outputs |
| RSL | Regulatory Source List (defined above, Compliance-assessment basis, item 1), held in `00_sdr_sensor_design` |
| M-01–M-16 | Rows of the provisional regulatory coverage/disposition matrix of `00_sdr_sensor_design` (Table 1.5) |
| E-01–E-05 | Ctx 00 regulatory evidence-gap items, recorded in `00_sdr_sensor_design` and [`CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md`](CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md) |
| AOVM-2 | Identifier of the Admitted-Output Validity Matrix of `zV` |
| MQR, MCC | Measurand Qualification Register and Measurand Capability Certificate, parts of the optional future Compliance-Grade framework |
| $P_d$, $P_{fa}$ | Probability of detection and probability of false alarm of the occupancy detector |
