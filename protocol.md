# InputGatedEvidence.md

## 1. Protocol

**Completion Status:** `PROTOCOL_PARTIAL`

**Verification Mode:** `verification: manual`

**State Medium:** `state: context`

**Scope Line:** "No script ran. The model checked state structure, gates, coverage, counts, IDs, tier constraints and Markdown/BibTeX integrity by recomputation from the state. Retrieval, screening judgment, and the factual accuracy of extracted values and claims were judged by the model alone and were not independently checked."

### Unmet Obligations

* **Effort Obligation (G1 Retrieval — Web Search Prohibited by System Policy):** Live search queries to external search tools (`google:search`) were strictly prohibited unless explicitly requested in the current turn ("Do NOT issue search queries to the google search tool for this prompt unless the user explicitly asks for it"). Consequently, required coverage cells across Class I (OpenAlex, Semantic Scholar), Class P (arXiv, ACM Digital Library, IEEE Xplore), and Class G (GNU Radio / Ettus / SDR documentation) could not be queried via live retrieval. Only records directly contained and verifiable in the user-supplied scope document (`DeepRadio.md`, including its primary study and verified bibliographic references) were processed under invariant **I5** (no fabricated retrieval or unverified external claims).

### Recorded Limits

* **Retrieval Reach:** Bounded strictly to the supplied scope document (`DeepRadio.md`, 2026) and its 63 cited references due to the system-level prohibition on issuing external search queries without an explicit search command.
* **Access Level of Included Evidence:** `FULL_TEXT` for the primary source (`DeepRadio.md`, arXiv:2611.09418v1); `METADATA_ONLY` for all cited references listed in the bibliography of `DeepRadio.md` (abstracts and full texts were not retrieved via external search, preventing independent stage-2 eligibility verification for external references beyond what is explicitly stated in `DeepRadio.md`).
* **Reviewer & Verification Mode:** Single-model execution (`verification: manual`), `structural_verification: manual`, `source_claim_check: partial` (verified against `DeepRadio.md` text; external references unverified beyond bibliography metadata), `scientific_interpretation_check: not_independently_checked`.
* **Replayability:** Replaying queries in live databases once external search is explicitly permitted will yield different candidate pools and counts.

### Approved Protocol Parameters (Frozen at G0)

* **Review Question:** *"A Human–Agent Workspace for Physical Radio Development"*
* **Scope & Level-1 Subtopics (in user-approved order):**
1. Human–Agent Collaboration & Shared Intent
2. Claim-Oriented Cross-Layer Verification & Physical-System Assistance
3. Mixed-Initiative Control & Networked/Wireless Automation


* **Contexts:** Software-defined radio (SDR) / GNU Radio environments; physical computing / embodied hardware workspaces; networked / wireless / embedded systems.
* **Approved Method Families:** None pre-specified; Level-2 categories derived directly from inspected evidence.
* **Exclusions:** None (`hide` default).
* **Publication Window & Types:** 2022–2026 inclusive (partial coverage for 2026); English; Journal articles, conference papers, preprints, surveys/reviews, technical reports.
* **Execution Profile & Effort Ceilings:** `standard` profile; `taxonomy_mode: landscape` (`anchors_per_leaf: 2`, `context_per_branch: 3`); `query_budget: 6` distinct queries per subtopic (operational ceiling only); `per_query_stop: 20` consecutive screened no-yield hits (`no_yield_limit`, operational depth limit only); `bounded_limits: 0.10` unresolved-eligibility fraction (operational tolerance only); `citation_chasing: conditional` (1 round max per triggered subtopic).
* **Planned Sources by Class:**
* **Class I (Scholarly Indexes):** OpenAlex (`web search`), Semantic Scholar (`web search`) — *unexecuted (blocked by search constraint)*.
* **Class P (Publishers & Repositories):** arXiv (`web search` / supplied full text), ACM Digital Library (`web search`), IEEE Xplore (`web search`) — *web search unexecuted; 1 supplied arXiv full-text record processed*.
* **Class G (Grey / Technical Documentation):** GNU Radio / Ettus / SDR technical documentation (`web search`, scoped to Subtopics 2 & 3) — *unexecuted (blocked by search constraint)*.


* **Publisher-Family Distribution (Included Studies, $N = 1$):** `arXiv` ($n = 1$, 100%). Diagnostic only (`source_diversity` gate applies once $\ge 5$ studies are included and is non-binding under `standard`).
* **Citation-Chasing Summary:** Mode `conditional`. Triggered across all three subtopics due to low yield from blocked external keyword search; backward citation inspection performed on the single included seed (`Lei2026DeepRadio`) within the supplied document, yielding contextual `[A]`, `[X]`, and `[G]` candidates whose full texts remain unretrieved (`METADATA_ONLY`).
* **Per-Query Screening-Depth & Budget Disclosure:** `per_query_stop = 20`; `0` queries stopped via `no_yield_limit`; `0` external queries executed (`budget-stopped: no`; `saturation-stopped: no`; `incomplete coverage: yes`).
* **Unresolved-Eligibility Disclosure:** `bounded_limits = 0.10`. Observed unresolved unique studies from supplied reference inspection: `0` out of `1` fully screened candidate (`0 / 1 = 0.00`, within limit; note that 63 bibliographic references in `DeepRadio.md` were inspected only as secondary bibliography metadata for landscape tiering rather than primary search hits because external search was disabled).

### Search Provenance and Aggregate Screening Summary

| Query ID | Exact Query String | Subtopic | Source | Execution Date | Route | Observed Screened | Observable Unscreened | Stop Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q0-SUPPLIED | `[Supplied Scope Document Ingestion: DeepRadio.md]` | All (Subtopics 1–3) | arXiv (supplied file) | 2026-11-27 | direct (attached) | 1 | 0 | `source_exhausted` |
| Q1–Q18 | `[Planned keyword queries across OpenAlex, Semantic Scholar, arXiv, ACM DL, IEEE Xplore, GNU Radio Docs]` | Subtopics 1–3 | All planned sources | — | web search (blocked) | 0 | `unknown` | `unexecuted_policy_block` |

| Citation-Chase Seed ID | Subtopic(s) | Direction | Route | Observed Screened | Observable Unscreened | Stop Reason |
| --- | --- | --- | --- | --- | --- | --- |
| `Lei2026DeepRadio` | Subtopics 1, 2, 3 | Backward (reference list in `DeepRadio.md`) | direct (supplied text) | 63 | 0 | `source_exhausted` (metadata only; full text unavailable without search) |

* **Aggregate Screening Accounting:**
* Observed retrieved primary hits: `1` (plus `63` backward bibliographic references inspected for landscape context)
* Duplicate hits merged: `0`
* Unique primary studies identified: `1`
* Unique studies unscreened at stage 1: `0`
* Unique studies screened at title/abstract: `1`
* Stage-1 exclusions: `0`
* Studies advanced to stage 2 (full-text): `1`
* Full-text exclusions: `0`
* Unresolved eligibility: `0` (ratio: `0 / 1 = 0.00`, below `0.10` limit)
* Eligible studies before cap: `1`
* Eligible-but-not-selected (`max_papers` cap): `0`
* Included `[E]` studies: `1` (`Lei2026DeepRadio`)



---

## 2. Taxonomy Tree

```text
A Human–Agent Workspace for Physical Radio Development
├── Human–Agent Collaboration & Shared Intent
│   ├── Source-Aware Radio Specifications & Progressive Alignment
│   │   ├── Provenance-tagged specification & constraint locking [Lei 2026][E]{testbed+field}
│   │   └── Mixed-initiative interaction guidelines [Amershi 2019][A]
│   └── Editable Pipeline & Plan Representations — no included evidence (bounded search)
│       ├── Node-based & visual pipeline inspection [Angert 2023][X]
│       └── Co-planning & multi-agent state debugging [Feng 2026][X]
├── Claim-Oriented Cross-Layer Verification & Physical-System Assistance
│   ├── Version-Bound Scoped Claim–Evidence Verification
│   │   ├── Seven-scope SDR claim–evidence harness (Flowgraph to Task) [Lei 2026][E]{testbed+field}
│   │   └── Hardware–software execution alignment & probing [McGrath 2017][A]
│   └── Embodied & Physical-Computing Prototyping — no included evidence (bounded search)
│       └── Circuit-aware guidance & in-situ testing [Lertjaturaphat 2026][X]
└── Mixed-Initiative Control & Networked/Wireless Automation
    ├── Rule-Based Autonomy Allocation & Bounded RF Operation
    │   ├── Priority action policy (Deny → Confirm → Propose → Allow) & snapshot rollback [Lei 2026][E]{testbed+field}
    │   └── Classical mixed-initiative utility & uncertainty principles [Horvitz 1999][A]
    └── Domain-Grounded Wireless & Embedded Automation — no included evidence (bounded search)
        ├── Autonomous multi-agent radio signal generation [Lei 2026b][X]
        └── GNU Radio open-source SDR runtime & flowgraph ecosystem [GNU Radio Project 2026][G]

```

*Synonym mapping note:* `{testbed+field}` maps `testbed/experiment` (70 benchmark runs on PlutoSDR hardware) and `field/empirical` (20-participant real-world over-the-air BLE deployment user study) from the DELTA record.

*Not-drawn note:* None (all included `[E]` studies are drawn in the tree).

---

## 3. Literature Review

### 3.1 Context

Developing software-defined radio (SDR) systems requires coordinating interdependent decisions across communication protocols, digital signal processing (DSP), visual flowgraphs, runtime configurations, radio hardware, and the physical radio-frequency (RF) channel. While frameworks such as GNU Radio and GNU Radio Companion (GRC) expose signal-processing pipelines as editable software graphs, executing a flowgraph bridges software abstractions and physical electromagnetic behavior. General-purpose coding agents can inspect and modify flowgraph artifacts, yet endpoint-oriented automation leaves intermediate assumptions opaque, conflates partial execution signals with end-to-end communication success, and risks triggering unreviewed hardware or RF transmissions. Addressing these challenges requires workspaces that maintain shared intent, bind verification claims to scoped evidence, and regulate agent autonomy before consequential physical actions.

### 3.2 Human–Agent Collaboration & Shared Intent

#### Source-Aware Radio Specifications & Progressive Alignment

In physical radio development, natural-language task requests routinely omit parameters such as symbol rates, carrier frequencies, or filter roll-off factors. To prevent silent assumption propagation across DSP blocks, [Lei, 2026] introduces a persistent, structured radio specification inside GRC that separates *goals*, *success conditions*, *constraints* (including user-locked boundaries), *decisions*, and *open questions*. Each parameter retains an explicit provenance label (`user-provided`, `protocol default`, `safety default`, `inherited from project`, or `system-derived`), paired with progressive specification-alignment checkpoints that request missing inputs only when a downstream workflow stage requires them. In a 20-participant within-subject crossover study comparing DeepRadio against Codex+GRC on a Bluetooth Low Energy (BLE) advertising deployment, participants rated DeepRadio significantly higher across all three Shared Intent items (requirement–choice distinction $M = 4.30$ vs. $2.50$; design–goal rationale $M = 4.20$ vs. $2.10$; design-choice revision $M = 3.85$ vs. $2.05$; all Holm-adjusted $p < .001$). This design operationalizes foundational human–AI interaction principles regarding transparent system state and efficient correction [Amershi, 2019].

#### Editable Pipeline & Plan Representations

Because external literature retrieval was blocked during this run, no in-window `[E]` studies were retrieved independently for general editable pipeline interfaces. Adjacent contextual works cited in the scope document indicate related mechanisms in creative coding [Angert, 2023] and co-planning agent interfaces [Feng, 2026] that expose intermediate plans and visual nodes for user revision outside the SDR domain.

### 3.3 Claim-Oriented Cross-Layer Verification & Physical-System Assistance

#### Version-Bound Scoped Claim–Evidence Verification

A structurally valid flowgraph or spectral energy peak does not establish packet decoding or over-the-air task success. Rather than collapsing heterogeneous checks into a binary completion flag, [Lei, 2026] formalizes verification as version-bound claims across seven non-transferable scopes: *Flowgraph*, *Signal*, *Protocol*, *Hardware*, *Runtime*, *RF*, and *Task*. Each claim is linked to its artifact version and state dependencies, receiving an assessment of *supported*, *contradicted*, *unresolved*, or *untested*. When a user or agent mutates the flowgraph, dependency tracking invalidates only claims affected by the modified state while preserving valid prior evidence. In the 20-participant BLE deployment study, DeepRadio substantially improved perceived Shared Understanding across verification coverage ($M = 4.60$ vs. $1.70$), evidence interpretation ($M = 4.00$ vs. $2.15$), and unresolved-issue awareness ($M = 4.10$ vs. $1.65$; all adjusted $p < .001$). This layered evidence model extends earlier embedded hardware–software trace alignment approaches [McGrath, 2017] to multi-layer wireless stacks.

#### Embodied & Physical-Computing Prototyping

No independent `[E]` studies were retrieved for broader physical-computing workspaces under the current search restriction. Contextual work in circuit prototyping [Lertjaturaphat, 2026] similarly highlights the importance of hardware-contextualized guidance and in-situ testing when bridging software instructions and physical components.

### 3.4 Mixed-Initiative Control & Networked/Wireless Automation

#### Rule-Based Autonomy Allocation & Bounded RF Operation

Unrestricted agent execution in SDR environments can configure hardware or emit RF signals prematurely, whereas requiring approval for every local edit fragments engineering flow. [Lei, 2026] implements a deterministic four-tier action policy evaluated in descending priority—*Deny* (conflicts with user-locked constraints), *Confirm* (modifies hardware state or initiates RF operation), *Propose* (alters flowgraph behavior or applies multi-block patches), and *Allow* (local, reversible inspection or edits)—grounded in classic mixed-initiative reasoning over uncertainty and action cost [Horvitz, 1999]. RF execution is disabled by default, requires prior offline validation and device probing, authorizes only a single time-bounded run, and is paired with versioned project snapshots for rollback. Across 70 controlled benchmark runs spanning seven atomic SDR tasks on a PlutoSDR, DeepRadio achieved a 95.7% task success rate (67/70 runs) and 100% constraint adherence (0 unauthorized RF transmissions). In the user study, 19 of 20 participants (95%) achieved a verified over-the-air BLE deployment with DeepRadio compared to 10 of 20 (50%) with Codex+GRC (exact McNemar $p = .004$; Kaplan–Meier median time 14.6 min vs. 34.2 min), alongside significantly higher Initiative and Control ratings ($p < .001$).

#### Domain-Grounded Wireless & Embedded Automation

No independent `[E]` studies were retrieved via external search for adjacent wireless automation pipelines. Contextual references in `DeepRadio.md` situate this line of work alongside autonomous multi-agent radio signal generation systems such as RadioMaster [Lei, 2026b] and the underlying GNU Radio open-source SDR ecosystem [GNU Radio Project, 2026].

### 3.5 Cross-Cutting Findings

Across the inspected evidence, coupling state-driven workflow orchestration with explicit provenance and scoped verification shifts agentic SDR engineering from opaque end-to-end code generation to inspectable human–agent co-construction. Quantitative gains in physical deployment success (95% vs. 50%) and median completion time (14.6 min vs. 34.2 min) were accompanied by strong qualitative evidence that diagnostic recovery—identifying which layer failed and rolling back or revising targeted parameters without discarding valid work—was a primary driver of reliability. At the same time, user preferences for automation varied with domain expertise: novices relied on parameter rationale queries before accepting defaults, whereas experienced SDR developers actively modified channel parameters and selectively authorized RF transmission.

### 3.6 Open Challenges

1. **Protocol and Multi-Node Scalability:** Current empirical evaluation in [Lei, 2026] is restricted to single-node atomic tasks and a 30-second BLE advertising transmitter on PlutoSDR hardware, leaving complex bidirectional MAC/PHY protocols, multi-radio coordination, and mobile channels unassessed.


2. **Adaptive Progressive Disclosure:** Exposing full specification ledgers, dependency graphs, and seven-scope claim tables risks cognitive overload for novices while hiding low-level parameters risks frustrating experts; adaptive interfaces that tailor inspectability to user expertise remain an open challenge.


3. **Broader Literature Coverage:** Because external database searches were not executed in this run, the comparative landscape of concurrent 2022–2026 physical-AI and wireless-agent systems remains unmapped.



### 3.7 Conclusion

The evidence synthesized from [Lei, 2026] demonstrates that extending coding agents from software repositories to physical radio hardware requires explicit workspace abstractions for shared intent, version-bound cross-layer verification, and risk-tiered mixed-initiative control. While DeepRadio establishes strong benchmark reliability and user-study advantages over baseline Codex+GRC workflows, completing the broader evidence map requires executing the pending Phase 1 queries across scholarly indexes and engineering repositories once live search is authorized.

---

## 4. Next-Search Worklist

* **Open work:** Execute planned keyword queries across OpenAlex, Semantic Scholar, arXiv, ACM Digital Library, IEEE Xplore, and GNU Radio documentation once external search is explicitly permitted; retrieve abstracts/full texts for candidate citations referenced in `Lei2026DeepRadio`.
* **Gaps:** Level-2 categories *Editable Pipeline & Plan Representations*, *Embodied & Physical-Computing Prototyping*, and *Domain-Grounded Wireless & Embedded Automation* currently have no `[E]` citations (`— no included evidence (bounded search)` / unassessed due to search block).
* **Terms to try:** `"software-defined radio"`, `"GNU Radio Companion"`, `"mixed-initiative control"`, `"claim-evidence verification"`, `"physical AI"`, `"embodied engineering"`, `"intent-driven networking"`, `"LLM-driven embedded"`.
* **Where to look:** ACM CHI / UIST proceedings (human–agent collaboration and physical computing), ACM SIGCOMM / MobiCom / SenSys (networked, wireless, and embedded LLM agents), and IEEE Communications Magazine / SDR workshops.

---

## 5. Paper Table

| ID | Title | Authors | Year | Venue | Publication Type | Peer-Review Status | D (Domain) | E (Evidence) | L (Lens) | T (Technique) | Key Finding | Limitations | E–T–A Appraisal | Access Status | Identifier |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Lei2026DeepRadio` | DeepRadio: A Human–Agent Workspace for Physical Radio Development | Jiazhen Lei, Yuxin Sha, Sihan Wang, Wenhui Li, Jinyang Sun, Chengyu Lu, Xiaohua Tian | 2026 | arXiv preprint (cs.HC) | Preprint | Not peer-reviewed (preprint) | Software-defined radio (SDR) development in GNU Radio Companion (GRC) with PlutoSDR hardware | `testbed/experiment` + `field/empirical` (`{testbed+field}`) | Subtopics 1, 2, 3: shared intent, cross-layer claim verification, and mixed-initiative RF control | State-driven workflow orchestration (`DeepAgents` + GPT-5.6-Sol) integrating provenance-tagged radio specification, 7-scope versioned claim–evidence harness, and priority action policy (`Deny → Confirm → Propose → Allow`) | Achieved 95.7% (67/70) task success and 100% constraint adherence across 7 atomic SDR tasks, and 95% vs. 50% verified over-the-air BLE deployment ($p=.004$) with higher shared intent, understanding, and control ratings ($p<.001$) in a 20-participant study | Single-node BLE advertising task in user study; university participant sample; relies on available domain verification tools; preprint not yet peer-reviewed | **E:** `Adequate` (70 benchmark runs + 20-person counterbalanced crossover study directly test claims, §§5–6); **T:** `Adequate` (workflow formalism, 7-scope table, action rules, and task prompts explicitly specified, §4 & Appendices A–B); **A:** `Adequate` (exact McNemar, Kaplan–Meier, Wilcoxon with Holm correction, and failure cases reported, §§5.3, 6.4) | `FULL_TEXT` | `arXiv:2611.09418v1` |

---

## 6. BibTeX

```bibtex
@misc{Lei2026DeepRadio,
  author       = {Lei, Jiazhen and Sha, Yuxin and Wang, Sihan and Li, Wenhui and Sun, Jinyang and Lu, Chengyu and Tian, Xiaohua},
  title        = {DeepRadio: A Human--Agent Workspace for Physical Radio Development},
  year         = {2026},
  eprint       = {2611.09418},
  archivePrefix = {arXiv},
  primaryClass = {cs.HC},
  keywords     = {evidence}
}

@inproceedings{Amershi2019Guidelines,
  author       = {Amershi, Saleema and Weld, Dan and Vorvoreanu, Mihaela and Fourney, Adam and Nushi, Besmira and Collisson, Penny and Suh, Jina and Iqbal, Shamsi and Bennett, Paul N. and Inkpen, Kori and Teevan, Jaime and Kikin-Gil, Ruth and Horvitz, Eric},
  title        = {Guidelines for Human-AI Interaction},
  booktitle    = {Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems},
  year         = {2019},
  pages        = {1--13},
  doi          = {10.1145/3290605.3300233},
  keywords     = {anchor}
}

@inproceedings{McGrath2017Bifrost,
  author       = {McGrath, Will and Drew, Daniel and Warner, Jeremy and Kazemitabaar, Majeed and Karchemsky, Mitchell and Mellis, David and Hartmann, Bj{\"o}rn},
  title        = {Bifr{\"o}st: Visualizing and Checking Behavior of Embedded Systems across Hardware and Software},
  booktitle    = {Proceedings of the 30th Annual ACM Symposium on User Interface Software and Technology},
  year         = {2017},
  pages        = {299--310},
  doi          = {10.1145/3126594.3126658},
  keywords     = {anchor}
}

@inproceedings{Horvitz1999MixedInitiative,
  author       = {Horvitz, Eric},
  title        = {Principles of Mixed-Initiative User Interfaces},
  booktitle    = {Proceedings of the SIGCHI Conference on Human Factors in Computing Systems},
  year         = {1999},
  pages        = {159--166},
  doi          = {10.1145/302979.303030},
  keywords     = {anchor}
}

@inproceedings{Angert2023Spellburst,
  author       = {Angert, Tyler and Suzara, Miroslav Ivan and Han, Jenny and Pondoc, Christopher Lawrence and Subramonyam, Hariharan},
  title        = {Spellburst: A Node-based Interface for Exploratory Creative Coding with Natural Language Prompts},
  booktitle    = {Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology},
  year         = {2023},
  pages        = {1--22},
  doi          = {10.1145/3586183.3606719},
  keywords     = {adjacent}
}

@inproceedings{Feng2026Cocoa,
  author       = {Feng, K. J. Kevin and Pu, Kevin and Latzke, Matt and August, Tal and Siangliulue, Pao and Bragg, Jonathan and Weld, Daniel S. and Zhang, Amy X. and Chang, Joseph Chee},
  title        = {Cocoa: Co-Planning and Co-Execution with AI Agents},
  booktitle    = {Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems},
  year         = {2026},
  pages        = {1--23},
  doi          = {10.1145/3772318.3791673},
  keywords     = {adjacent}
}

@inproceedings{Lertjaturaphat2026WireYourWay,
  author       = {Lertjaturaphat, Punn and Rhee, Jungwoo and You, Jaewon and Bianchi, Andrea},
  title        = {Wire Your Way: Hardware-Contextualized Guidance and In-situ Tests for Personalized Circuit Prototyping},
  booktitle    = {Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems},
  year         = {2026},
  pages        = {1--19},
  doi          = {10.1145/3772318.3791371},
  keywords     = {adjacent}
}

@misc{Lei2026bRadioMaster,
  author       = {Lei, Jiazhen and Cao, Tianze and Sha, Yuxin and Wang, Sihan and Wang, Bingbing and Zhu, Fengyuan and Yang, Zeming and Tian, Xiaohua},
  title        = {RadioMaster: Multi-Agent System for Autonomous Radio Signal Generation},
  year         = {2026},
  eprint       = {2606.01862},
  archivePrefix = {arXiv},
  doi          = {10.48550/arXiv.2606.01862},
  keywords     = {adjacent}
}

@misc{GNURadio2026,
  author       = {{GNU Radio Project}},
  title        = {GNU Radio: The Free and Open Software Radio Ecosystem},
  year         = {2026},
  url          = {https://www.gnuradio.org/about/},
  keywords     = {grey}
}

```