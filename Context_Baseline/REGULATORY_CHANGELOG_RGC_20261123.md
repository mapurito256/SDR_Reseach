# RGC-20261123 — Coordinated regulatory-evidence revision

**Status:** WORKING CANDIDATE — unapproved. **Ctx 00 regulatory completeness:** OPEN. **R0-REG-01:** proposed; no approval presumed.

> **Status note (2026-12-09).** This record describes the state before the R0-REG-01 decision. R0-REG-01 was accepted on 23 November 2026; see [`R0-REG-01_DECISION_ACCEPT_20261123.md`](R0-REG-01_DECISION_ACCEPT_20261123.md). The file names below are those of the working copies at that time. In this set, `Workflow.md` corresponds to `Prototype-development Engine.md` (canonical source: `zz_Workflow.pdf`), and `technical architecture and design.md` corresponds to `Technical architecture and design.md`. The LaTeX checks under "Preserved invariants and structural verification" applied to those working copies; they do not apply to the Markdown files of this set.

**Original files (unchanged):**

- `Workflow.md`
- `00_sdr_sensor_design.md`
- `Admitted-Output Validity.md`
- `technical architecture and design.md`

**Generated candidate revisions:**

- `Workflow.md`
- `00_sdr_sensor_design.md`
- `Admitted-Output Validity.md`
- `technical architecture and design.md`

## Revision order and results

1. **Workflow:** Reframed the compliance-assessment basis as an explicit, approval-pending distinction between source-derived regulatory coverage and admitted prototype outputs; added a Ctx 00 coverage/disposition inventory and closure checks; added the conditional Ctx 01 interface after R0 approval. The currently established Ctx 01 requirements remain unreplaced until that decision.
2. **Design:** Added version/source review status, verified source locators for ANE 675/2026 and CNABF 2026, proposed changes to RSL-1/RSL-2/RSL-8, a Ctx 00 evidence-gap ledger (E-01 to E-05), a candidate 16-row regulatory coverage/disposition matrix, and site-specific assignment provenance. Preserved the definitions and computations of $P_c$, $s_c$, their release procedure, and the AOVM-2 interface. **The matrix is explicitly a candidate coverage inventory, not 16 approved compliance measurands.**
3. **Validity:** Added a short regulatory-coverage interface clarifying ownership and non-automatic admission; did not change the existing AOVM-2 validity matrix, flags, precedences, gate logic or release rule.
4. **Future R&D/archive:** Added a short candidate-research interface, with no new active requirement or independent RSL.

## Verified source-identification evidence (23 Nov 2026)

- **ANE Resolution 675/2026:** Resolution of 30 Sep 2026, Diario Oficial 53.645 of 1 Oct 2026; modifies Appendix A of the FM Technical Plan. The source explicitly states that effectiveness begins with publication. Official MinTIC compilation: <https://normograma.mintic.gov.co/mintic/compilacion/docs/resolucion_ane_0675_2026.htm>
- **ANE CNABF:** Official publication states **VERSIÓN 2026**. Official source: <https://www.ane.gov.co/Sliders/archivos/GestionTecnica/cnabf/CNABF2026.pdf>

Source location/partial reading by an assistant is *not* an independent human clause review, legal consolidation, or formal Ctx 00 approval.

## Remaining regulatory obligations

- **E-01:** Reconstruct the complete, applicable amendment chain and consolidated Appendix A as of the selected Ctx 00 effective/freeze date.
- **E-02:** Independently verify all relevant source clauses, units, limits/methods and distinctions between measurands and other technical obligations.
- **E-03:** Verify current site-specific station records, authorization states, projected/assigned channels and reference dates.
- **E-04:** Decide applicability of EMF exposure, measurement methods and monitoring-threshold guidance to the current screening prototype.
- **E-05:** Obtain independent evidence review and explicit project-authority decisions, including R0-REG-01 and the Ctx 00 freeze decision.

## Preserved invariants and structural verification

- No new admitted output: $\mathcal O_{\mathrm{adm}} = \{P_c,s_c\}$.
- No automated legal compliance determination.
- No introduction of Compliance-Grade / MQR / MCC machinery.
- No substantive change to the existing zV AOVM-2 validity section or the zX candidate technical body, as checked by exact text comparison.
- All four revised files have balanced braces, environment openings/closings, and exactly one LaTeX document environment.
- The design introduces a `longtable` and explicit package declaration for the coverage matrix, plus `url` for evidence locators.
- A complete LaTeX compile and external figure verification could not be performed because the source inputs under `Figures/` were not among the uploaded files and were excluded from this audit. `chktex` encountered those unresolved includes and existing warnings; this is **not** represented as a successful build.
- A separate, previously identified DI-05 lifecycle dependency issue remains outside this targeted regulatory edit; no unrelated detector parameters were changed.

## Governance recommendation

Treat the four files as **candidate revisions for approval**, not replacements of the controlled project baseline. Review the Ctx 00 regulatory evidence against the official published texts, approve or reject R0-REG-01, reconcile any affected Ctx 01 requirements, and only then assign authoritative revision IDs and approve the freeze. Existing source revisions remain unchanged in the uploaded originals.
