# Writing, Formatting, and Compilation Issues

**Reviewed file:** `00_sdr_sensor_design` (original, unmodified).
**Scope:** writing, Markdown formatting, and compilation. Technical content is not assessed.

## 1. Compilation Errors

| No. | Line(s) | Issue | Effect | Suggested fix |
| :-- | :-- | :-- | :-- | :-- |
| 1 | 266, 267 | `$\pm$2` and `$\pm$75`: in Pandoc, a `$` followed by a digit does not close the formula. | pdfLaTeX does not produce the PDF; formulas become misaligned. | `$\pm 2$`, `$\pm 75$` |
| 2 | 384, 399, 493 | The `Ω` character is typed as plain text. | pdfLaTeX does not accept it (XeLaTeX does). | `$\Omega$` |
| 3 | 709, 767, 782 | Special Unicode spaces, for example in `72 h`. | XeLaTeX warns about characters missing from the font. | Regular or non-breaking space |

## 2. Formulas

| No. | Line(s) | Issue | Effect | Suggested fix |
| :-- | :-- | :-- | :-- | :-- |
| 4 | 524 | `\mathbb{1}`: the usual LaTeX font has no digits in this style. | The 1 may appear as a different symbol in the PDF. | `\mathbf{1}` |
| 5 | 303 | `\{ \}` inside an inline formula. | GitHub may hide the braces (not tested there). | `\lbrace`, `\rbrace` |

## 3. References

| No. | Line(s) | Issue | Suggested fix |
| :-- | :-- | :-- | :-- |
| 6 | 362, 453, 461, 606, 635, 689, 776, 782 | Unresolved LaTeX labels: `[sec:release]`, `[sec:writer]`, `[sec:cal]`, `[sec:deploy]`. They appear as plain text. | Link to the sections |
| 7 | 26, 27, 29, 83, 110, 119, 262, 278, 307, 324, 355, 405, 709, 788 | Tables are cited as "Table 1.x", but no table shows a number. | Number the captions |
| 8 | 373, 453, 461, 537, 578, 597, 606, 675, 735, 736, 738, 741, 742, 743, 797, 798 | "Section 1.9" and "1.10" are cited, but the headings are not numbered. | Number the headings or link by name |
| 9 | 214, 407 | The figures `End2End.tex` and `Phase1.tex` are missing; only a note appears. | Insert the figures as images |

## 4. Markdown Formatting

| No. | Line(s) | Issue | Suggested fix |
| :-- | :-- | :-- | :-- |
| 10 | 571, 604 | Lists have no blank line before them; Pandoc merges them into the paragraph. | Add the blank line |
| 11 | 178, 181, 184, 187, 190, 195, 198, 201, 372, 375, 386, 389, 392, 432, 435, 438, 441, 444, 447, 450, 467, 480, 490, 539, 562, 565, 570, 577, 603, 608, 713, 718, 721, 724, 727, 730 | Labels sit on their own line without formatting; when rendered, they merge with the following text. | Use bold or a heading |
| 12 | 3-4 | The two subtitle lines merge into a single paragraph. | Separate them with a blank line |
| 13 | 403, 748 | Heading level jumps from `##` to `####`. | Use `###` |
| 14 | 800 | "Terminology" is bold text instead of a heading. | `### Terminology` |
| 15 | Wide tables, e.g. 22, 264, 627, 752 | Column widths cause broken words and overlapping text in the PDF. | Adjust the dashes in the separator row |
| 16 | 540 | HTML anchor `<a id="sec:release">` is lost when converting to PDF. | Use a heading as the link target |
| 17 | 3 and several lines in item 11 | Trailing space at the end of the line. | Remove it |

## 5. Writing

| No. | Line(s) | Issue | Suggested fix |
| :-- | :-- | :-- | :-- |
| 18 | 776 | Duplicated word: "periodic periodic". | "periodic" |
| 19 | 384, 453, 578 | "behavior" (384, 453) alternates with "behaviour" (578). | Use one spelling |
| 20 | 238, 645, and others | British spelling ("centre", "colour") is mixed with American spelling ("behavior"). | Choose one variant |
| 21 | 401 | The Phase 1 title uses `–`, while the others use `—`. | Use `—` |
| 22 | 392, 562, 603 | Inconsistent label punctuation: some end with a period, others with a colon or nothing. | Make it consistent |

## Review Notes

- Spelling was checked with automated tools, which do not replace a full copyedit.
- Rendering was not tested directly on GitHub.
