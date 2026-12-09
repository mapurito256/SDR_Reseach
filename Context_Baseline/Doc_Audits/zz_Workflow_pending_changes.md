# Pending changes to `zz_Workflow.pdf`

**Created:** 2026-12-09
**Reason:** `zz_Workflow.pdf` is the canonical source of `Workflow`, which the user decided on 2026-12-09. Its LaTeX source is not in the repository. By user decision, the PDF is not modified. Changes it needs are recorded here, to be applied to the `.tex` source when it is found.
**Derived copy:** `Prototype-development Engine.md` already carries these changes.

## Changes to apply

| # | PDF page | Current text (context) | Change | Origin |
|---|---|---|---|---|
| W-01 | 1 | "…applied to recorded measurements and test evidence, never by model **judgement**." | judgement → judgment | Format audit of 2026-12-09 (American spelling) |
| W-02 | 3 | "…Solid blue arrows show the nominal flow; dashed **grey** arrows show feedback after a failed gate…" | grey → gray | Format audit of 2026-12-09 (American spelling) |
| W-03 | 5 | "…an unresolved applicability **judgement** shall not be represented as an approved exclusion." | judgement → judgment | Format audit of 2026-12-09 (American spelling) |

## Changes that do not apply to the PDF

These changes were made only in the Markdown copy:
- **Markdown syntax:** heading levels, `$…$` math, table captions, paragraph splits, and list spacing. They have no effect on LaTeX.
- **"Figure Figure" → "Figure":** the duplicated word appears only in the Markdown conversion. The PDF does not contain it.
- **Figures:** the PDF already includes them. The PNG files in `Context_Baseline/Figures/engine-*.png` were cropped from the PDF.
- **"Derived copy" note:** it applies only to the Markdown file.

The ln-53 findings (H-01 to H-13) require no change to the content of the PDF.

## Related artifacts found

`~/.local/share/Trash/files/zz_Workflow.tex` is **not** the source of the PDF: it covers only the definition phase (Ctx 00–03). It does contain the `eng …` TikZ styles that the figures `info_sdr_pipeline_zn/Figures/engine-*.tex` use. The style `eng proc`, used by `engine-verification.tex`, is not defined in it.
