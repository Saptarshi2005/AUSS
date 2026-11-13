# AUSS IEEE manuscript: source project

Prepared for Saptarshi Majumder, Ambassador of the AICTE IDEA Lab JISCE.

## Contents
- `manuscript/`: LaTeX project (IEEEtran journal, two-column)
  - `auss_manuscript.tex`, `auss_refs.bib`, `IEEEtran.cls` (V1.8b), `IEEEtran.bst`, `auss_manuscript.bbl`, `auss_manuscript.aux`
  - `auss_manuscript.pdf`: the final 20-page manuscript
  - `auss_manuscript.docx`: editable Word version (equations as native Word equations)
  - `build_docx.py`: regenerates the DOCX from the LaTeX source (needs pandoc 3.x and python-docx; run it after a full LaTeX build)
- `figures/diagrams/`: 10 engineering diagrams, as TikZ source (`d*.tex`; shared style `auss_style.tex`) plus PDF, SVG and 300-dpi PNG
- `figures/graphs/`: 8 graph figures as PDF, SVG and 300-dpi PNG
- `analysis/`: `auss_analysis.py` (every analytical and computational result, written to `results.json` and `data/*.csv`) and `make_graphs.py` (graphs from those CSVs)
- `reports/`: Research Verification Report and Manuscript Quality Audit (Markdown, PDF, DOCX)

## Rebuild
```
cd analysis && python3 auss_analysis.py && python3 make_graphs.py
cd ../figures/diagrams && for f in d*.tex; do pdflatex $f; done
cd ../../manuscript && pdflatex auss_manuscript && bibtex auss_manuscript && pdflatex auss_manuscript && pdflatex auss_manuscript
python3 build_docx.py
```

## Evidence classes
Analytical results, computational results (executed under stated assumptions) and documented desk checks are labelled throughout. No hardware measurement is reported, and Table XII contains explicit placeholders for experimental data.
