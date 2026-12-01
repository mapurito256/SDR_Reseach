#!/usr/bin/env bash
# Rebuild References_docs/radiomaster_workflow.pdf = Part I (paper summary, unchanged) + Part II (extension).
set -euo pipefail
cd "$(dirname "$0")"
pdflatex -interaction=nonstopmode -halt-on-error part2_extension.tex >/dev/null
pdflatex -interaction=nonstopmode -halt-on-error part2_extension.tex >/dev/null
pdfunite part1_original_paper_summary.pdf part2_extension.pdf ../radiomaster_workflow.pdf
echo "built ../radiomaster_workflow.pdf"
