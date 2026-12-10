# Pending changes to `01Predesign03-3.pdf`

**Created:** 2026-12-09
**Reason:** the internal audit of 2026-12-09 ([`hai-audit-docs_internal_audit_20261209.md`](hai-audit-docs_internal_audit_20261209.md), section 10) found defects in `01Predesign03-3.pdf`. Its source (LaTeX or other) is not in the repository, and the PDF is not edited directly, as was decided for `zz_Workflow.pdf`. The changes it needs are recorded here, to be applied to the source when it is found. The role of this PDF in the set is still an open question (Q-02 in [`open_questions_20261209.md`](open_questions_20261209.md)).

## Changes to apply

| # | PDF page | Current text (context) | Change | Audit finding |
|---|---|---|---|---|
| P-01 | 8 | "A 5 V/5 A USB-C supply or a properly rated PoE+ power path is recommended for the complete node" | 5 V × 5 A = 25 W is below the estimated peak of 26.5 W (Table 8) and does not follow the sizing rule on p. 9 ("sized above the estimated peak load"). Replace with: "A supply of at least 30 W for the complete node (or a separate 5 V/5 A USB-C supply for the Raspberry Pi plus a separately budgeted supply for the RF front end) is recommended." Align Table 2 (p. 3, "Power: 5V/5A USB-C … full node") with this | §10 P2 (power) |
| P-02 | 5 (Table 5), 13 (Table 10) | The ZX60-33LN-S+ LNA in the common path of Fig. 1 covers 0.5–4 GHz; the optional AGLNA035082 covers 3–4 GHz; the target range is 70 MHz–6 GHz | Declare the gap in Table 5 and Table 10: "No LNA covers 70–500 MHz (including the 88–108 MHz FM band) or 4–6 GHz; in those ranges the node runs without LNA gain." Alternatively, add an LNA for VHF and one for 4–6 GHz | §10 P2 (LNA coverage) |
| P-03 | 5 (Table 4), 6 (Table 6) | Text cut at the right margin: "…bands below 6 GH" (row 4.0–6.0 GHz); "verify SDR lock and res…" (row 10 MHz) | Widen the columns, or wrap the text, so the full cell content prints | §10 P3 (layout) |
| P-04 | 12 | "A GPSDO is optional for basic indoor spectral surveys and occupancy monitoring." | → "The GPSDO is included in the reference laboratory configuration (Fig. 1, Tables 8–9); it is optional for basic indoor spectral surveys and occupancy monitoring." | §10 P3 (GPSDO) |
| P-05 | 1 | The document has no date, revision, author or status (only the file name "03-3" suggests a version) | Add a document-control block: title, revision, date, author, status. The values must be supplied by the author | §10 P3 (document control) |

## Verification

Every "current text" above was checked against the text extracted from the PDF with `pdftotext -layout` on 2026-12-09.
