# Audit report — SDR FM-screening engineering corpus (`auditing-sdr-measurands`, D2b_SKILL)

Date: 2026-12-10. Corpus: `EngineeringCorpus.rar` (8 files). Tools: `ScrewdriverCase.rar` (Navaja_, gDissect_, technical-concept-extractor v1.3-CEBRI), applied as supplied text and scripts. The audit never edits the corpus. Anchors are `file:line` into the files listed in the Phase 0 manifest, using the aliases `Workflow`, `00`, `zV`, `zX`, `R0`, `RGC`, `CTX00`, `E01`.

**Audit status: `complete-degraded`.**

| Phase | Gate outcome | Reason |
|---|---|---|
| 0 Document corpus | `degraded` | NA-1 to NA-3 (input the corpus points to was not supplied) |
| A Per-document diagnosis | `degraded` | E01 coverage limited by NA-3 |
| B Corpus-wide consistency | `degraded` | B.1 and B.3 inherit NA-1 and NA-2 |
| C Epistemic state and traceability | `passed` | — |
| D Assessment | `passed` | — |

The not-assessable register is in §1.4 and the Phase 0 manifest in §1.2.



## 1. Phase 0 — Document corpus

**Gate outcome: `degraded`.** All output criteria are met. Three coverage criteria are met only through `not_assessable` records (NA-1 to NA-3 below), because input the corpus points to was not supplied.

### 1.1 Role check

| Role | State | File | Mapping evidence |
|---|---|---|---|
| [Workflow] | `filled` | `Prototype-development Engine.md` | Workflow:7 (four engineering stages, Ctx 00–Ctx 03); Workflow:59 (deferred-item register rules) |
| [design document] | `filled` | `00_sdr_sensor_design.md` | 00:16 (definition ownership of the two admitted outputs); 00:251–261 (Table 1.3, $P_c$ and $s_c$) |
| [technical architecture and design] | `filled` | `Technical architecture and design.md` | zX:5 (scope fence: "binds nothing") |
| [validity framework] | `filled` | `Admitted-Output Validity.md` | zV:27 (owns gates, states and the Admitted-Output Validity Matrix); zV:170 (revision AOVM-2) |
| [evidence and audit layer] | `filled` (the four expected records) | `R0-REG-01_DECISION_ACCEPT_20261123.md`, `REGULATORY_CHANGELOG_RGC_20261123.md`, `E01_20261123_reconstruction_review.md`, `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` | R0:1–9; RGC:1–3; E01:1–7; CTX00:1–6 |

No role is `missing` or `ambiguous`. Each role was mapped from the file's contents. The archive file names agree with the contents.

### 1.2 Manifest and aliases

Aliases resolved: `00` → `00_sdr_sensor_design.md`; `zV` → `Admitted-Output Validity.md`; `zX` → `Technical architecture and design.md`; `Workflow` → `Prototype-development Engine.md`. The last is the derived Markdown copy; the canonical `zz_Workflow.pdf` was not supplied (NA-1).

| File (SHA-256, first 16 hex) | Role | Mapping evidence | Description (≤ 6 words) | Relationship to [Workflow] |
|---|---|---|---|---|
| `Prototype-development Engine.md` (06963acf1763fe18) | [Workflow] | Workflow:7 | Lifecycle, gates, change-control rules | Is [Workflow] (derived copy; Workflow:3) |
| `00_sdr_sensor_design.md` (5f86b002c3a05bd6) | [design document] | 00:16 | Design owner of $P_c$, $s_c$ | Named by Workflow:117 as defining the admitted outputs; holds the RSL required by Workflow:139 |
| `Admitted-Output Validity.md` (a7b0e5b97406f1ec) | [validity framework] | zV:27 | Validity matrix for admitted outputs | Named by Workflow:117 as governing their validity |
| `Technical architecture and design.md` (29ec57b0f45f7d88) | [technical architecture and design] | zX:5 | Non-binding architecture, future framework | Not named by [Workflow]; its non-binding status is stated in 00:42 and zX:5 |
| `R0-REG-01_DECISION_ACCEPT_20261123.md` (77c7139e9d47038b) | [evidence and audit layer] | R0:1–9 | Scope-interpretation decision record | Decision implemented in Workflow:119–125 |
| `REGULATORY_CHANGELOG_RGC_20261123.md` (69dcd31bd8fb9727) | [evidence and audit layer] | RGC:1–3 | Coordinated revision change log | Records the revision of the [Workflow] working copy (RGC:18) |
| `CTX00_E01-E05_EVIDENCE_ASSESSMENT_20261123.md` (708df8c02506a4ac) | [evidence and audit layer] | CTX00:1–6 | Ctx 00 evidence status assessment | Ctx 00 closure evidence (Workflow:139, Workflow:235) |
| `E01_20261123_reconstruction_review.md` (8e662e784069bfa2) | [evidence and audit layer] | E01:1–7 | Appendix A amendment reconstruction | E-01 evidence for the Ctx 00 freeze (Workflow:235) |
| `Navaja_.md` (1d06d3e0c4caca94) | supplied skill definition (no role) | — | Single-skill purpose audit | Audit tool; outside the corpus |
| `gDissect_.md` (622e899ca0606e7f) | supplied skill definition (no role) | — | Skill-group audit with verdict | Audit tool; outside the corpus |
| `technical-concept-extractor.md` (9d8803f5e43ed438) | supplied skill definition (no role) | — | Evidence-bound concept-graph extractor (v1.3-CEBRI) | Audit tool; outside the corpus |
| `D2b_SKILL.md` (26dcc033a848ec65) | supplied skill definition (no role) | — | SDR corpus audit procedure | This audit's procedure (`auditing-sdr-measurands`) |

**Filename reconciliation notes.**
- RGC:11–14 name `Workflow.md` and `technical architecture and design.md`. RGC:5 maps them to the current files, and the contents confirm the mapping. No role is substituted.
- 00:43 and Workflow:3 name `zz_Workflow.pdf` as canonical. Workflow:3 names `Doc_Audits/zz_Workflow_pending_changes.md`. E01:11–13 names `E01_20261123_amendment_evidence_register.xlsx`. None was supplied. Because the corpus itself points to these files, each is also a Phase 0 finding (rows `0-Workflow-1`, `0-Workflow-2`, `0-X-1`).

### 1.3 Authority check (the skill's authority map is a hypothesis)

| Claim in the presumed map | Anchor | Result |
|---|---|---|
| [Workflow] owns the lifecycle and gates | Workflow:7, Workflow:33, Workflow:59–65 | `confirmed`, subject to NA-1: the anchors are in the derived copy, and Workflow:3 says the PDF governs |
| [design document] owns $P_c$ and $s_c$ | Workflow:117 delegates to 00; 00:16 | `confirmed` |
| [design document] owns their estimators | 00:16 (estimators, detector, calibration model, release rule); delegated by Workflow:117 | `confirmed` |
| [design document] owns the RSL | Workflow:139 ("the controlled Regulatory Source List in `00_sdr_sensor_design`"); 00:84 | `confirmed` |
| [validity framework] owns AOVM-2 | Workflow:117 ("governed for validity by `zV`"); zV:27; 00:16 | `confirmed` |
| [technical architecture and design] is non-binding | 00:42 ("binds nothing"), zX:5; [Workflow] never names zX (searched Workflow for "zX", "Technical architecture", "binds nothing", "non-binding": 0 hits) | `confirmed` by delegation (Workflow:117 → 00:16 → 00:42) |

No claim is `divergent` or `unanchored`. One related point is carried to Phase B: the E-01 to E-05 items are defined at two sites (Workflow:235 names both 00 and CTX00).

### 1.4 Not-assessable register (describes the audit's input, not the corpus)

| ID | Missing input (anchor of the pointer) | Checks or tasks it removes | Inherited by |
|---|---|---|---|
| NA-1 | `zz_Workflow.pdf`, the canonical [Workflow] (Workflow:3, 00:43) | Whether any [Workflow] anchor matches the governing text. Every Workflow anchor in this audit is an anchor into the derived copy. | B.1, B.3, D (Executable level) |
| NA-2 | `Doc_Audits/zz_Workflow_pending_changes.md` (Workflow:3) | Which [Workflow] paragraphs are edits not yet carried into the PDF, and so not in force | B.1, D |
| NA-3 | `E01_20261123_amendment_evidence_register.xlsx` (E01:11–13) | E01 check 5 and findings E01-F01 to F06 (E01:13 declares them unreproduced) | A (E01), D2 |

Figures (`Figures/*`) and external test signals are excluded by the audit scope, not lost. The six figure lines and four caption lines are listed in Phase C (`EXC`).

### 1.5 Exclusion log (notebook rule)

The rule: a sentence containing "the notebook" (basis a), or a pointer the corpus itself equates with the notebook (basis b), is a notebook passage. Its owner-symbol fields are still assessed; everything else is excluded. The equating statement is zX:7: "The notebook" denotes "the candidate reference implementation of the procedures of Part II". So "the reference implementation" of a Part II procedure has basis b. "Reference implementation" used in a generic sense (00:401, 00:433) is not a pointer and is not logged.

Lines per document: **zX 31, 00 1, others 0** (32 lines).

| # | Anchor | Basis | Owner symbols assessed | Excluded |
|---|---|---|---|---|
| EL-01 | zX:7 | a | none | Identity of the notebook and its listed behaviours |
| EL-02 | zX:53 | b | none | Pipeline-figure caption (also figure-excluded) |
| EL-03 | zX:182 | b | none | Statement that the HackRF settings describe only the reference implementation |
| EL-04 | zX:254–262 | b | none | Offset-tuning rule of the reference implementation |
| EL-05 | zX:314–372 | b | none (zX:356, "a notebook helper", is inside this passage) | The three preprocessing operations |
| EL-06 | zX:576–586 | b | none | Estimator set of the reference implementation |
| EL-07 | zX:764–774 | b | none | The five parameter-authority classes |
| EL-08 | zX:784 | b | none | `REFERENCE_DEFAULT` definition |
| EL-09 | zX:1993–1999 | a | none | Notebook LO configuration |
| EL-10 | zX:2035 | a | 00 starting gains (00:384): the stated total of 36 dB matches | Notebook $G_{\mathrm{warn}}$ default |
| EL-11 | zX:2083–2090 | a | $W_{\mathrm{DC}}$ (00:437): the owner gives only a declared positive width, and zX's formula is a separate quantity under the fence (zX:5); nothing conflicts | Notebook DC-spike procedure |
| EL-12 | zX:2107 | a | none | `estimate_iq_calibration()` helper |
| EL-13 | zX:2117–2123 | a | none | Notebook mirror-rejection measurement |
| EL-14 | zX:2154 | a | none | Notebook occupancy protection |
| EL-15 | zX:2162 | a | admitted occupancy floor (00:506–540): matches | Notebook percentile rule |
| EL-16 | zX:2186 | a | analysis window (00:491, Blackman–Harris default): matches | Notebook rejection of the boxcar window |
| EL-17 | zX:2242 | a | none | Notebook retained relative baseline |
| EL-18 | zX:2250–2256 | a | $\Delta_{\mathrm{det}}$ (00:524): zX declares a distinct parameter and does not restate the owner's role | Notebook value and bounds |
| EL-19 | zX:2266–2294 | a | none | Notebook region features |
| EL-20 | zX:2369–2383 | a | image map $2f_{\mathrm{LO}}-f$ (00:437): matches; `HARMONIC_UNVERIFIED` class (zV:168): matches | Notebook artifact checks |
| EL-21 | zX:2385–2423 | a | none | Notebook candidate score |
| EL-22 | zX:2429 | a | none | Notebook use of the threshold array |
| EL-23 | zX:2487 | a | none | MUSIC/Pisarenko switches |
| EL-24 | zX:2489–2495 | a | none | Disabled per-frame statistics |
| EL-25 | zX:2513–2521 | a | none | Notebook estimator order |
| EL-26 | zX:2551–2566 | a | none | Notebook $u_f$ |
| EL-27 | zX:2572–2594 | a | none | Notebook confidence $C$ |
| EL-28 | zX:2598–2616 | a | none | Agreement score |
| EL-29 | zX:2646–2661 | a | none | Region-definition score |
| EL-30 | zX:2686–2710 | a | `ADC_CLIP` (as alias `GAIN_SATURATION`) and `HEADROOM_LOW` triggers (zV:160–161): match | Notebook flag word |
| EL-31 | zX:2714 (the sentence "In particular, the notebook 6 dB headroom diagnostic…" only) | a | `HEADROOM_LOW` class and the primary-reason rule (zV:161, zV:194): match | Notebook diagnostic status |
| EL-32 | 00:491 (the clause "matching the reference implementation in `zX`") | b | analysis window: 00:491 is the owner site itself | Claim about which window zX's reference implementation uses |

(EL-05 contains zX:356, which is therefore not logged as a separate passage.)

### 1.6 Phase 0 findings (register rows)

| Row | Claim | Anchor | Class (native label) | Status |
|---|---|---|---|---|
| 0-Workflow-1 | The corpus names its canonical [Workflow], `zz_Workflow.pdf`, but does not contain it. Its own precedence rule makes that absent file govern whenever it differs from the supplied copy. | Workflow:3; 00:43 | `omission` (missing pointed-to document) | open |
| 0-Workflow-2 | The pending-changes list that says which derived-copy edits are not yet in force is named but absent | Workflow:3 | `omission` (missing pointed-to document) | open |
| 0-X-1 | The E-01 workbook named as the deliverable is absent; the record declares this itself | E01:11–13 | `omission` (missing pointed-to document) | open |

## 2. Phase A — Per-document diagnosis

**Gate outcome: `degraded`.** All output criteria are met: every issue is a row with an ID, an anchor or status `unresolved`, a primary class and a native label, and no fix was written. Coverage of E01 is limited by NA-3; the rows that depend on it are `unresolved`.

**Tool.** Navaja_ (`skill-dissect`) was applied as supplied text, in *document mode*. Disclosure: "Adapted to normative documents". Concept = conceptual characterization; Trip = traceability map (purpose → obligations → evidence); Issues = departures from the document's stated purpose, with Navaja_'s concept / execution / unverifiable label kept as the native label. These rows re-anchor and classify the issues found by the two earlier Navaja_ passes on the same, byte-identical files (see the Summary of the Evolution), and were checked line by line again in this run.

**Reading coverage.** Full line-by-line reading of all eight files: Workflow 238 lines, 00 866, zV 226, zX 3,867, R0 42, RGC 64, CTX00 83, E01 103. Excluded content is listed in the exclusion log (Phase 0) and in the figure scope. **Row-scope convention:** the evidence-layer files have no alias, so their Phase A rows use the short names that the corpus uses for them (`R0`, `RGC`, `CTX00`, `E01`).

### 2.1 Characterizations and traceability maps

| Doc | Conceptual characterization | Traceability map (purpose → obligations → evidence) |
|---|---|---|
| Workflow | An LLM-assisted engineering lifecycle: Ctx 00–03, gates, a deferred-item register, R0–R3 connectors, and a two-object split between regulatory coverage and admitted outputs (Workflow:5–9, 119–123) | Purpose: build and verify the sensor under human authority (Workflow:5). → Obligations: the PDB contents (Workflow:127–135), Ctx 00 closure (139), Ctx 01 completeness (39), register rules (59–65), build readiness (69–79), traceability (91–105). → Evidence: delegated to 00 (RSL, outputs), zV (validity) and the evidence layer (R0-REG-01, E items) |
| 00 | The owner specification of $P_c$ and $s_c$: capture plan, estimators, detector, release rule, output package, RSL, requirements, verification, register (00:6, 00:16) | Purpose: calibrated screening only (00:231). → Obligations: Table 1.7 requirements (00:368–377); procedures (00:726–744); register (00:765–782). → Evidence: RSL entries with read status (00:86–183); E-01 to E-05 ledger (00:185–200); records (00:51–56) |
| zV | The validity framework: gates A1–A7, four states, precedence, the AOVM-2 matrix, release and retention (zV:27, zV:148–216) | Purpose: decide the validity state on which release depends (zV:27). → Obligations: gate evaluation (zV:33), the transition contract (zV:79–146), two-pass order (zV:176–190). → Evidence: tests defined in 00 (zV:152, zV:174); AOVM-2 fault injection in 00 (zV:146) |
| zX | A non-binding reservoir: architecture, a candidate carrier-frequency pipeline, lifecycle and assurance proposals, and restatements of 00 (zX:3–7) | Purpose: support without binding (zX:5). → Obligations: none for the admitted outputs (zX:5), but "shall" text throughout (RFC 2119, zX:3865). → Evidence: the notebook (UNV-1, unverified; zX:7); external facts (UNV-2) |
| R0 | A decision record accepting the coverage/output split (R0:3–15) | Purpose: record the decision and its limits. → Obligations: none added (R0:15). → Evidence: an unnamed authority and an unheld transcript (R0:5–6) |
| RGC | The change log of the 23 November coordinated revision (RGC:16–21) | Purpose: describe the candidate revisions. → Obligations: the governance recommendation (RGC:51). → Evidence: exact-text comparison and LaTeX checks (RGC:43–46); the originals are not held (RGC:7) |
| CTX00 | The Ctx 00 evidence-status assessment; freeze not approved (CTX00:1–8, 47–59) | Purpose: record the E-01 to E-05 status. → Obligations: closure criteria per item. → Evidence: six web locators (CTX00:61–68), not fetched in this audit |
| E01 | A partial Appendix A reconstruction plus a reviewer protocol (E01:1–7, 68–91) | Purpose: E-01 readiness. → Obligations: predicates 1–6 (E01:77–82). → Evidence: the workbook (absent, NA-3) and four source URLs (E01:30–33) |

### 2.2 Phase A register rows

Class abbreviations used below: `auth` = authority, `defc` = definition_conflict, `trace` = traceability_break, `src` = source_issue, `omit` = omission, `purp` = purpose_departure. Native label = Navaja_ label. Conflict status is given for `defc` rows.

| Row | Claim (what goes wrong) | Anchors | Class | Native | Status |
|---|---|---|---|---|---|
| A-00-1 | No channel list or grid of $f_c$ is defined, so FRQ-001 inspection (i) and the plan check have no set to check. $N_c=103$ (storage budget only) exceeds the 102 contiguous ±100 kHz allocations that fit wholly inside 87.5–108 MHz, which is consistent only if 00:727 does not require full containment; that sentence leaves the point open. Search: "channel grid", "channel plan", "list of channels", "87.6", "87.7", "88.1", "N_c" in 00 → only 00:722. | 00:249 (expected site); 00:439; 00:722; 00:727 | omit | execution | open |
| A-00-2 | RSL-1 says numerals up to 6.5.5 were read, yet lists 5.1.3, 5.1.8, 5.1.12, 5.2.3–5.2.5 and 3.53, all below 6.5.5, as "not yet read" | 00:91; 00:93 | src | execution | open |
| A-00-3 | RSL entries have six fields, with no slot for the publication locator, reviewer or date that the Ctx 00 closure check requires per entry | 00:84 (expected site); Workflow:139 | omit | execution | open |
| A-00-4 | Ground-truth vacant observations are unassigned channels, the same population as the vacant reference set that sets $Z_{n,j}$ and $\hat\sigma_j$. $P_{fa}$ is therefore in-sample. False alarms on assigned stations that are off air are never in the $P_{fa}$ denominator, yet those are what turn `ASSIGNED_FREE` into `CONSISTENT` | 00:526; 00:593; 00:356–359 | purp | concept | open |
| A-00-5 | $\mathrm{SNR}_c$ divides the power injected at the sensor's reference plane by the T3 receiver's vacant-channel floor; the unstated assumption is that T3's noise equals the sensor's | 00:595–604 | src | execution | open |
| A-00-6 | Verification must be announced by "a health point with the state verification", but the `health` schema has no state field | 00:401; 00:644 | trace | execution | open |
| A-00-7 | SCN-001 excludes only watchdog-restart intervals, while periodic verification "interrupts the scan" at least every $T_{\text{ver}}$. A deployment run that contains a verification fails whenever the interruption pushes a scan interval past 10 s (the duration is not stated) | 00:401; 00:732 | defc (suspected) | execution | open |
| A-00-8 | The storage "bound" omits timestamps and tags, and caps strings at 32 B although `validity_flags` values exceed it (e.g. `HEADROOM_LOW,VACANT_SET_INSUFFICIENT`, 36 B) | 00:722 | src | execution | open |
| A-00-9 | The verification map lists DI-09 and DI-12 for AOVM-2 but omits DI-01, DI-02 and DI-05, which zV makes provisional for three AOVM-2 rows | 00:756; zV:146 | trace | execution | open |
| A-00-10 | The deferred-item register has no "reason it is open" column, and five items cite non-requirements under *Governs* (DI-10, 11, 12, 14, 16) | 00:765; 00:776–782; Workflow:59 | trace | execution | open |
| A-00-11 | Verification "counts as downtime for AVL-001", but AVL-001 is record-based with a three-scan-period look-back, so a short verification produces no downtime | 00:401; 00:738 | defc (suspected) | execution | open |
| A-00-12 | `records_published`, the reference count of SCL-001, is undefined: per-scan or cumulative, whether it includes `health` points, and its behaviour across restarts | 00:644 (expected site); 00:741 | omit | execution | open |
| A-00-13 | RSL-11 says it governs how the expanded uncertainty of $P_c$ and its coverage factor are expressed, but $U_{P,c}$ is a worst-case bound with no coverage-factor field | 00:182; 00:323 (expected site); 00:333; 00:619 | omit | execution | open |
| A-00-14 | The revision label stayed A\* (00:40, 00:47; "a change of revision is recorded there", 00:20) although content dated 2026-12-09 was added after the reviews that cite A\* | 00:20; 00:40; 00:47; 00:225; 00:771 | trace | execution | open |
| A-00-15 | OCC-001 "use all annotated observations", versus the writer rule and zV excluding INVALID/NOT_EVALUABLE or overflow scans from the acceptance statistics, a selection made after processing | 00:591; 00:652; zV:204 | defc (suspected) | execution | open |
| A-zV-1 | Gate A4 requires "valid frequency mapping", but A4 maps only to `SPECTRUM_INVALID` (frames, finite PSD). No AOVM-2 flag tests the mapping at run time; MAP-001 tests it only at verification (00:617, 00:793) | zV:41; zV:152; zV:162 | trace | execution | open |
| A-zV-2 | `TEMPLATE_INVALID` clears when a template "is activated after verification (`00`)". 00 makes the template part of the calibration record (00:506), and that record's activation route is defined (00:401), but 00 gives no template-specific verification or drift criterion, so "valid template" has no test | zV:164; 00:401 (expected site); 00:506 | trace | execution | open |
| A-CTX00-1 | E-04's closure adds "laboratory standards" to the applicability questions; the 00 ledger's E-04 covers RSL-4, 5 and 9 only | CTX00:39; 00:197 | defc (suspected) | execution | open |
| A-CTX00-2 | The findings drawn from web sources (e.g. that Resolution 31/2025 recites 2021–2024 updates) cannot be confirmed without the locators | CTX00:13; CTX00:61–68 | purp | unverifiable | unresolved |
| A-E01-1 | Predicate 3 fixes the chain base → 377 → 581 → 675, and predicate 5 checks only *later* amendments. 406/2026, listed in RSL-1 and unresolved in 00's E-01, is never examined | E01:79; E01:81; 00:90; 00:188 | omit | execution | open |
| A-E01-2 | `CTX00-FRZ-01` is credited to the CTX00 record, which never contains it (search "FRZ" in CTX00: 0 hits) | E01:91; E01:101 | trace | execution | open |
| A-E01-3 | Check 5 and findings F01–F06 cannot be confirmed: the workbook is absent | E01:13 | purp | unverifiable | unresolved |
| A-E01-4 | No predicate establishes that the February baseline PDF is itself the effective consolidated Appendix A; predicate 1 checks only extraction completeness | E01:4; E01:77 | omit | execution | open |
| A-Workflow-1 | The derived copy contains edits not yet in the PDF, but "if the two differ, the PDF governs", so those edits are not in force by the document's own rule | Workflow:3 | src | execution | open |
| A-Workflow-2 | Gate placement, connector A and R0–R3 re-entry appear only in figures | Workflow:85 | purp | unverifiable | excluded (figure scope restriction) |
| A-Workflow-3 | The "excluded" and "outside the system boundary" rules overlap with no precedence. 00 records carrier-frequency error as Excluded and field strength as Outside, although both are governed and both unmeasurable | Workflow:135; 00:277; 00:280 | src | execution | open |
| A-Workflow-4 | The change note says the all-measurands obligation was replaced "(its text is not retained in this document)". Whether the governing PDF still holds it cannot be determined | Workflow:125; Workflow:3 | purp | unverifiable | unresolved |
| A-R0-1 | The decider is not named and the evidence (transcript) is not held, against the records obligation | R0:5; R0:6; Workflow:187 | omit | execution | open |
| A-R0-2 | Labelled R0, but no Ctx 00 artifact is approved and no downstream invalidation or confirmation is recorded, as R0 requires | R0:7; R0:21–26; Workflow:85; Workflow:87 | defc (suspected) | execution | open |
| A-RGC-1 | The exact-text comparison and the governance fallback rely on originals that are "not held in this set" and were never identified | RGC:7; RGC:43; RGC:51 | src | execution | open |
| A-RGC-2 | The status note withdraws "the LaTeX checks" without naming which bullets, so whether "AOVM-2 unchanged" applies to the Markdown set is undetermined | RGC:5; RGC:40–47 | src | execution | open |
| A-zX-1 | "The flags of this pipeline are informational there", although its own list contains `GAIN_SATURATION` and `SAMPLE_LOSS`, which zV makes aliases of the INVALIDATING flags `ADC_CLIP` and `RX_OVERFLOW`. A clipped capture flagged `GAIN_SATURATION` would be read as informational. (The `HEADROOM_LOW` entry of the reference-procedure list lies in EL-30 and is not used.) | zX:704; zX:684–702; zV:157; zV:160 | defc (suspected) | execution | open |
| A-zX-2 | The scope fence says the document "binds nothing" (so those sections bind nothing), but its classification covers "Parts II to V", and the H1 sections at zX:176 and zX:3610 are siblings of the Parts. Whether their content is candidate, future or context is undetermined | zX:5; zX:176; zX:3610 | auth | execution | open |
| A-zX-3 | A document that "binds nothing" states a "mandatory calibration contract" for the admitted outputs and requires Tier 1 for $P_c$, while calling Tier 1 optional | zX:5; zX:3328; zX:3366 | auth | execution | open |
| A-zX-4 | The baseline eligibility ceiling (Screening for carrier-frequency error) contradicts Table 3 (Screening → Compliance) and Table 2 ("sole path to compliance-grade") | zX:3006; zX:2982; zX:3025; zX:3058 | defc (suspected) | execution | open |
| A-zX-5 | The future framework applies COMPLIANT/NON_COMPLIANT labels to occupancy against a "policy-defined" threshold and to $P_c$, for which 00 records no governing limit | zX:2988; zX:3228; zX:3236; 00:283; 00:307–308; Workflow:51 | purp | concept | open |
| A-zX-6 | "Unsupported" for adjacent-channel emission rests on an illustrative 70 dB figure; RSL-1 gives 25 dB and 35 dB near-offset limits | zX:2986; zX:3616; 00:281 | defc (suspected) | execution | open |
| A-zX-7 | No verification state is defined before the first completed verification ($t_{\text{last\_verify}}$ does not exist) | zX:1820 | src | execution | open |
| A-zX-8 | The primary-reason order for other measurands covers 4 of 12 flags. This is the sentence before EL-31, so it is not excluded | zX:2714 | src | execution | open |
| A-zX-9 | I/Q-residual reuse requires traceability "to the current MCC", which exists only in the future framework | zX:2125 | src | execution | open |
| A-zX-10 | The notebook's behaviour and the pipeline figure are unverified | zX:7; zX:53 | purp | unverifiable | excluded (EL-01, EL-02) |
| A-zX-11 | MCC loss gives Screening-Grade (zX:2972, zX:3282) versus Conditional (zX:2948, zX:3026) | zX:2948; zX:2972; zX:3026; zX:3282 | defc (suspected) | execution | open |
| A-zX-12 | The downgrade when "$U$ exceeds the guard-band width" has no separate width to compare with: in GB-01 and the Conservative Guard-Band Rule the guard band is $U$ itself, so the trigger compares $U$ with $U$ | zX:3815; zX:2896–2906; zX:3210 | src | execution | open |
| A-zX-13 | MCC early renewal is mandatory on every Tier 2 calibration, and Tier 2 is the routine periodic verification | zX:2972; zX:3332 | purp | concept | open |
| A-zX-14 | Gain quantization (±2–8 dB) is named as the power-accuracy limit, despite per-gain-state $C_{\text{cal}}$ in 00 | zX:2983; 00:384; 00:401 | defc (suspected) | execution | open |

**Phase A counts:** 45 rows (00 15, zV 2, CTX00 2, E01 4, Workflow 4, R0 2, RGC 2, zX 14). By status: 40 open, 3 unresolved, 2 excluded (unchanged by Verification; six claims were narrowed, see §12).

## 3. Phase B — Corpus-wide consistency (run once, all four core documents together)

**Gate outcome: `degraded`.** All three direct checks are covered. B.1 and B.3 carry NA-1 and NA-2: every [Workflow] anchor is an anchor into the derived copy. The gDissect_ verdict is stated.

**Tool.** gDissect_ was applied as supplied text, in *document-group mode*. Members are the four core documents. Edges are ownership and definition pointers. A trigger collision means an authority overlap. Disclosure: **independence downgrade**. The member dissections are the Phase A rows, produced sequentially by the same agent rather than by one subagent per member, so the dissections are not independent of one another. The evidence layer is incorporated as the record of decisions taken across the members.

### 3.1 gDissect_ output

**0. Members.**

| Member | Kind | Dissection source | Interface block source | Missing |
|---|---|---|---|---|
| Workflow | normative document | Phase A (this run) | Phase 1 quotes below | the canonical PDF (NA-1) and pending-changes list (NA-2) |
| 00 | normative document | Phase A | quotes below | — |
| zV | normative document | Phase A | quotes below | — |
| zX | normative document (non-binding) | Phase A | quotes below | the notebook (excluded by the notebook rule) |

No quoted interface contradicts its dissection.

**Interface blocks** (verbatim, each with its anchor):
- *Workflow.* Purpose: "an engineering lifecycle for developing, building, and verifying the SDR-based FM spectrum-monitoring sensor" (Workflow:5). Input: "the approved upstream artifacts, applicable source material, unresolved items, and stage-specific constraints" (Workflow:31). Output: the five artifacts (Workflow:157–165). Mentions: "as defined in `00_sdr_sensor_design` and governed for validity by `zV`" (Workflow:117); "the controlled Regulatory Source List in `00_sdr_sensor_design`" (Workflow:139); "recorded in `00_sdr_sensor_design` and [CTX00]" (Workflow:235). zX is not mentioned.
- *00.* Purpose: "defines the end-to-end design of a low-cost, continuously operating SDR spectrum-sensing system" (00:6). Input: I/Q captures under the active calibration and capture-plan records (00:437, 00:458). Output: "per-channel calibrated received power and occupancy" (00:6), stored as `channel_power` (00:642). Mentions: zV owns the validity framework (00:16); zX "binds nothing" (00:42); `Workflow` lifecycle, baselines, change control (00:43).
- *zV.* Purpose: "owns the measurement-validity gates, states and transition contract, the Admitted-Output Validity Matrix" (zV:27). Input: "The tests that raise these flags are defined in `00_sdr_sensor_design`" (zV:152). Output: "stored with every record as `validity_matrix_rev`" (zV:150). Mentions: "The release rule is owned by `00_sdr_sensor_design`" (zV:198); the Project Definition and Requirements Baselines of `Workflow` (zV:13).
- *zX.* Purpose: "supports the two admitted outputs of `00_sdr_sensor_design` and binds nothing for them" (zX:5). Input: not stated for the admitted outputs; the candidate pipeline takes "retained complex baseband samples" (zX:208). Output: candidate records (zX:714–746). Mentions: owners 00 and zV prevail (zX:3).

**1. Group concept.** The corpus defines and governs a two-output FM screening sensor. The stated group purpose is "calibrated FM-channel occupancy and received-power screening and technical support to compliance assessment" (Workflow:117). The decomposition: a **lifecycle owner** (Workflow) sequences baselines and change control; a **definition owner** (00) defines what is measured; a **validity owner** (zV) decides what may be released; a **non-binding reservoir** (zX) holds candidate and future material. This split is meant to keep binding definitions in one place each and to prevent candidate material from leaking into requirements. Shared assumptions: owners prevail over restatements (00:16, zV:29, zX:3), and there are exactly two admitted outputs (Workflow:121, zV:19, zX:5). No member contradicts either assumption.

**2. Group trip.** The order is written in Workflow:15–27 and Workflow:29–35, so it is not inferred.
1. **Workflow Ctx 00.** The PDB needs the RSL, the measurand set and the coverage matrix. The RSL and coverage matrix are in 00 (edge Workflow→00, *written*: Workflow:139). Evidence comes from the evidence layer (*written*: Workflow:235).
2. **Workflow Ctx 01.** The Requirements Baseline is drawn from the requirement material of 00 (Table 1.7). The edge is *written* in 00:366 (identifiers "shall match those of the approved Requirements Baseline") but not in Workflow, which names no source for requirement text.
3. **Workflow Ctx 02.** The architecture is 00's estimators plus zV's matrix (00→zV *written*: 00:16; zV→00 *written*: zV:152, zV:198).
4. **Workflow Ctx 03.** The BVS uses 00's verification procedures and register (*written*: 00:763, Workflow:63).
5. **Build and verification.** The procedures of 00 and the AOVM-2 fault injection run (zV:146 → 00:744, *written*).
- **zX** sits outside the backbone. Its edges point into 00 and zV (zX:3). No edge points from the backbone into zX, so zX is an *implied* side branch, reached only when someone chooses to read it.

**3. Subgroups.**
- **{00, zV}: runtime subgroup.** It produces and releases $P_c$ and $s_c$ without Workflow. It was designed to run alone at runtime; it lacks the approved baselines that make its numbers requirements.
- **{Workflow, evidence layer}: Ctx 00 subgroup.** It decides the scope freeze without the runtime documents, except that it reads the RSL in 00.

**4. Issues.** These are recorded as register rows in §3.3. Group-level findings: one item defined at two owner sites (B-X-1); a coverage gap where the obligation is stated in Workflow and no member defines it (B-X-7); a missing register entry for an open parameter (B-X-8). The other group-level observations propagate Phase A rows across members and are linked `same_as`.

**5. Concepts and their executions.**

| Concept | Where it is stated | Where it is executed | Concept sound? | Execution sound? | Issues |
|---|---|---|---|---|---|
| Single owner per definition | 00:16; zV:29; zX:3 | Restatements in zV and zX | yes | no | A-00-15, A-zX-1, A-zX-3, C-SF1-1–3 |
| Coverage inventory vs admitted outputs | Workflow:121; R0:13 | 00 Tables 1.4–1.5 | yes | no | A-Workflow-3, B-X-7 |
| Validity before release | zV:33 | zV:154–170 with 00's tests | yes | partly | A-zV-1, A-zV-2 |
| Deferred items with closure conditions | Workflow:59–65 | 00:765–782 | yes | no | A-00-9, A-00-10, B-X-8, C-DEP1-1–4 |
| Derived copy of a canonical PDF | Workflow:3 | the supplied copy | yes | no | A-Workflow-1, 0-Workflow-1 |
| Decision records as evidence | Workflow:187 | R0, CTX00, E01 | yes | no | A-R0-1, A-R0-2, A-E01-2 |
| Non-binding reservoir | zX:5; 00:42 | zX Part IV and the unnumbered H1 sections | yes | no | A-zX-2, A-zX-3 |
| Detector evaluated by $P_d$/$P_{fa}$ | 00:372 | 00:591–614 | **no** in its current form (in-sample $P_{fa}$) | — | A-00-4 |

**6. Verdict: Undetermined.** An unverifiable issue sits on the backbone and could change which verdict applies. The canonical [Workflow] PDF is absent (NA-1, 0-Workflow-1), and whether it still holds the replaced all-measurands obligation is unresolved (A-Workflow-4). If it does, Workflow's own precedence rule (Workflow:3) makes that obligation govern the Ctx 01 completeness edge (Workflow:39 → 00). The two-output decomposition would then conflict with the governing text, which is the *Redo* condition. If it does not, the remaining issues are execution errors or concept errors confined to members (A-00-4 in 00; A-zX-5 and A-zX-13 in zX's future framework). The boundaries would hold, which is the *Continue* condition. **What would settle it:** reading `zz_Workflow.pdf` and the pending-changes list.
- **Carries forward regardless:** single-owner definitions, the coverage/output split, validity before release, deferred items with closure conditions, the non-binding reservoir, decision records as evidence.
- **Does not carry forward:** in-sample $P_{fa}$ evaluation (A-00-4); formal compliance labels against policy thresholds (A-zX-5); MCC renewal triggered by routine verification (A-zX-13).
- **Phases as currently implemented:** Ctx 00 (sound concept; open evidence E-01 to E-05); Ctx 01 (undetermined, NA-1); Ctx 02 (unsound feasibility deferral, C-DEP1-4); Ctx 03 (unsound DI-15 placement, C-DEP1-3); verification (circular support, C-DEP1-1; C-DEP1-2 demoted to `unresolved`).

### 3.2 Direct checks

**B.1 Authority** (map as resolved in Phase 0; all six claims `confirmed`).
- *Overlap:* the E-01 to E-05 items have two definition sites, 00:185–200 and CTX00:10–45, and Workflow:235 names both (B-X-1). They already diverge on E-04 (B-X-2).
- *Overlap acknowledged by the corpus:* zV restates the release rule of 00 (zV:198). The restatement diverges on which observations count as acceptance evidence (B-X-3).
- *Violation:* the non-binding zX states obligations for the admitted outputs (B-X-4).
- *Structure:* the fence does not cover two H1 sections (B-X-5).

**B.2 Scope fence** (zX must not override owner thresholds or flags).
- $\Delta_{\mathrm{det}}$: zX declares a distinct parameter (zX:2250). No violation.
- $V_{\min}$: zX does not restate it; the only occurrence is the fence's own example at zX:5.
- `HEADROOM_LOW`: zX defers to zV (zX:2079). No violation.
- Flag classes: violated at zX:704 (B-X-6).
- $D_c$ and the $P_c$ bandwidth: precondition leaks, recorded by SF-1 (C-SF1-2, C-SF1-3).

**B.3 Traceability** (source → definition → estimator → AOVM-2 gate → stored field).

| Output | Source (RSL) | Definition | Estimator | AOVM-2 gate | Stored field |
|---|---|---|---|---|---|
| $P_c$ | **open**: no governing entry (00:283); DI-10 (00:776) | present (00:253) | present (00:497) | present (zV:154–168, power column) | present (`power_dbm`, 00:642). Uncertainty field **broken**: no coverage factor (B-X-9). Channel set **broken** (B-X-10) |
| $s_c$ | **open**: RSL-2 (00:97–102), assignment evidence E-03 (00:193–194) | present (00:556) | present (00:504–550) | present (occupancy column) | present (`state`, `detector_occupied`, `gamma_dbm`, `noise_floor_dbm`, `release_margin_db`; 00:642, 00:648) |

Open-parameter register check. Every parameter marked proposed or provisional has a register entry (DI-01 to DI-16). Two gaps remain:
- The declared reporting interval of $D_c$ (00:263), read by the *Channel silent* alert, has no value and no entry (B-X-8, `unresolved`: the text calls it "declared", not open).
- The register lacks the "reason it is open" field that Workflow:59 requires (B-X-11, `same_as` A-00-10).

### 3.3 Phase B register rows

| Row | Claim | Anchors | Class (native) | Status | Links |
|---|---|---|---|---|---|
| B-X-1 | E-01 to E-05 are defined at two sites, and Workflow names both, so no single owner defines the items | Workflow:235; 00:185–200; CTX00:10–45 | auth (overlap) | open | related_to A-CTX00-1 |
| B-X-2 | The E-04 definitions diverge between the two sites | CTX00:39; 00:197 | defc (suspected; overlap) | open | same_as A-CTX00-1 |
| B-X-3 | zV's restated release rule excludes INVALID/NOT_EVALUABLE outputs from acceptance statistics; the owner says "use all" | zV:204; 00:591 | defc (suspected; restatement divergence) | open | same_as A-00-15 |
| B-X-4 | A non-binding document imposes obligations on the admitted outputs | zX:3328; zX:3366; zX:5 | auth (violation) | open | same_as A-zX-3 |
| B-X-5 | The scope fence does not reach the sibling H1 sections | zX:5; zX:176; zX:3610 | auth (fence structure) | open | same_as A-zX-2 |
| B-X-6 | zX assigns the informational class to aliases of INVALIDATING flags | zX:704; zV:157; zV:160 | defc (suspected; fence violation) | open | same_as A-zX-1 |
| B-X-7 | Workflow requires a "compliance-relevant measurand set" in the PDB; no binding document defines that set. 00 classifies measurand classes (Table 1.4) and leaves the classification of $s_c$ open (M-15) | Workflow:131; 00:273 (expected site); 00:307 | omit (coverage gap) | open | — |
| B-X-8 | The reporting interval of $D_c$ is declared but given no value and no register entry. Whether it is an "open item" in the sense of 00:763 is a reading, not stated (demoted in Verification, §12) | 00:263; 00:765 (expected site) | trace (open parameter without entry) | unresolved | — |
| B-X-9 | Trace link from $P_c$ to its uncertainty field: coverage factor absent | 00:182; 00:323 | omit (broken link) | open | same_as A-00-13 |
| B-X-10 | Trace link from both outputs to their channel set: no definition site | 00:249; 00:722 | omit (broken link) | open | same_as A-00-1 |
| B-X-11 | The register lacks a field that Workflow requires | 00:765; Workflow:59 | trace (register field) | open | same_as A-00-10 |
| B-X-12 | The derived-copy precedence affects every Workflow → member edge | Workflow:3 | src (propagated) | open | same_as A-Workflow-1 |

**Phase B counts:** 12 rows (11 open, 1 unresolved). 3 are new defects (B-X-1, B-X-7, B-X-8); 9 are `same_as` earlier rows.

## 4. Phase C — Epistemic-state and traceability assessment

**Gate outcome: `passed`.** Each of the four tasks has an output. The validator status is reported verbatim below. Every conflict has `proposed_reconciliation: null` and an extractor conflict status (`suspected`). No input missing for Phase C removed a check: the tasks use 00, zV and zX, which are complete. NA-1 does not touch the Phase C anchors in Workflow:61 and Workflow:63 beyond the standing caveat on the derived copy.

### 4.1 technical-concept-extractor run

- **Tool:** technical-concept-extractor v1.3-CEBRI, unpacked from the supplied archive (19 scripts, schema, template and test files). Its own test suite passed before use (77 tests OK).
- **Source:** `quartet.md`, the four core files concatenated in the order Workflow, 00, zV, zX, each preceded by a one-line file-boundary heading. SHA-256 `fb86eda9e459127de406d452d4f1006e01580e536d73bc40ca0bb4d6aebe2c36`, 5,201 lines. **Line offsets** (file line L → source line L + offset): Workflow +1, 00 +240, zV +1107, zX +1334.
- **Figure exclusion.** The bundled detector excluded 9 figure lines (images and three Workflow captions). Four further placeholder captions were declared with `r.EXC`: 00:225, 00:420, zX:37, zX:53.
- **`user_focus` recorded:** "Phase C of auditing-sdr-measurands: SF-1 owner/restatement pairs, TR-1 flag classes outside zV, DEP-1 deferred-item dependencies (scoped; not whole-document)". The extractor has no `--focus` option that limits its coverage gate, so the scope is recorded and coverage stays incomplete by design: 1,026 inventory items are unresolved.
- **Contents:** 9 concepts, 23 propositions (each with a `logical_form`), 32 anchors, 12 support dependencies, 4 conflicts, 1 source issue.
- **Validator status (verbatim):** `PARTIAL: structurally valid, but release gates are not satisfied` (exit code 3; confirmed by a separate re-run with `--summary-json`).
- **Checks `not_run`:** independent provenance and support, blind relocation and conflict probes, semantic review (reviewer not independent of the extractor), boundary review, `role_fit`, `locator_agreement`, stability probe, reference recall. All 23 propositions remain **V0**. Nineteen of the 32 anchors fail the heuristic `boundary` check (interior ratio 0.305). The anchors are exact line slices but were not checked at sentence level.
- **Files:** `quartet.tce_run.json`, `quartet.tce_report.md`, `quartet.validator_output.txt` (delivered alongside this report).

### 4.2 SF-1 — Scope-fence precondition leaks

| Pair | Owner (definition site) | Restatement | Result | Row |
|---|---|---|---|---|
| Calibration contract | 00:401: a traceable source distinct from T3, a declared $T_{\text{ver}}$, a stated $u_{\text{ver}}$, record applicability, activation at a scan boundary | zX:3328: "the mandatory calibration contract is limited to" a list without these | **Leak.** Conflict `x-sf1-cal` (suspected) | C-SF1-1 |
| $D_c$ | 00:263–271: computed only from released $s_c$; "the only definition of the occupancy statistic" | zX:3432: "Threshold-, energy-, or feature-based detection over repeated observation windows" | **Leak** (estimator condition dropped). Conflict `x-sf1-dc` (suspected) | C-SF1-2 |
| $P_c$ integration window | 00:497–501 with 00:494: bins of $f_c\pm100$ kHz in the home capture; 00:253 "$B_c=200$ kHz" | zX:3370: "over the analysis bandwidth $B$ (nominally 200 kHz)" | **Leak** (exact window and home-capture condition loosened). Conflict `x-sf1-bc` (suspected, `slip_candidate: true`) | C-SF1-3 |
| Free release (OCC-002) | 00:556–567: $o_c=0$, $v_c=1$, $M_c\ge10$ dB, $\gamma_c\le P_{\text{req},c}$ | zX:2714: all four conditions restated | No leak (compatible) | — |

### 4.3 DEP-1 — Deferred-item dependency graph

- **Nodes.** One proposition per relevant register item: DI-03, 04, 05, 12, 15 at 00:769–781. Activities: Phase 5 site check (00:686), OCC-001 acceptance set (00:612), AOVM-2 headroom equivalence test (00:744). Feasibility statement: 00:550. Gate rules: Workflow:61 and Workflow:63. The calibration contract: 00:401.
- **Edges.** There are 12. Eleven are `explicit_span`. One is `extractor_inferred`: d-07, acceptance set → DI-05, because the detector cannot evaluate a capture with fewer than $V_{\min}$ vacant channels (00:540).
- **Computation.** Strongly connected components were found by the extractor's own cycle computation (`release_controls`).
- **Other items.** DI-01, 02, 06–11, 13, 14 and 16 have no support edge into another item in this graph. Each closes by an independent measurement or a reviewer declaration.

| Component | Members | Effective tier (min of local tiers) | dependency_status | Row |
|---|---|---|---|---|
| SCC-1 | `p-di05` ↔ `p-site`: DI-05 closes by the site check (00:771), and the site check requires "at least $V_{\min}$" channels (00:686) | V0 (all local tiers V0) | `cyclic`; taint names the component | C-DEP1-1 |
| SCC-2 | `p-di12` → `p-hl-test` → `p-acc` → `p-di12`: DI-12 closes by the equivalence test (00:778); the test uses the acceptance observations; the acceptance statistics are recomputed under the class that DI-12 decides (00:744) | V0 | `cyclic` *as computed by the extractor*. **Demoted in Verification:** the node `p-acc` conflates the raw acceptance observations (which the test reads) with the acceptance statistics (which the class change recomputes). With the two split, there is no cycle | C-DEP1-2 (`unresolved`) |

An alternative reading could break SCC-1: the *proposed* value of 10 (00:771, "The proposed value applies until then") is a fixed input to the site check, not the item under closure. The cycle is kept as the skill requires, and this reading is stated here.

**Gate rules contradicted without a cycle** (DEP-1 step 5):
- **C-DEP1-3.** DI-15 ($\epsilon_C$) is a Ctx 03 item (00:781), and Workflow:63 requires Ctx 03 items to be closed before build. But its closure condition needs "the constancy of $C_{\text{cal}}(f_k,g)$ measured in the calibration record". That the record comes from measuring the built hardware is *inferred*: 00:401 does not say "built", but Workflow:63 gives exactly this case (a calibration constant measured on the built prototype) as its example of a verification-stage item.
- **C-DEP1-4.** DI-04 ($\kappa$) is a verification-stage item (00:770). Yet 00:550 says the detector's ability to meet OCC-001 depends on "the residual spread … and on $\kappa$" and that this evidence "belongs to the Ctx 02 feasibility basis". The line names $\kappa$; DI-03 ($\sigma_{\min}$, only a floor on $\hat\sigma_j$, 00:536) and $\Delta_{\text{det}}$ are not named, so the finding is narrowed to $\kappa$ in Verification. Workflow:61 requires every item needed for the feasibility of a material architecture decision to be closed at the Ctx 02→03 gate.

Fail-closed: no cycle raises any status. Every member keeps its V0 local tier.

### 4.4 TR-1 — AOVM-2 flag-to-producer traceability

| Flag (zV row) | Producer and trigger in 00 | zV class (Occ/Power) | Claims outside zV | Result |
|---|---|---|---|---|
| `CONFIG_INVALID` (zV:156) | 00:457–458 | INV/INV | zX:2720 ("AGC enabled raises `CONFIG_INVALID`") | consistent |
| `RX_OVERFLOW` / `SAMPLE_LOSS` (zV:157) | 00:652 | INV/INV | 00:652 (power withheld, $s_c$ Uncertain); **zX:704 via alias `SAMPLE_LOSS`: informational** | **conflict** |
| `FRAME_DROPPED` (zV:158) | 00:652 | INV/INV | 00:652 | consistent |
| `GAIN_STATE_MISSING` (zV:159) | 00:451–452 | INV/INV | zX:2983 ("a missing gain state … not released"); zX:3472 defers to zV | consistent |
| `ADC_CLIP` / `GAIN_SATURATION` (zV:160) | 00:445–446 | INV/INV | zX:2983 ("`ADC_CLIP` … not released"); zX:2079 defers; **zX:704 via alias `GAIN_SATURATION`: informational** | **conflict** |
| `HEADROOM_LOW` (zV:161) | 00:448–449 | I/Q | zX:2983 ("qualifies"); zX:2079 defers | consistent |
| `SPECTRUM_INVALID` (zV:162) | 00:454–455 | INV/INV | 00:567 | consistent |
| `CAL_INVALID` (zV:163) | 00:460–461, 00:401 | NE/NE | zX:2983 ("an invalid calibration record … not released") | consistent |
| `TEMPLATE_INVALID` (zV:164) | 00:463–464 (trigger); **clear condition refers to a verification 00 does not define** | NE/Q | — | **source issue** |
| `DC_GUARD` (zV:165) | 00:437, 00:439 | INV/INV | 00:567 | consistent |
| `VACANT_SET_INSUFFICIENT` (zV:166) | 00:540 | NE/Q | 00:567 | consistent |
| `IMAGE_SUSPECT` (zV:167) | 00:437 | INV/Q | 00:567; zX:3626 defers | consistent |
| Candidate-pipeline flags (zV:168) | zX pipeline | I/I | zX:2383, 2720 (`HARMONIC_UNVERIFIED`, `AGC_STATE_MISSING` informational) | consistent |

Every trigger is anchored. Rows: **C-TR1-1**, the alias class conflict at zX:704 (extractor conflict `x-tr1-flags`, suspected, linked `same_as` A-zX-1). **C-TR1-2**, the undefined template verification (extractor source issue `si-tr1-tmpl`, linked `same_as` A-zV-2). Fail-closed: zV is the owner, the divergent restatement is routed to it as a defect, and nothing is harmonized.

### 4.5 UNV-1 — Unverified implementation-recipe isolation

**Counts:** 12 inventory rows, of which 6 are `possible_notebook_reference`. 32 exclusion-log lines were applied before the inventory. Qualification for every row: `unverified_implementation_reference`; usage `{index_default: false, train_default: false}`; candidate or quarantine view only.

| Row | Reference (provenance) | Anchor | Missing (`not_specified`) | Native label |
|---|---|---|---|---|
| C-UNV1-1 | "GNU Radio RDS blocks or the `redsea` CLI" (explicit_span) | 00:579 | source, version | unverified_implementation_reference |
| C-UNV1-2 | Claim that the ZMQ PUB socket "discards messages without notice when a subscriber falls behind" (explicit_span) | 00:652 | source of the behaviour claim, ZMQ version | unverified_implementation_reference |
| C-UNV1-3 | `hackrf_info`, `hackrf_transfer` smoke test (explicit_span) | 00:470 | tool version (reference \[8\] has no edition) | unverified_implementation_reference |
| C-UNV1-4 | `docker-compose` stack "flowgraph + writer + telegraf + (node exporter)" (explicit_span) | 00:722 | image and component versions | unverified_implementation_reference |
| C-UNV1-5 | Watchdog "systemd Restart=always" (explicit_span) | 00:792 | unit configuration, version | unverified_implementation_reference |
| C-UNV1-6 | NTP (Chrony) "keeping nodes within tens of ms" (explicit_span) | 00:716 | source of the bound, configuration | unverified_implementation_reference |
| C-UNV1-7 | "The configuration validator additionally requires …" (explicit_span) | zX:2001 | identity: is this the notebook? (not equated by an anchored statement) | possible_notebook_reference |
| C-UNV1-8 | Receive-control API names `amp_enable`, `if_gain_db`, `baseband_gain_db`, legacy `lna_gain_db` (explicit_span) | zX:2011–2019 | identity, version | possible_notebook_reference |
| C-UNV1-9 | Capture sequence "sample-rate → frequency → gain chain", warm-up of 131,072 samples (explicit_span) | zX:2037–2043 | identity, version | possible_notebook_reference |
| C-UNV1-10 | "`IQCalibration` object" (explicit_span) | zX:2092 | identity, version | possible_notebook_reference |
| C-UNV1-11 | "supplied through `FrequencyCalibration`" (explicit_span) | zX:2531 | identity, version | possible_notebook_reference |
| C-UNV1-12 | "A 6 dB headroom target may be used as a reference implementation" (explicit_span) | zX:3618 | whether "reference implementation" here means the notebook | possible_notebook_reference |

**"No source-backed evidence" ledger (DSP-pipeline elements).**
- *Candidate carrier-frequency pipeline, Stages 1–6 (zX:1989–2766):* described only through the unrecorded notebook (zX:7) and the `possible_notebook_reference` rows above. **The admitted outputs are unaffected.** They are produced from the wideband capture plan of 00, not from this pipeline (zX:3384; 00:437).
- *Admitted-output chain:* the flowgraph (its figure is excluded), the ZMQ transport and the writer are *specified* by 00, but the tool behaviour they rely on is unrecorded (C-UNV1-2 to C-UNV1-5). The admitted outputs' definitions are unaffected. The `FRAME_DROPPED` control (00:652) detects sequence gaps whether or not the ZMQ claim holds.

### 4.6 Phase C register rows

| Row | Claim | Anchors | Class (native) | Conflict status | Status | Links |
|---|---|---|---|---|---|---|
| C-SF1-1 | The restated calibration contract drops owner preconditions | zX:3328; 00:401 | defc (`definition_conflict`) | suspected | open | related_to A-zX-3 |
| C-SF1-2 | $D_c$ restated with other estimation methods | zX:3432; 00:263–271 | defc (`definition_conflict`) | suspected | open | — |
| C-SF1-3 | $P_c$ window restated as "nominally 200 kHz" without the home-capture condition | zX:3370; 00:494–501; 00:253 | defc (`definition_conflict`, slip candidate) | suspected | open | — |
| C-DEP1-1 | Support cycle: DI-05 ↔ Phase 5 site check | 00:771; 00:686 | circular_support (`circular_support`) | — | open | — |
| C-DEP1-2 | Support cycle: DI-12 → equivalence test → acceptance evidence → DI-12, as computed by the extractor. Demoted: the cycle depends on treating acceptance observations and acceptance statistics as one node | 00:778; 00:744; 00:612 | circular_support (`circular_support`) | — | unresolved | — |
| C-DEP1-3 | DI-15 is a Ctx 03 item whose closure needs a post-build measurement | 00:781; 00:401; Workflow:63 | gate_inconsistency (DEP-1 step 5) | — | open | — |
| C-DEP1-4 | DI-04 ($\kappa$) is a verification-stage item but needed for the Ctx 02 feasibility basis | 00:550; 00:770; Workflow:61 | gate_inconsistency (DEP-1 step 5) | — | open | — |
| C-TR1-1 | Alias class conflict for `GAIN_SATURATION` / `SAMPLE_LOSS` | zX:704; zV:157; zV:160 | defc (TR-1 class conflict) | suspected | open | same_as A-zX-1 |
| C-TR1-2 | `TEMPLATE_INVALID` clear condition refers to an undefined verification | zV:164; 00:401 | src (`source_issue`) | — | open | same_as A-zV-2 |
| C-UNV1-1 … C-UNV1-12 | See §4.5 | see §4.5 | unverified_reference | — | open | — |

**Phase C counts:** 21 rows (SF-1 3, DEP-1 4, TR-1 2, UNV-1 12); 20 open, 1 unresolved (C-DEP1-2). 2 are `same_as` earlier rows; 19 are new defects.

## 5. Phase D — Assessment based on Phases A, B and C

**Gate outcome: `passed`.** D1–D3 are answered from the register, and the admission test was applied to every action.

### 5.1 Compliance-relevant measurands (D1)

**Are all compliance-relevant measurands explicitly identified, unambiguously defined and specified with appropriate precision?** **No.**
- Workflow:131 requires the PDB to contain a "compliance-relevant measurand set". No binding document states that set (B-X-7).
- 00 records measurand *classes* and their dispositions (00:273–285), with source entries whose read status is partial (00:91–93, A-00-2).
- Of the two admitted outputs, $P_c$ "is not a compliance-relevant measurand" (00:283). The classification of $s_c$ is "OPEN" (00:307).
- The governed quantities (carrier-frequency error, deviation, occupied bandwidth, field strength, out-of-band emission) are named with RSL clauses but defined only in non-binding zX (zX:3424–3432).

**Are definitions, units, measurement conditions, constraints, acceptance criteria and traceability sufficient for compliance assessment?** **No**, and by design: the corpus limits itself to screening (00:231, zV:7). For screening, the two admitted outputs are defined with a unit, estimator and validity contract, with these metrology gaps:

| Metrology check | $P_c$ | $s_c$ |
|---|---|---|
| Reference plane | Stated per calibration record ("a defined receiver reference plane", 00:401). Not a fixed physical point in a binding document; zX:3366 offers two options | n/a (the threshold uses $P_{nf,c}$ at the same plane, 00:567) |
| Measurement conditions | **Omission:** the channel set is undefined (A-00-1) | **Omission:** same channel set (A-00-1) |
| Uncertainty per JCGM 100 (coverage factor) | **Omission:** no coverage factor; $U_{P,c}$ is a worst-case bound (A-00-13); form deferred (DI-11, 00:777) | Carried by the state *Uncertain* and $U_c$ (00:271); no numerical uncertainty required (Workflow:123) |
| Decision rule at a limit | Defined (00:337–348); no limit (DI-10, 00:776), so the state is `NOT_CONFIGURED` | Assignment comparison defined (00:352–362); not a limit |
| Source read status | RSL-11 "No" (00:183); no governing entry (00:283) | RSL-2 "Partly" (00:102); E-03 open (00:193–194) |

### 5.2 Gap analysis (D2)

- **Missing** (an anchored obligation needs a quantity with no binding definition site):
  - the compliance-relevant measurand set (obligation Workflow:131; expected site 00:273; D-X-4 → defect B-X-7);
  - the channel set $\{f_c\}$ that bounds both outputs (obligation Workflow:39, "applicability boundary"; expected site 00:249; D-X-3 → defect A-00-1);
  - the coverage convention of $U_{P,c}$ (obligation Workflow:51, "uncertainty for numerical measurements"; expected site 00:323; D-X-2 → defect A-00-13).
- **Incomplete:** RSL entry fields (A-00-3); register fields (A-00-10); the $D_c$ reporting interval has no register entry (B-X-8); `records_published` (A-00-12); E01 predicates (A-E01-1, A-E01-4); template verification (A-zV-2); frequency-mapping gate (A-zV-1).
- **Inconsistent:** SCN-001, AVL-001 and OCC-001 against verification and exclusion rules (A-00-7, A-00-11, A-00-15); restatements in zX (A-zX-1, C-SF1-1 to 3); E-04 (A-CTX00-1).
- **Duplicated:** E-01 to E-05 at two sites (B-X-1).
- **Insufficiently formalized:** detector acceptance evaluation (A-00-4, A-00-5); deferred-item dependencies (C-DEP1-1 to 4); decision records (A-R0-1, D-X-1).

### 5.3 Methodological foundation (D3)

**Bottom line.** The corpus has a sound governance skeleton: single owners, validity before release, deferred items with closure conditions, a coverage/output split and decision records. These concepts are worth carrying forward. It is **not yet a sufficient foundation** for an SDR design methodology, for four reasons:
- the governing [Workflow] text is not in the corpus (0-Workflow-1);
- the compliance-relevant measurand set is undefined (B-X-7);
- the detector's acceptance evaluation is in-sample and one deferred item supports itself (A-00-4, C-DEP1-1);
- the decision records do not name their deciders (A-R0-1, D-X-1).

Missing capabilities: identification of every baseline by content hash; an independent review path (all evidence so far is self-checked); held-out detector evaluation; JCGM-conformant uncertainty with a stated coverage factor.

### 5.4 Phase D register rows

| Row | Claim | Anchors | Class (native) | Status | Links |
|---|---|---|---|---|---|
| D-X-1 | Recorded decisions name no decider: the Workflow "decision of 2026-12-09" (the PDF is canonical) and the DI-05 stage change "on 2026-12-09". The CTX00 freeze status and the E-01 HOLD are pending statuses, not decisions (narrowed in Verification) | Workflow:3; 00:771 | omit (Auditable item) | open | related_to A-R0-1 |
| D-X-2 | Missing quantity: coverage convention of $U_{P,c}$ | Workflow:51; 00:323 (expected site) | omit (missing measurand) | open | same_as A-00-13 |
| D-X-3 | Missing quantity: channel set | Workflow:39; 00:249 (expected site) | omit (missing measurand) | open | same_as A-00-1 |
| D-X-4 | Missing set: compliance-relevant measurands | Workflow:131; 00:273 (expected site) | omit (missing measurand) | open | same_as B-X-7 |


## 6. Diagnostic findings register

One row per observation. Rows that observe the same defect are grouped under the defect ID, which is the ID of the earliest row. Row fields: ID, phase, documents, claim, anchors, primary class, native label, status, conflict status, defect, links. The full claim text and the narrative are in the phase section of each row.

### 6.1 Counts

| Phase | Rows | Rows by status | New defects | Defects by status |
|---|---|---|---|---|
| 0 | 3 | open 3 | 3 | open 3 |
| A | 45 | excluded 2, open 40, unresolved 3 | 45 | excluded 2, open 40, unresolved 3 |
| B | 12 | open 11, unresolved 1 | 3 | open 2, unresolved 1 |
| C | 21 | open 20, unresolved 1 | 19 | open 18, unresolved 1 |
| D | 4 | open 4 | 1 | open 1 |
| **Total** | **85** | excluded 2, open 78, unresolved 5 | **71** | excluded 2, open 64, unresolved 5 |

A defect's status is `open` if any of its rows is open, otherwise `unresolved` if any is unresolved, otherwise `excluded`. The defects-by-status figures in the total row are computed that way across all rows of each defect.

### 6.2 Rows grouped by defect

| Defect | Row | Phase | Docs | Primary class | Native label | Status | Conflict | Links | Anchors | Claim |
|---|---|---|---|---|---|---|---|---|---|---|
| 0-Workflow-1 | 0-Workflow-1 | 0 | Workflow, 00 | `omission` | missing pointed-to document | open | — | — | Workflow:3; 00:43 | The corpus names its canonical [Workflow], `zz_Workflow.pdf`, but does not contain it. Its own precedence rule makes that absent file govern whenever it … |
| 0-Workflow-2 | 0-Workflow-2 | 0 | Workflow | `omission` | missing pointed-to document | open | — | — | Workflow:3 | The pending-changes list that says which derived-copy edits are not yet in force is named but absent |
| 0-X-1 | 0-X-1 | 0 | E01 | `omission` | missing pointed-to document | open | — | — | E01:11–13 | The E-01 workbook named as the deliverable is absent; the record declares this itself |
| A-00-1 | A-00-1 | A | 00 | `omission` | execution | open | — | — | 00:249 (expected site); 00:439; 00:722; 00:727 | No channel list or grid of $f_c$ is defined, so FRQ-001 inspection (i) and the plan check have no set to check. $N_c=103$ (storage budget only) exceeds the … |
| A-00-1 | B-X-10 | B | 00 | `omission` | broken link | open | — | same_as A-00-1 | 00:249; 00:722 | Trace link from both outputs to their channel set: no definition site |
| A-00-1 | D-X-3 | D | Workflow, 00 | `omission` | missing measurand | open | — | same_as A-00-1 | Workflow:39; 00:249 (expected site) | Missing quantity: channel set |
| A-00-2 | A-00-2 | A | 00 | `source_issue` | execution | open | — | — | 00:91; 00:93 | RSL-1 says numerals up to 6.5.5 were read, yet lists 5.1.3, 5.1.8, 5.1.12, 5.2.3–5.2.5 and 3.53, all below 6.5.5, as "not yet read" |
| A-00-3 | A-00-3 | A | Workflow, 00 | `omission` | execution | open | — | — | 00:84 (expected site); Workflow:139 | RSL entries have six fields, with no slot for the publication locator, reviewer or date that the Ctx 00 closure check requires per entry |
| A-00-4 | A-00-4 | A | 00 | `purpose_departure` | concept | open | — | — | 00:526; 00:593; 00:356–359 | Ground-truth vacant observations are unassigned channels, the same population as the vacant reference set that sets $Z_{n,j}$ and $\hat\sigma_j$. $P_{fa}$ … |
| A-00-5 | A-00-5 | A | 00 | `source_issue` | execution | open | — | — | 00:595–604 | $\mathrm{SNR}_c$ divides the power injected at the sensor's reference plane by the T3 receiver's vacant-channel floor; the unstated assumption is that T3's … |
| A-00-6 | A-00-6 | A | 00 | `traceability_break` | execution | open | — | — | 00:401; 00:644 | Verification must be announced by "a health point with the state verification", but the `health` schema has no state field |
| A-00-7 | A-00-7 | A | 00 | `definition_conflict` | execution | open | suspected | — | 00:401; 00:732 | SCN-001 excludes only watchdog-restart intervals, while periodic verification "interrupts the scan" at least every $T_{\text{ver}}$. A deployment run that … |
| A-00-8 | A-00-8 | A | 00 | `source_issue` | execution | open | — | — | 00:722 | The storage "bound" omits timestamps and tags, and caps strings at 32 B although `validity_flags` values exceed it (e.g. … |
| A-00-9 | A-00-9 | A | 00, zV | `traceability_break` | execution | open | — | — | 00:756; zV:146 | The verification map lists DI-09 and DI-12 for AOVM-2 but omits DI-01, DI-02 and DI-05, which zV makes provisional for three AOVM-2 rows |
| A-00-10 | A-00-10 | A | Workflow, 00 | `traceability_break` | execution | open | — | — | 00:765; 00:776–782; Workflow:59 | The deferred-item register has no "reason it is open" column, and five items cite non-requirements under *Governs* (DI-10, 11, 12, 14, 16) |
| A-00-10 | B-X-11 | B | Workflow, 00 | `traceability_break` | register field | open | — | same_as A-00-10 | 00:765; Workflow:59 | The register lacks a field that Workflow requires |
| A-00-11 | A-00-11 | A | 00 | `definition_conflict` | execution | open | suspected | — | 00:401; 00:738 | Verification "counts as downtime for AVL-001", but AVL-001 is record-based with a three-scan-period look-back, so a short verification produces no downtime |
| A-00-12 | A-00-12 | A | 00 | `omission` | execution | open | — | — | 00:644 (expected site); 00:741 | `records_published`, the reference count of SCL-001, is undefined: per-scan or cumulative, whether it includes `health` points, and its behaviour across … |
| A-00-13 | A-00-13 | A | 00 | `omission` | execution | open | — | — | 00:182; 00:323 (expected site); 00:333; 00:619 | RSL-11 says it governs how the expanded uncertainty of $P_c$ and its coverage factor are expressed, but $U_{P,c}$ is a worst-case bound with no … |
| A-00-13 | B-X-9 | B | 00 | `omission` | broken link | open | — | same_as A-00-13 | 00:182; 00:323 | Trace link from $P_c$ to its uncertainty field: coverage factor absent |
| A-00-13 | D-X-2 | D | Workflow, 00 | `omission` | missing measurand | open | — | same_as A-00-13 | Workflow:51; 00:323 (expected site) | Missing quantity: coverage convention of $U_{P,c}$ |
| A-00-14 | A-00-14 | A | 00 | `traceability_break` | execution | open | — | — | 00:20; 00:40; 00:47; 00:225; 00:771 | The revision label stayed A\* (00:40, 00:47; "a change of revision is recorded there", 00:20) although content dated 2026-12-09 was added after the reviews … |
| A-00-15 | A-00-15 | A | 00, zV | `definition_conflict` | execution | open | suspected | — | 00:591; 00:652; zV:204 | OCC-001 "use all annotated observations", versus the writer rule and zV excluding INVALID/NOT_EVALUABLE or overflow scans from the acceptance statistics, a … |
| A-00-15 | B-X-3 | B | 00, zV | `definition_conflict` | suspected; restatement divergence | open | suspected | same_as A-00-15 | zV:204; 00:591 | zV's restated release rule excludes INVALID/NOT_EVALUABLE outputs from acceptance statistics; the owner says "use all" |
| A-zV-1 | A-zV-1 | A | zV | `traceability_break` | execution | open | — | — | zV:41; zV:152; zV:162 | Gate A4 requires "valid frequency mapping", but A4 maps only to `SPECTRUM_INVALID` (frames, finite PSD). No AOVM-2 flag tests the mapping at run time; … |
| A-zV-2 | A-zV-2 | A | 00, zV | `traceability_break` | execution | open | — | — | zV:164; 00:401 (expected site); 00:506 | `TEMPLATE_INVALID` clears when a template "is activated after verification (`00`)". 00 makes the template part of the calibration record (00:506), and that … |
| A-zV-2 | C-TR1-2 | C | 00, zV | `source_issue` | source_issue | open | — | same_as A-zV-2 | zV:164; 00:401 | `TEMPLATE_INVALID` clear condition refers to an undefined verification |
| A-CTX00-1 | A-CTX00-1 | A | 00, CTX00 | `definition_conflict` | execution | open | suspected | — | CTX00:39; 00:197 | E-04's closure adds "laboratory standards" to the applicability questions; the 00 ledger's E-04 covers RSL-4, 5 and 9 only |
| A-CTX00-1 | B-X-2 | B | 00, CTX00 | `definition_conflict` | suspected; overlap | open | suspected | same_as A-CTX00-1 | CTX00:39; 00:197 | The E-04 definitions diverge between the two sites |
| A-CTX00-2 | A-CTX00-2 | A | CTX00 | `purpose_departure` | unverifiable | unresolved | — | — | CTX00:13; CTX00:61–68 | The findings drawn from web sources (e.g. that Resolution 31/2025 recites 2021–2024 updates) cannot be confirmed without the locators |
| A-E01-1 | A-E01-1 | A | 00, E01 | `omission` | execution | open | — | — | E01:79; E01:81; 00:90; 00:188 | Predicate 3 fixes the chain base → 377 → 581 → 675, and predicate 5 checks only *later* amendments. 406/2026, listed in RSL-1 and unresolved in 00's E-01, … |
| A-E01-2 | A-E01-2 | A | E01 | `traceability_break` | execution | open | — | — | E01:91; E01:101 | `CTX00-FRZ-01` is credited to the CTX00 record, which never contains it (search "FRZ" in CTX00: 0 hits) |
| A-E01-3 | A-E01-3 | A | E01 | `purpose_departure` | unverifiable | unresolved | — | — | E01:13 | Check 5 and findings F01–F06 cannot be confirmed: the workbook is absent |
| A-E01-4 | A-E01-4 | A | E01 | `omission` | execution | open | — | — | E01:4; E01:77 | No predicate establishes that the February baseline PDF is itself the effective consolidated Appendix A; predicate 1 checks only extraction completeness |
| A-Workflow-1 | A-Workflow-1 | A | Workflow | `source_issue` | execution | open | — | — | Workflow:3 | The derived copy contains edits not yet in the PDF, but "if the two differ, the PDF governs", so those edits are not in force by the document's own rule |
| A-Workflow-1 | B-X-12 | B | Workflow | `source_issue` | propagated | open | — | same_as A-Workflow-1 | Workflow:3 | The derived-copy precedence affects every Workflow → member edge |
| A-Workflow-2 | A-Workflow-2 | A | Workflow | `purpose_departure` | unverifiable | excluded | — | excluded (figure scope restriction) | Workflow:85 | Gate placement, connector A and R0–R3 re-entry appear only in figures |
| A-Workflow-3 | A-Workflow-3 | A | Workflow, 00 | `source_issue` | execution | open | — | — | Workflow:135; 00:277; 00:280 | The "excluded" and "outside the system boundary" rules overlap with no precedence. 00 records carrier-frequency error as Excluded and field strength as … |
| A-Workflow-4 | A-Workflow-4 | A | Workflow | `purpose_departure` | unverifiable | unresolved | — | — | Workflow:125; Workflow:3 | The change note says the all-measurands obligation was replaced "(its text is not retained in this document)". Whether the governing PDF still holds it … |
| A-R0-1 | A-R0-1 | A | Workflow, R0 | `omission` | execution | open | — | — | R0:5; R0:6; Workflow:187 | The decider is not named and the evidence (transcript) is not held, against the records obligation |
| A-R0-2 | A-R0-2 | A | Workflow, R0 | `definition_conflict` | execution | open | suspected | — | R0:7; R0:21–26; Workflow:85; Workflow:87 | Labelled R0, but no Ctx 00 artifact is approved and no downstream invalidation or confirmation is recorded, as R0 requires |
| A-RGC-1 | A-RGC-1 | A | RGC | `source_issue` | execution | open | — | — | RGC:7; RGC:43; RGC:51 | The exact-text comparison and the governance fallback rely on originals that are "not held in this set" and were never identified |
| A-RGC-2 | A-RGC-2 | A | RGC | `source_issue` | execution | open | — | — | RGC:5; RGC:40–47 | The status note withdraws "the LaTeX checks" without naming which bullets, so whether "AOVM-2 unchanged" applies to the Markdown set is undetermined |
| A-zX-1 | A-zX-1 | A | zV, zX | `definition_conflict` | execution | open | suspected | — | zX:704; zX:684–702; zV:157; zV:160 | "The flags of this pipeline are informational there", although its own list contains `GAIN_SATURATION` and `SAMPLE_LOSS`, which zV makes aliases of the … |
| A-zX-1 | B-X-6 | B | zV, zX | `definition_conflict` | suspected; fence violation | open | suspected | same_as A-zX-1 | zX:704; zV:157; zV:160 | zX assigns the informational class to aliases of INVALIDATING flags |
| A-zX-1 | C-TR1-1 | C | zV, zX | `definition_conflict` | TR-1 class conflict | open | suspected | same_as A-zX-1 | zX:704; zV:157; zV:160 | Alias class conflict for `GAIN_SATURATION` / `SAMPLE_LOSS` |
| A-zX-2 | A-zX-2 | A | zX | `authority` | execution | open | — | — | zX:5; zX:176; zX:3610 | The scope fence says the document "binds nothing" (so those sections bind nothing), but its classification covers "Parts II to V", and the H1 sections at … |
| A-zX-2 | B-X-5 | B | zX | `authority` | fence structure | open | — | same_as A-zX-2 | zX:5; zX:176; zX:3610 | The scope fence does not reach the sibling H1 sections |
| A-zX-3 | A-zX-3 | A | zX | `authority` | execution | open | — | — | zX:5; zX:3328; zX:3366 | A document that "binds nothing" states a "mandatory calibration contract" for the admitted outputs and requires Tier 1 for $P_c$, while calling Tier 1 optional |
| A-zX-3 | B-X-4 | B | zX | `authority` | violation | open | — | same_as A-zX-3 | zX:3328; zX:3366; zX:5 | A non-binding document imposes obligations on the admitted outputs |
| A-zX-4 | A-zX-4 | A | zX | `definition_conflict` | execution | open | suspected | — | zX:3006; zX:2982; zX:3025; zX:3058 | The baseline eligibility ceiling (Screening for carrier-frequency error) contradicts Table 3 (Screening → Compliance) and Table 2 ("sole path to … |
| A-zX-5 | A-zX-5 | A | Workflow, 00, zX | `purpose_departure` | concept | open | — | — | zX:2988; zX:3228; zX:3236; 00:283; 00:307–308; Workflow:51 | The future framework applies COMPLIANT/NON_COMPLIANT labels to occupancy against a "policy-defined" threshold and to $P_c$, for which 00 records no … |
| A-zX-6 | A-zX-6 | A | 00, zX | `definition_conflict` | execution | open | suspected | — | zX:2986; zX:3616; 00:281 | "Unsupported" for adjacent-channel emission rests on an illustrative 70 dB figure; RSL-1 gives 25 dB and 35 dB near-offset limits |
| A-zX-7 | A-zX-7 | A | zX | `source_issue` | execution | open | — | — | zX:1820 | No verification state is defined before the first completed verification ($t_{\text{last\_verify}}$ does not exist) |
| A-zX-8 | A-zX-8 | A | zX | `source_issue` | execution | open | — | — | zX:2714 | The primary-reason order for other measurands covers 4 of 12 flags. This is the sentence before EL-31, so it is not excluded |
| A-zX-9 | A-zX-9 | A | zX | `source_issue` | execution | open | — | — | zX:2125 | I/Q-residual reuse requires traceability "to the current MCC", which exists only in the future framework |
| A-zX-10 | A-zX-10 | A | zX | `purpose_departure` | unverifiable | excluded | — | excluded (EL-01, EL-02) | zX:7; zX:53 | The notebook's behaviour and the pipeline figure are unverified |
| A-zX-11 | A-zX-11 | A | zX | `definition_conflict` | execution | open | suspected | — | zX:2948; zX:2972; zX:3026; zX:3282 | MCC loss gives Screening-Grade (zX:2972, zX:3282) versus Conditional (zX:2948, zX:3026) |
| A-zX-12 | A-zX-12 | A | zX | `source_issue` | execution | open | — | — | zX:3815; zX:2896–2906; zX:3210 | The downgrade when "$U$ exceeds the guard-band width" has no separate width to compare with: in GB-01 and the Conservative Guard-Band Rule the guard band is … |
| A-zX-13 | A-zX-13 | A | zX | `purpose_departure` | concept | open | — | — | zX:2972; zX:3332 | MCC early renewal is mandatory on every Tier 2 calibration, and Tier 2 is the routine periodic verification |
| A-zX-14 | A-zX-14 | A | 00, zX | `definition_conflict` | execution | open | suspected | — | zX:2983; 00:384; 00:401 | Gain quantization (±2–8 dB) is named as the power-accuracy limit, despite per-gain-state $C_{\text{cal}}$ in 00 |
| B-X-1 | B-X-1 | B | Workflow, 00, CTX00 | `authority` | overlap | open | — | related_to A-CTX00-1 | Workflow:235; 00:185–200; CTX00:10–45 | E-01 to E-05 are defined at two sites, and Workflow names both, so no single owner defines the items |
| B-X-7 | B-X-7 | B | Workflow, 00 | `omission` | coverage gap | open | — | — | Workflow:131; 00:273 (expected site); 00:307 | Workflow requires a "compliance-relevant measurand set" in the PDB; no binding document defines that set. 00 classifies measurand classes (Table 1.4) and … |
| B-X-7 | D-X-4 | D | Workflow, 00 | `omission` | missing measurand | open | — | same_as B-X-7 | Workflow:131; 00:273 (expected site) | Missing set: compliance-relevant measurands |
| B-X-8 | B-X-8 | B | 00 | `traceability_break` | open parameter without entry | unresolved | — | — | 00:263; 00:765 (expected site) | The reporting interval of $D_c$ is declared but given no value and no register entry. Whether it is an "open item" in the sense of 00:763 is a reading, not … |
| C-SF1-1 | C-SF1-1 | C | 00, zX | `definition_conflict` | definition_conflict | open | suspected | related_to A-zX-3 | zX:3328; 00:401 | The restated calibration contract drops owner preconditions |
| C-SF1-2 | C-SF1-2 | C | 00, zX | `definition_conflict` | definition_conflict | open | suspected | — | zX:3432; 00:263–271 | $D_c$ restated with other estimation methods |
| C-SF1-3 | C-SF1-3 | C | 00, zX | `definition_conflict` | definition_conflict, slip candidate | open | suspected | — | zX:3370; 00:494–501; 00:253 | $P_c$ window restated as "nominally 200 kHz" without the home-capture condition |
| C-DEP1-1 | C-DEP1-1 | C | 00 | `circular_support` | circular_support | open | — | — | 00:771; 00:686 | Support cycle: DI-05 ↔ Phase 5 site check |
| C-DEP1-2 | C-DEP1-2 | C | 00 | `circular_support` | circular_support | unresolved | — | — | 00:778; 00:744; 00:612 | Support cycle: DI-12 → equivalence test → acceptance evidence → DI-12, as computed by the extractor. Demoted: the cycle depends on treating acceptance … |
| C-DEP1-3 | C-DEP1-3 | C | Workflow, 00 | `gate_inconsistency` | DEP-1 step 5 | open | — | — | 00:781; 00:401; Workflow:63 | DI-15 is a Ctx 03 item whose closure needs a post-build measurement |
| C-DEP1-4 | C-DEP1-4 | C | Workflow, 00 | `gate_inconsistency` | DEP-1 step 5 | open | — | — | 00:550; 00:770; Workflow:61 | DI-04 ($\kappa$) is a verification-stage item but needed for the Ctx 02 feasibility basis |
| C-UNV1-1 | C-UNV1-1 | C | 00 | `unverified_reference` | unverified_implementation_reference | open | — | — | 00:579 | "GNU Radio RDS blocks or the `redsea` CLI" (explicit_span) |
| C-UNV1-2 | C-UNV1-2 | C | 00 | `unverified_reference` | unverified_implementation_reference | open | — | — | 00:652 | Claim that the ZMQ PUB socket "discards messages without notice when a subscriber falls behind" (explicit_span) |
| C-UNV1-3 | C-UNV1-3 | C | 00 | `unverified_reference` | unverified_implementation_reference | open | — | — | 00:470 | `hackrf_info`, `hackrf_transfer` smoke test (explicit_span) |
| C-UNV1-4 | C-UNV1-4 | C | 00 | `unverified_reference` | unverified_implementation_reference | open | — | — | 00:722 | `docker-compose` stack "flowgraph + writer + telegraf + (node exporter)" (explicit_span) |
| C-UNV1-5 | C-UNV1-5 | C | 00 | `unverified_reference` | unverified_implementation_reference | open | — | — | 00:792 | Watchdog "systemd Restart=always" (explicit_span) |
| C-UNV1-6 | C-UNV1-6 | C | 00 | `unverified_reference` | unverified_implementation_reference | open | — | — | 00:716 | NTP (Chrony) "keeping nodes within tens of ms" (explicit_span) |
| C-UNV1-7 | C-UNV1-7 | C | zX | `unverified_reference` | possible_notebook_reference | open | — | — | zX:2001 | "The configuration validator additionally requires …" (explicit_span) |
| C-UNV1-8 | C-UNV1-8 | C | zX | `unverified_reference` | possible_notebook_reference | open | — | — | zX:2011–2019 | Receive-control API names `amp_enable`, `if_gain_db`, `baseband_gain_db`, legacy `lna_gain_db` (explicit_span) |
| C-UNV1-9 | C-UNV1-9 | C | zX | `unverified_reference` | possible_notebook_reference | open | — | — | zX:2037–2043 | Capture sequence "sample-rate → frequency → gain chain", warm-up of 131,072 samples (explicit_span) |
| C-UNV1-10 | C-UNV1-10 | C | zX | `unverified_reference` | possible_notebook_reference | open | — | — | zX:2092 | "`IQCalibration` object" (explicit_span) |
| C-UNV1-11 | C-UNV1-11 | C | zX | `unverified_reference` | possible_notebook_reference | open | — | — | zX:2531 | "supplied through `FrequencyCalibration`" (explicit_span) |
| C-UNV1-12 | C-UNV1-12 | C | zX | `unverified_reference` | possible_notebook_reference | open | — | — | zX:3618 | "A 6 dB headroom target may be used as a reference implementation" (explicit_span) |
| D-X-1 | D-X-1 | D | Workflow, 00 | `omission` | Auditable item | open | — | related_to A-R0-1 | Workflow:3; 00:771 | Recorded decisions name no decider: the Workflow "decision of 2026-12-09" (the PDF is canonical) and the DI-05 stage change "on 2026-12-09". The CTX00 … |

## 7. Gap Remediation

These are proposals in this report only; the corpus is not edited. **Admission test notation:** Q1 = new? Q2 = changed? Q3 = compliance? Q4 = within scope? The first `yes` decides. A `no` is anchored to the binding site that shows it. Actions that only close a register entry by its own stated closure condition start at Q3. **Gate order:** Ctx 00 → Ctx 01 → Ctx 02 → Ctx 03 → verification.

| Act | Gap | Defect IDs | Affected docs | Owner | Gate / connector | Artifact | Evidence needed | Type | Admission test |
|---|---|---|---|---|---|---|---|---|---|
| G-01 | Canonical [Workflow] absent; derived-copy edits not in force; replaced obligation possibly still governing | 0-Workflow-1, 0-Workflow-2, A-Workflow-1, A-Workflow-4 | Workflow | Workflow | Ctx 00 (R0) | `zz_Workflow.pdf` and the pending-changes list | the canonical PDF, a diff against the derived copy | **escalate** | Q1 no (no new quantity); Q2 **yes**: carrying edits into the governing text changes anchored obligations (Workflow:125) |
| G-02 | Compliance-relevant measurand set undefined | B-X-7 | 00, Workflow | 00 (RSL owner, Workflow:139) | Ctx 00 freeze | PDB (00 Table 1.4) | E-02 clause review | **escalate** | Q1 **yes**: the set has no binding definition site (00:273, expected site) |
| G-03 | Channel set undefined; $N_c$=103 | A-00-1 | 00 | 00 | Ctx 00 → Ctx 01 (applicability boundary, Workflow:39) | 00 Phase 0 measurand definition | effective Appendix A (E-01) and the channel plan | **escalate** | Q1 **yes**: the channel list has no binding definition site (00:249) |
| G-04 | RSL-1 read status self-contradictory | A-00-2 | 00 | 00 | Ctx 00 (E-02) | RSL-1 entry | a person comparing clauses with the published text | **revise** | Closes ledger item E-02 by its stated condition ("Compare every retained technical clause … with the published text", 00:191). Starts at Q3: **no** (no limit comparison results; 00:348). Q4 **yes** (a) |
| G-05 | RSL entry fields lack locator, reviewer and date | A-00-3 | 00 | 00 | Ctx 00 | RSL structure | locators and review trail | **revise** | Q1 no (fields fixed at Workflow:139); Q2 no (no measurand definition altered, 00:84); Q3 no (00:348); Q4 **yes** (b) Workflow:139 |
| G-06 | E-01 to E-05 defined at two sites; E-04 diverges | B-X-1, A-CTX00-1 | 00, CTX00, Workflow | undetermined (Workflow:235 names both) | Ctx 00 | E ledger | a project-authority ownership decision | **escalate** | Q1 no; Q2 no; Q3 no; Q4 **no**: no single owner can be anchored (fail-closed), so Q5 → escalate |
| G-07 | E01 protocol skips intermediate amendments and the baseline's legal status | A-E01-1, A-E01-4 | E01 | 00 E-01 (00:187–188) | Ctx 00 | E01 predicates | the full amendment ledger | **escalate** | Q2 **yes**: adds acceptance criteria for E-01 closure |
| G-08 | `CTX00-FRZ-01` defined nowhere | A-E01-2 | E01, CTX00 | CTX00 | Ctx 00 | label | — | **revise** | Q1 no (the freeze decision exists as "Ctx 00 freeze", CTX00:6); Q2 no; Q3 no; Q4 **yes** (c) label correction to an existing item |
| G-09 | E-01 workbook absent; findings unreproduced | 0-X-1, A-E01-3 | E01 | 00 E-01 | Ctx 00 | E-01 evidence | the rebuilt extracts (E01:73) | **revise** | Closes E-01 work by its stated condition (00:188, E01:73). Q3 no; Q4 **yes** (a) |
| G-10 | R0-REG-01 decider and evidence not recorded | A-R0-1 | R0 | Workflow (records obligation) | Ctx 00 | decision record | the named authority and the retained instruction | **revise** | Q1 no; Q2 no (decision content unchanged, R0:13); Q3 no; Q4 **yes** (b) Workflow:187 fixes the records obligation |
| G-11 | R0 label without R0 consequences | A-R0-2 | R0, Workflow | Workflow | R0 | decision record / invalidation record | a reviewer's invalidation or confirmation record | **escalate** | Q4 **no**: whether this is an R0 routing is not fixed by any anchor (Workflow:85–87 presume an approved artifact), so Q5 |
| G-12 | Decisions without named deciders | D-X-1 | Workflow, 00 | Workflow | Ctx 00 | decision records | decider identities | **revise** | Q1 no; Q2 no; Q3 no; Q4 **yes** (b) Workflow:187 |
| G-13 | Revision label unchanged after edits | A-00-14 | 00 | 00 | Ctx 00 | Table 1.2 | content hashes | **revise** | Q4 **yes** (c), label correction; 00:20 fixes that "a change of revision is recorded there" |
| G-14 | Change-log invariants unverifiable | A-RGC-1, A-RGC-2 | RGC | RGC | Ctx 00 | change record | — (the originals are lost) | **revise** | Q1–Q3 no; Q4 **yes** (c), relabel the claims' scope (RGC:5 already withdraws "the LaTeX checks") |
| G-15 | Disposition rules overlap | A-Workflow-3 | Workflow, 00 | Workflow | Ctx 00 (R0) | Workflow:135 | — | **escalate** | Q1 **yes**: a precedence rule is a new obligation with no binding site |
| G-16 | Coverage convention of $U_{P,c}$ | A-00-13 | 00 | 00 | Ctx 02 (DI-11) | output package | the uncertainty evaluation | **escalate** | Q1 **yes**: the coverage-factor field has no binding definition site (00:323) |
| G-17 | Register lacks "reason open" and requirement IDs | A-00-10 | 00 | 00 | Ctx 01/02 | Table 1.11 | — | **revise** | Q1 no; Q2 no; Q3 no; Q4 **yes** (b) Workflow:59 |
| G-18 | $D_c$ reporting interval without a register entry | B-X-8 | 00 | 00 | Ctx 02 | Table 1.11 | — | **revise** | Q1 no (the interval is defined as a declared parameter at 00:263); Q2 no; Q3 no; Q4 **yes** (b) Workflow:59 |
| G-19 | Verification map omits DI-01, 02, 05 for AOVM-2 | A-00-9 | 00 | 00 | Ctx 03 | Table 1.10 | — | **revise** | Q4 **yes** (b) zV:146 fixes the dependency |
| G-20 | `health` lacks the verification state field | A-00-6 | 00 | 00 | Ctx 03 | Table 1.9 | — | **revise** | Q1 no (the state is required at 00:401); Q2 no; Q3 no; Q4 **yes** (b) 00:401 |
| G-21 | `records_published` undefined | A-00-12 | 00 | 00 | Ctx 03 | Table 1.9 / SCL-001 | — | **escalate** | Q1 **yes**: the count semantics have no definition site (00:644) |
| G-22 | SCN-001 / AVL-001 vs verification interruptions | A-00-7, A-00-11 | 00 | 00 | Ctx 01 (R1) | SCN-001, AVL-001 | — | **escalate** | Q2 **yes**: alters acceptance criteria (00:732, 00:738) |
| G-23 | OCC-001 evidence inclusion; in-sample $P_{fa}$; SNR reference | A-00-15, A-00-4, A-00-5 | 00, zV | 00 | Ctx 01 (R1) | OCC-001 procedure | a held-out validation design | **escalate** | Q2 **yes**: alters acceptance conditions (00:591–614) |
| G-24 | Storage bound | A-00-8 | 00 | 00 | verification (DI-14) | storage budget | measured growth of the 72 h run | **revise** | Closes DI-14 by its stated condition (00:780). Q3 no; Q4 **yes** (a) |
| G-25 | Gate A4 frequency mapping; template verification | A-zV-1, A-zV-2 | zV, 00 | zV | Ctx 02 | AOVM-2 revision | MAP-001 data; template drift data | **escalate** | Q1 **yes**: a new flag or criterion, with no binding site |
| G-26 | Deferred-item cycles and stage contradictions | C-DEP1-1, C-DEP1-2, C-DEP1-3, C-DEP1-4 | 00, Workflow | 00 / Workflow | Ctx 02 → 03 | Table 1.11 | — | **escalate** | Q4 **no**: re-staging or re-conditioning an item is not (a)–(c), so Q5 |
| G-27 | zX restatements diverge from owners (flags, $D_c$, $P_c$ window, calibration contract) | A-zX-1, C-SF1-1, C-SF1-2, C-SF1-3 | zX | 00, zV | none (non-binding) | zX restatements | — | **revise** | Q1 no (the symbols are defined at zV:157, 160, 00:263–271, 00:494–501, 00:401); Q2 no (owner definitions unchanged); Q3 no; Q4 **yes** (b) |
| G-28 | zX fence scope and unowned "mandatory" text | A-zX-2, A-zX-3 | zX | 00 (00:42) | none | zX fence | — | **revise** | Q1–Q3 no; Q4 **yes** (b) 00:42 ("binds nothing") |
| G-29 | Future-framework inconsistencies and concept errors in zX | A-zX-4 to A-zX-9, A-zX-11 to A-zX-14 | zX | none binding | a future scope decision (Authoritative Project Boundary, 00:233) | zX Part III | — | **escalate** | Q1 **yes**: the elements (MCC, capability classes, verification states) have only zX sites |
| G-30 | Unrecorded tool sources and versions | C-UNV1-1 to C-UNV1-12 | 00, zX | Workflow (Ctx 03 condition 2) | Ctx 03 | BVS configuration | versions, notebook identity | **revise** | Q1 no; Q2 no; Q3 no; Q4 **yes** (b) Workflow:73 requires the versions to be identified |

**Constraint check.**
- **Count:** 30 actions; **16 `revise`, 14 `escalate`**.
- Every `revise` action reached Q4 with `yes`, and either answered Q1–Q3 `no` with anchors or started at Q3 under the register-closure rule (G-04, G-09, G-24).
- The `escalate` actions and the question that decided each:
  - Q1: G-02, G-03, G-15, G-16, G-21, G-25, G-29.
  - Q2: G-01, G-07, G-22, G-23.
  - Q5 (Q4 `no`): G-06, G-11, G-26.
- No decision is presumed.

## 8. Overall Verdict

**Audit status: `complete-degraded`** (Phases 0, A and B `degraded`; C and D `passed`).

**Readiness rubric.** The rules applied are those of D2b_SKILL (procedure, not corpus evidence): the intrinsic-rating table, rows 1–7; the cumulative cap; and the rating-to-answer mapping "met → yes; substantially → conditional; partial or not yet → no". Items and states (as corrected in Verification, §12):
- **Defined** (16 items):
  - *satisfied*: $B_c$, $C_{\text{cal}}$;
  - *failed*: $P_c$ (A-00-1), $s_c$ (A-00-1), $V_{\min}$ (C-DEP1-1, circular; kept under the skill's fail-closed cycle rule, alternative reading stated in §4.3);
  - *deferred* (stage not yet due at the current stage Ctx 00): `HEADROOM_LOW` 6 dB (DI-12), $U_{P,c}$ form (DI-11), $P_{\text{req},c}$ (DI-07), $\kappa$/$\Delta_{\text{det}}$ (DI-04), $\sigma_{\min}$ (DI-03), $W_{\text{DC}}$ (DI-01), $\Delta_{\text{img}}$ (DI-02), $\epsilon_C$ (DI-15), $T_{\text{ver}}$ (DI-09), limit $T$ (DI-10), the ±3 dB target (DI-08).
- **Decidable** (14 rules):
  - *satisfied*: zV precedence;
  - *failed*: power/occupancy validity release (A-zV-2), OCC-001 acceptance (A-00-15), SCL-001 (A-00-12), SCN-001 (A-00-7), AVL-001 (A-00-11);
  - *deferred*: OCC-002 release (DI-07), power comparison (DI-10), occupancy comparison (E-03), the CAL_INVALID criterion (DI-09), OCC-002 inspection (DI-07), PWR-001 (DI-08/09), MAP-001 (DI-13), AOVM-2 verification (DI-01, 02, 05, 12).
- **Executable** (6 gates):
  - *failed*: Ctx 00 freeze (B-X-7, 0-Workflow-1), acceptance (C-DEP1-1), the R0–R3 connectors (A-R0-2);
  - *deferred*: Ctx 01→02 (E-01 to E-05), Ctx 02→03 (Ctx 02 items), Ctx 03→build (Ctx 03 items).
- **Auditable** (4 recorded decisions):
  - *failed*: R0-REG-01 (A-R0-1), canonical-PDF decision (D-X-1, A-Workflow-1), DI-05 re-staging (D-X-1, A-00-14), RGC revision record (A-RGC-1).
  - The CTX00 freeze status and the E-01 HOLD are pending statuses, not decisions, and are not items.

| Level | M / k | Intrinsic (first matching row) | Rating (cumulative cap) |
|---|---|---|---|
| Defined | 16 / 16 | partial (row 3: some failed, some satisfied) | **partial / partial** |
| Decidable | 14 / 14 | partial (row 3) | **partial / partial** |
| Executable | 6 / 6 | not yet (row 2: failed, none satisfied) | **not yet / not yet** |
| Auditable | 4 / 4 | not yet (row 2) | **not yet / not yet** |

**Readiness:** none (no level rated `met`). The last level rated at least `substantially`: none.

**Verdict questions** (a rating of partial or not yet maps to `no`, per the skill's mapping).
- **Theoretically grounded? No.** Defined is rated partial: A-00-1, C-DEP1-1.
- **Technically viable for its purpose? No.** Decidable is rated partial: A-zV-2, A-00-15, A-00-12, A-00-7, A-00-11.
- **Feasible to implement? No.** Executable is rated not yet: B-X-7, 0-Workflow-1, C-DEP1-1, A-R0-2.
- **Methodologically consistent? No.**
  - Open `definition_conflict` between binding documents: A-00-15 (00 ↔ zV; `suspected`; a harmonizing reading, that flag-based exclusion is not selection "after detector outcomes are known", is recorded in §12).
  - Open `circular_support` within 00: C-DEP1-1.
  - Every producing check (B.1, B.2, SF-1, TR-1, DEP-1) ran.
  - Divergences confined to zX (A-zX-1, C-SF1-1 to 3) are cited but do not decide.

**Overall Verdict.** The audit is complete-degraded. Readiness is *none*. Defined and Decidable are rated partial; Executable and Auditable are rated not yet. The answers are **no** to all four questions: theoretically grounded, technically viable, feasible to implement, methodologically consistent. Each rests on the defect IDs cited above. Under the skill's mapping, "no" stands for both *partial* and *not yet*. The headline ratings rest on A-00-1, B-X-7, 0-Workflow-1 and A-R0-1, which survived the blind review unchanged.

## 9. Remediation roadmap and skill-architecture recommendations

These are proposals in this report only; nothing is applied to the corpus.

### 9.1 Roadmap for structural blockers and gaps (gate order)

1. **Ctx 00 (before the freeze).**
   - G-01: obtain the canonical `zz_Workflow.pdf` and the pending-changes list, then decide which text governs. This settles the gDissect_ *Undetermined* verdict and NA-1/NA-2.
   - G-02, G-03: escalate the compliance-relevant measurand set and the channel set.
   - G-06: decide the single owner of E-01 to E-05.
   - G-04, G-05, G-07, G-08, G-09: close the E-ledger work by its own conditions, add the RSL fields, extend the E01 protocol, fix labels, rebuild the workbook.
   - G-10, G-11, G-12: name deciders and settle the R0 status of R0-REG-01.
   - G-13, G-14: revision labels and change-log scope.
   - G-15: escalate a precedence rule for the disposition classes.
2. **Ctx 01 (R1).** G-22 and G-23: escalate the acceptance-criterion changes for SCN-001, AVL-001 and OCC-001 (held-out $P_{fa}$, SNR reference, inclusion rule).
3. **Ctx 02.** G-16 ($U_{P,c}$ coverage convention); G-17 and G-18 (register fields and the missing entry); G-25 (gate A4 mapping, template verification); G-26 (break the DI-05 support cycle; re-examine the DI-12 dependency, which is now `unresolved`; re-stage DI-04 and DI-15).
4. **Ctx 03.** G-19, G-20, G-21 (verification map, `health` state field, `records_published`); G-30 (record tool versions in the BVS configuration).
5. **Verification.** G-24: replace the storage bound with the measured growth (DI-14).
6. **Non-binding zX (any time).** G-27 and G-28: re-point the restatements to their owners. G-29: escalate the future-framework inconsistencies when that scope is proposed.

### 9.2 Skill-architecture recommendations (only for skills whose definitions were supplied)

- **`Navaja_`.**
  - Add a fourth input kind, a normative or record document, with its own trip definition. This run needed the document mode defined by the auditing skill, and Navaja_'s self-dissection flagged the same gap.
  - Bound the depth and medium of "every file it references".
  - Give every issue a `file:line` anchor field, so callers do not have to re-anchor issues.
- **`gDissect_`.**
  - Require `file:line` in interface-block quotes; the skill currently asks for quotes only, so each one had to be re-anchored here.
  - State how a "trigger collision" maps onto non-skill members.
  - Make the independence downgrade of sequential dissection an explicit field of part 0.
- **`technical-concept-extractor`.**
  - Provide a declared-scope inventory mode. A targeted audit is always PARTIAL with every out-of-scope line unresolved (1,026 items here), which hides scoped completeness.
  - Report the boundary heuristic separately for table rows and long single-line paragraphs (19 of 32 anchors failed it here).
  - The validator imports its sibling modules, so it fails under `python -I`. Document the invocation.
- **`auditing-sdr-measurands` (D2b).**
  - Add row-scope names for evidence-layer files.
  - Reconcile "`filled` (exactly one file)" with an evidence-layer role that expects four files.
  - Define how the Executable level treats gates that are not yet due and have no register entry.
  - Define what counts as an Auditable "recorded decision".
  - Say whether D2's "missing measurand" covers uncertainty parameters (here the coverage convention of $U_{P,c}$ was treated as a missing quantity).
  - Map the extractor's `suspected` conflict status onto `confirmed`/`suspected` explicitly.

## 10. Phase log and Summary of the Evolution

| Phase | Source evidence | Decision | Resulting insight |
|---|---|---|---|
| 0 | All roles mapped from content; zX:7 equates the reference implementation with the notebook | `degraded`: three pointed-to inputs absent (NA-1 to NA-3) | The governing text of the lifecycle is not in the corpus. Every Workflow anchor is provisional |
| A | Full reading of eight files; Navaja_ in document mode | 45 rows; A-zX-1 narrowed because of EL-30 | Most defects sit inside 00 (15) and zX (14); 3 are concept errors (A-00-4, A-zX-5, A-zX-13) |
| B | gDissect_ document-group mode; direct authority, fence and trace checks | `degraded`; verdict *Undetermined* | The decomposition is sound. The backbone depends on the absent PDF |
| C | Extractor run (PARTIAL); SF-1, DEP-1, TR-1, UNV-1 | `passed`; 21 rows | One support cycle among deferred items (a second, computed by the extractor, demoted in Verification); three precondition leaks in zX; one alias class conflict |
| D | Register, admission test, rubric | `passed`; 30 actions (16 revise, 14 escalate); readiness none | Every verdict question is answered *no* on cited defects |

**Summary of the Evolution.**
- **Earlier passes.** Navaja_ was run twice before this audit on byte-identical files. Pass 1 found 27 confirmed issues and 4 unverifiable ones; pass 2 rechecked all of them and added 13 confirmed and 1 unverifiable (40 + 5).
- **Phase A of this audit** re-anchored those 45 findings as register rows. The two excluded rows rest on figure content and the notebook. One claim was narrowed, because part of it rested on an excluded notebook passage.
- **Beyond the Navaja_ passes,** the audit added 26 defects:
  - 3 from the Phase 0 pointer findings;
  - 3 group-level from Phase B: the E-item ownership overlap, the missing compliance-relevant measurand set and the unregistered $D_c$ interval;
  - 19 from Phase C: three zX precondition leaks, two support-cycle rows (one later demoted to `unresolved`), two stage contradictions, twelve unverified implementation references;
  - 1 from Phase D: decisions without named deciders.
- **Total:** 85 rows and 71 defects (64 open, 5 unresolved, 2 excluded).
- **The blind review** narrowed eight claims and demoted two rows. No row was deleted (§12).
- **The verdict evolved** from "issues per document" to a computed readiness of *none*. It hinges on one absent input, the canonical Workflow PDF.

## 11. Limits of the audit

- **Single agent.** All phases were run by one agent. The gDissect_ member dissections are not independent (independence downgrade). The blind review in Verification step 4 (one subagent that did not write the report) is the only independent check, and it covered 38 of 85 rows plus §8 (see §12).
- **Absent inputs:** `zz_Workflow.pdf`, the pending-changes list and the E-01 workbook (NA-1 to NA-3). Every [Workflow] anchor is an anchor into the derived copy.
- **Excluded material:** figures and their captions (13 lines); 32 notebook passages; external test signals.
- **Unverified external sources.** Web locators were not fetched. Statements about the published regulations are the corpus's own and are not confirmed here.
- **Extractor.** The run is scoped and PARTIAL. All propositions are V0, with no independent provenance, support or semantic review. Anchor boundaries were checked only heuristically.
- **Calculations.** Arithmetic was re-run in code (Verification step 2). Statistical claims about detector behaviour (A-00-4, A-00-5) are reasoned from the text, not simulated.

## 12. Verification before completion

1. **Anchors re-opened.** A script resolved all 191 cited anchors against the manifest files: 191 resolve, 0 are empty or out of range. Every anchor of every `definition_conflict` row was printed and read against its claim; at least one per document was checked, and all eight documents are covered. Three anchors were corrected: zX:2896–2906 and zX:3210 added to A-zX-12; 00:793 added to A-zV-1.
2. **Arithmetic re-run in code** (`arith.py`):
   - at most 102 contiguous 200 kHz allocations fit inside 87.5–108 MHz;
   - storage record 546 B (474 B without limit fields), 0.972 GB per day, 6.8 GB per 7 days;
   - `channel_power` has 25 fields;
   - `HEADROOM_LOW,VACANT_SET_INSUFFICIENT` is 36 characters;
   - $c_K(0.10)$ for $K=16$ is 0.1649 (−7.83 dB);
   - zX worked example: $u_c$ = 550.2 Hz, bin width 244.14 Hz.
3. **Counts reconciled** with the counting rule. Rows 85 (open 78, unresolved 5, excluded 2); defects 71 (open 64, unresolved 5, excluded 2); actions 30 (16 revise, 14 escalate). No row was deleted or merged.
4. **Independent review.** One subagent that did not write the report reviewed it blind against the corpus. It checked 38 rows, §8 and the arithmetic, and found 6 overstated items and 8 notes, with nothing refuted outright. Dispositions:
   - **Rejected:** that the rubric rows and the rating-to-answer mapping are absent from the skill. They are in D2b_SKILL (the intrinsic table, the cumulative cap, and "partial or not yet → no"). §8 now cites them.
   - **Accepted:**
     - SCN-001 and AVL-001 cannot be *satisfied* for decidability while their conflicts are open; they are now *failed* (A-00-7, A-00-11).
     - C-DEP1-2 demoted to `unresolved`: the cycle depends on one node standing for both observations and statistics.
     - B-X-8 demoted to `unresolved`: "declared" is not stated to be open.
     - D-X-1 narrowed to two decisions; the CTX00 freeze status and the E-01 HOLD are statuses, not decisions. Auditable now has 4 items.
     - Claims narrowed: A-00-1 (containment reading), A-00-7 (interruption duration not stated), A-zV-1 (MAP-001 tests the mapping at verification only), A-zV-2 (no template-specific criterion), A-zX-2 (binding status is settled; only the classification is open), A-zX-12 (anchors added), C-DEP1-3 (marked as inference), C-DEP1-4 (narrowed to $\kappa$).
   - **Kept under a skill rule:**
     - C-DEP1-1 stays a cycle. The skill says to keep a cycle that an alternative reading could break, and to state that reading (§4.3).
     - A-00-15 stays an open `suspected` conflict. The reviewer's harmonizing reading (flag-based exclusion is not outcome-based selection) is recorded, and keeping two readings is what `suspected` denotes.
   - **Effect on the verdict:** none on the ratings or answers. The citations behind them changed as listed in §8.
5. **Limits:** see §11.

### Errata (changes to what was posted on screen)

| Phase | Posted | Correction |
|---|---|---|
| A | `A-00-1` "$N_c$=103 impossible" | Narrowed: no channel set is defined; 103 exceeds the 102 fully contained allocations unless 00:727 allows partial containment |
| A | `A-zV-2` "template verification undefined" | Narrowed: no template-specific verification or drift criterion; the record activation route exists (00:401) |
| B | "The $D_c$ reporting interval has no register entry (B-X-8)" | B-X-8 demoted to `unresolved`; Phase B rows 11 open, 1 unresolved |
| C | "two support cycles" | One cycle remains open (C-DEP1-1). C-DEP1-2 is demoted to `unresolved` (node conflation). Phase C rows 20 open, 1 unresolved |
| C | "DI-03/DI-04 are verification-stage items that 00:550 places in the Ctx 02 feasibility basis" | Narrowed to DI-04 ($\kappa$); 00:550 does not name $\sigma_{\min}$ or $\Delta_{\text{det}}$ |
| D | "decisions have no named deciders" | Applies to two recorded decisions (Workflow:3, 00:771); the CTX00 and E01 statuses are not decisions |
