# Pending changes to `zz_Workflow.pdf`

**Created:** 2026-12-09
**Reason:** `zz_Workflow.pdf` is the canonical source of `Workflow`, which the user decided on 2026-12-09. Its LaTeX source is not in the repository. By user decision, the PDF is not modified. Changes it needs are recorded here, to be applied to the `.tex` source when it is found.
**Derived copy:** `Prototype-development Engine.md` already carries these changes, except W-04 (PDF layout only), W-10 (LaTeX escaping only) and W-15 (pending a decision).

## Changes to apply

| # | PDF page | Current text (context) | Change | Origin |
|---|---|---|---|---|
| W-01 | 1 | "…applied to recorded measurements and test evidence, never by model **judgement**." | judgement → judgment | Format audit of 2026-12-09 (American spelling) |
| W-02 | 3 | "…Solid blue arrows show the nominal flow; dashed **grey** arrows show feedback after a failed gate…" | grey → gray | Format audit of 2026-12-09 (American spelling) |
| W-03 | 5 | "…an unresolved applicability **judgement** shall not be represented as an approved exclusion." | judgement → judgment | Format audit of 2026-12-09 (American spelling) |
| W-04 | 1 | Backbone equation "…→ Prototype → Meas" runs off the right margin | Break the equation over two lines (or reduce its size) so that "Measured Verification" prints | Internal audit 2026-12-09, §9 P2 |
| W-05 | 1 | After the backbone equation | Add: "The links name the artifacts of Table 1 in short form; the last two links (Prototype, Measured Verification) together form artifact 5, *Prototype and recorded verification evidence*." | Internal audit 2026-12-09, §9 P3 (artifact chain) |
| W-06 | 2 | "…shall be marked invalid and re-established." (deferral rule, R0/R1 return) | Append: "Both obligations are subject to the confirmation rule stated for connectors R0–R3 (an invalidated item may instead be confirmed unaffected by a human reviewer who is not the author of the correction)." | Internal audit 2026-12-09, §9 P2 |
| W-07 | 2 | "…only if its responsible stage is **verification**…" | verification → "the build-and-verification phase (Figure 3)" | Internal audit 2026-12-09, §9 P3 |
| W-08 | 3 | "…closing with a formal post-verification review step for the verified prototype." | → "closing with the Critical Reflection step (a formal post-verification review) on the verified prototype."; Figure 3 caption → "closing with the Critical Reflection step on the verified prototype." | Internal audit 2026-12-09, §9 P3 |
| W-09 | 3 | Before "Connector A carries the Ctx 03 Build and Verification Specification…" | Add the sentence declaring that the figure labels "Selected Architecture + Implementation Plan", "Executable Prototype Build Package" / "Executable Implementation Contract" and "Build Package" are the Architecture and Design Baseline and the Build and Verification Specification (text as in the Markdown copy). Alternative: relabel the figures with the text names | Internal audit 2026-12-09, §9 P2 |
| W-10 | 3, 5 | "00 sdr sensor design" | Escape the underscores (`00\_sdr\_sensor\_design`) so the name prints as `00_sdr_sensor_design` | Internal audit 2026-12-09, §9 P3 |
| W-11 | 4 | "shall contain: 1. …; and 2. …; 3. …" | Move "and" from the end of item 1 to the end of item 2; add "(RSL)" after "Regulatory Source List" in item 1 | Internal audit 2026-12-09, §9 P3 |
| W-12 | 4 | "This paragraph replaces the earlier all-measurands output obligation under … (RGC-20261123)." | Remove the sentence from the normative paragraph; place it as a change note (or footnote) after the paragraph | Internal audit 2026-12-09, §9 P3 |
| W-13 | 8 | Table 1, row "Prototype Verification Evidence" | → "Prototype and recorded verification evidence" (same name as list item 5) | Internal audit 2026-12-09, §9 P3 |
| W-14 | end | — | Add a "Terms used" section (`Workflow`, `zV`, RSL, M-01–M-16, E-01–E-05, AOVM-2, MQR, MCC, $P_d/P_{fa}$), text as in the Markdown copy | Internal audit 2026-12-09, §9 P3 |
| W-15 | 1 | Document has no revision identifier or date | Add a document-control line (revision identifier, e.g. D5\*, and date). The identifier must be decided by the author: `00` Table 1.2 now uses D5\* | Internal audit 2026-12-09, §9 P3 |

## Changes that do not apply to the PDF

These changes were made only in the Markdown copy:
- **Markdown syntax:** heading levels, `$…$` math, table captions, paragraph splits, and list spacing. They have no effect on LaTeX.
- **"Figure Figure" → "Figure":** the duplicated word appears only in the Markdown conversion. The PDF does not contain it.
- **Figures:** the PDF already includes them. The PNG files in `Context_Baseline/Figures/engine-*.png` were cropped from the PDF.
- **"Derived copy" note:** it applies only to the Markdown file.

The ln-53 findings (H-01 to H-13) require no change to the content of the PDF.

## Related artifacts found

`~/.local/share/Trash/files/zz_Workflow.tex` is **not** the source of the PDF: it covers only the definition phase (Ctx 00–03). It does contain the `eng …` TikZ styles that the figures `info_sdr_pipeline_zn/Figures/engine-*.tex` use. The style `eng proc`, used by `engine-verification.tex`, is not defined in it.
