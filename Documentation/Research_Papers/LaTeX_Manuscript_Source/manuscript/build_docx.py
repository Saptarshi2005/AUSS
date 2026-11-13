#!/usr/bin/env python3
"""Build the editable DOCX from auss_manuscript.tex.

Pipeline: resolve \\cite/\\ref/equation numbers from the LaTeX .aux/.bbl, rewrite
IEEEtran-specific markup, convert with pandoc (equations become native Word
OMML), then post-process with python-docx: Times New Roman, IEEE-like sizes,
two-column body with single-column sections for wide figures and tables."""
import re, subprocess, os, copy
from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
tex = open("auss_manuscript.tex").read()
aux = open("auss_manuscript.aux").read()
bbl = open("auss_manuscript.bbl").read()

labels = dict(re.findall(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}", aux))
bibnum = dict((k, v) for k, v in re.findall(r"\\bibcite\{([^}]*)\}\{([^}]*)\}", aux))

# ---- body only
body = tex[tex.index("\\begin{document}")+len("\\begin{document}"):tex.index("\\end{document}")]

# ---- title / author / abstract / keywords
title = re.search(r"\\title\{(.*?)\}\n", tex, re.S).group(1)
body = body.replace("\\maketitle", "")
body = re.sub(r"\\title\{.*?\}\n", "", body, count=1, flags=re.S)
body = re.sub(r"\\begin\{IEEEkeywords\}(.*?)\\end\{IEEEkeywords\}",
              lambda m: "\\noindent\\textbf{\\textit{Index Terms}}---" + m.group(1).strip() + "\n", body, flags=re.S)
body = body.replace("\\begin{abstract}", "\\noindent\\textbf{\\textit{Abstract}}---").replace("\\end{abstract}", "\n")
body = body.replace("\\appendices\n\\section{Nomenclature}", "\\section*{Appendix: Nomenclature}")
body = re.sub(r"\\IEEEPARstart\{(.)\}\{(.*?)\}", r"\1\2", body)
body = re.sub(r"\\markboth\{.*?\}\{.*?\}\n", "", body)
body = re.sub(r"\\section\*\{", r"\\section*{", body)

# ---- citations -> numeric
def cite(m):
    keys = [k.strip() for k in m.group(1).split(",")]
    nums = sorted(int(bibnum[k]) for k in keys)
    # compress ranges
    out, i = [], 0
    while i < len(nums):
        j = i
        while j+1 < len(nums) and nums[j+1] == nums[j]+1: j += 1
        out.append(f"{nums[i]}--{nums[j]}" if j-i >= 2 else ", ".join(str(n) for n in nums[i:j+1]))
        i = j+1
    return "[" + ", ".join(out) + "]"
body = re.sub(r"\\cite\{([^}]*)\}", cite, body)

# ---- equation numbering: append (n) inside display math
def eqnum(env_body):
    labs = re.findall(r"\\label\{(eq:[^}]*)\}", env_body)
    return labs
def fix_equation(m):
    b = m.group(1)
    labs = re.findall(r"\\label\{(eq:[^}]*)\}", b)
    b = re.sub(r"\\label\{[^}]*\}", "", b)
    n = labels.get(labs[0], "?") if labs else ""
    return "\\[" + b.strip() + ("\\qquad\\text{(" + n + ")}" if n else "") + "\\]"
body = re.sub(r"\\begin\{equation\}(.*?)\\end\{equation\}", fix_equation, body, flags=re.S)
def fix_align(m):
    lines = m.group(1).split("\\\\")
    outl = []
    for ln in lines:
        labs = re.findall(r"\\label\{(eq:[^}]*)\}", ln)
        notag = "\\notag" in ln
        ln = re.sub(r"\\label\{[^}]*\}", "", ln).replace("\\notag", "")
        if labs and not notag:
            ln = ln.rstrip() + "\\qquad\\text{(" + labels.get(labs[0], "?") + ")}"
        outl.append(ln)
    return "\\begin{aligned}" + "\\\\".join(outl) + "\\end{aligned}"
body = re.sub(r"\\begin\{align\}(.*?)\\end\{align\}", lambda m: "\\[" + fix_align(m) + "\\]", body, flags=re.S)

# ---- numbered captions
body = re.sub(r"\\caption\{(.*?)\}\s*\\label\{((?:fig|tab):[^}]*)\}",
              lambda m: "\\caption{" + ("Fig. " + labels.get(m.group(2), "?") + ". " if m.group(2).startswith("fig") else "TABLE " + labels.get(m.group(2), "?") + ": ") + m.group(1) + "}",
              body, flags=re.S)
# ---- refs
body = re.sub(r"\(\\ref\{(eq:[^}]*)\}\)", lambda m: "(" + labels.get(m.group(1), "?") + ")", body)
body = re.sub(r"\\ref\{([^}]*)\}", lambda m: labels.get(m.group(1), "?"), body)

# ---- figures: pdf->png; wide markers
body = re.sub(r"\\includegraphics\[[^\]]*\]\{([^}]*)\.pdf\}",
              lambda m: "\\includegraphics[width=6.5in]{" +
              ("../figures/graphs/" if m.group(1).startswith("g") else "../figures/diagrams/") + m.group(1) + ".png}", body)
def wide(m, env):
    inner = m.group(1)
    inner = inner.replace("\\begin{minipage}[b]{0.69\\textwidth}\\centering", "").replace("\\begin{minipage}[b]{0.27\\textwidth}\\centering", "")
    inner = inner.replace("\\end{minipage}\\hfill", "\\end{" + env[:-1] + "}\n\n\\begin{" + env[:-1] + "}").replace("\\end{minipage}", "")
    return "\n\nWIDESTART\n\n\\begin{" + env[:-1] + "}" + inner + "\\end{" + env[:-1] + "}\n\nWIDEEND\n\n"
body = re.sub(r"\\begin\{figure\*\}(?:\[[^\]]*\])?(.*?)\\end\{figure\*\}", lambda m: wide(m, "figure*"), body, flags=re.S)
body = re.sub(r"\\begin\{table\*\}(?:\[[^\]]*\])?(.*?)\\end\{table\*\}", lambda m: wide(m, "table*"), body, flags=re.S)

# ---- table column types and macros
body = re.sub(r"L\{([^}]*)\}", r"p{\1}", body)
body = body.replace("\\setlength{\\tabcolsep}{3pt}", "").replace("\\setlength{\\tabcolsep}{2.5pt}", "").replace("\\setlength{\\tabcolsep}{3.5pt}", "")
body = re.sub(r"\\pend\{(.*?)\}(?=\\\\| &|\s*\\\\)", lambda m: "\\textbf{[EXPERIMENTAL DATA REQUIRED: " + m.group(1) + "]}", body)
body = body.replace("\\begin{bsmallmatrix}", "\\begin{bmatrix}").replace("\\end{bsmallmatrix}", "\\end{bmatrix}")

# ---- bibliography from .bbl
items = re.findall(r"\\bibitem\{([^}]*)\}\s*(.*?)(?=\\bibitem|\\end\{thebibliography\})", bbl, re.S)
bibtxt = "\\section*{References}\n\n"
for k, t in items:
    t = re.sub(r"\\BIBentry\w+\{[^}]*\}", "", t)
    t = t.replace("\\BIBentryALTinterwordspacing", "").replace("\\BIBentrySTDinterwordspacing", "")
    t = re.sub(r"\\url\{([^}]*)\}", r"\1", t).replace("\\newblock", " ")
    t = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", t)
    bibtxt += "\\noindent[" + bibnum[k] + "] " + " ".join(t.split()) + "\n\n"
body = re.sub(r"\\bibliographystyle\{[^}]*\}\s*\\bibliography\{[^}]*\}", lambda m: bibtxt, body)

pre = ("\\documentclass{article}\n\\usepackage{amsmath,amssymb,graphicx}\n\\begin{document}\n"
       "\\begin{center}\\textbf{" + title + "}\\end{center}\n\n"
       "\\begin{center}Saptarshi Majumder\\\\ Ambassador of the AICTE IDEA Lab JISCE, Department of Electronics and Communication Engineering, JIS College of Engineering, Kalyani, West Bengal, India (e-mail: majumdersaptarshi2005@gmail.com)\\end{center}\n\n")
body = re.sub(r"\\author\{.*?\}\n", "", body, flags=re.S)
open("docx_build.tex", "w").write(pre + body + "\n\\end{document}\n")

subprocess.run(["pandoc", "docx_build.tex", "-f", "latex", "-t", "docx", "-o", "auss_manuscript.docx",
                "--resource-path=.:../figures/graphs:../figures/diagrams"], check=True)

# ---- post-processing
doc = Document("auss_manuscript.docx")
for st in doc.styles:
    try:
        st.font.name = "Times New Roman"
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts"); rpr.append(rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), "Times New Roman")
    except Exception:
        pass
doc.styles["Normal"].font.size = Pt(10)
for name, size in (("Heading 1", 10), ("Heading 2", 10), ("Heading 3", 10)):
    for stl in doc.styles:
        if stl.name and stl.name.lower() == name.lower():
            stl.font.size = Pt(size); stl.font.bold = False; stl.font.color.rgb = None
for p in doc.paragraphs:
    if p.style.name.lower().startswith("heading 1"):
        for r in p.runs: r.font.small_caps = True
    if p.style.name.lower().startswith("heading 2"):
        for r in p.runs: r.font.italic = True
    if p.style.name in ("Body Text", "First Paragraph", "Normal"):
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(2)

def set_cols(sectPr, n):
    cols = sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols"); sectPr.append(cols)
    cols.set(qn("w:num"), str(n)); cols.set(qn("w:space"), "360")

def page_setup(sectPr):
    pgSz = sectPr.find(qn("w:pgSz"))
    if pgSz is None:
        pgSz = OxmlElement("w:pgSz"); sectPr.insert(0, pgSz)
    pgSz.set(qn("w:w"), "12240"); pgSz.set(qn("w:h"), "15840")
    pgMar = sectPr.find(qn("w:pgMar"))
    if pgMar is None:
        pgMar = OxmlElement("w:pgMar"); sectPr.append(pgMar)
    for k, v in (("w:top", "1080"), ("w:bottom", "1440"), ("w:left", "1022"), ("w:right", "1022"),
                 ("w:header", "720"), ("w:footer", "720"), ("w:gutter", "0")):
        pgMar.set(qn(k), v)

def make_break(par, ncols):
    """turn paragraph `par` into a continuous section break ending a section with ncols columns"""
    pPr = par._p.get_or_add_pPr()
    sectPr = OxmlElement("w:sectPr")
    t = OxmlElement("w:type"); t.set(qn("w:val"), "continuous"); sectPr.append(t)
    page_setup(sectPr); set_cols(sectPr, ncols)
    pPr.append(sectPr)
    for r in par.runs: r.text = ""

paras = list(doc.paragraphs)
# title block single column: end it before the abstract
first_body = None
for p in paras:
    if p.text.startswith("Abstract"):
        first_body = p; break
if first_body is not None:
    prev = first_body.insert_paragraph_before("")
    make_break(prev, 1)
for p in paras:
    if p.text.strip() == "WIDESTART":
        make_break(p, 2)
    elif p.text.strip() == "WIDEEND":
        make_break(p, 1)
# final section: 2 columns
final = doc.sections[-1]._sectPr
page_setup(final); set_cols(final, 2)
t = final.find(qn("w:type"))
if t is None:
    t = OxmlElement("w:type"); final.insert(0, t)
t.set(qn("w:val"), "continuous")

# image widths: wide figures full width, others column width
from docx.shared import Emu
in_wide = False
body_el = doc.element.body
for el in body_el.iter():
    pass
for p in doc.paragraphs:
    sp = p._p.find(qn("w:pPr"))
    for d in p._p.iter(qn("wp:extent")):
        cx, cy = int(d.get("cx")), int(d.get("cy"))
        ratio = cy/cx
        target = Inches(3.4)
        d.set("cx", str(int(target))); d.set("cy", str(int(target*ratio)))
        for e in p._p.iter(qn("a:ext")):
            e.set("cx", str(int(target))); e.set("cy", str(int(target*ratio)))
# widen images that sit inside single-column (wide) sections
sections_ranges = []
cur_wide = False
for p in doc.paragraphs:
    pPr = p._p.find(qn("w:pPr"))
    has_sect = pPr is not None and pPr.find(qn("w:sectPr")) is not None
    if not has_sect and cur_wide:
        for d in p._p.iter(qn("wp:extent")):
            cx, cy = int(d.get("cx")), int(d.get("cy")); ratio = cy/cx
            target = Inches(6.9)
            if ratio > 0.9: target = Inches(4.6)     # tall diagrams
            d.set("cx", str(int(target))); d.set("cy", str(int(target*ratio)))
            for e in p._p.iter(qn("a:ext")):
                e.set("cx", str(int(target))); e.set("cy", str(int(target*ratio)))
    if has_sect:
        cols = pPr.find(qn("w:sectPr")).find(qn("w:cols"))
        # a break that ENDS a 2-col section starts a wide region
        cur_wide = (cols is not None and cols.get(qn("w:num")) == "2")
# tables: font 7.5 pt, full available width, autofit
for tb in doc.tables:
    tblPr = tb._tbl.tblPr
    w = tblPr.find(qn("w:tblW"))
    if w is None:
        w = OxmlElement("w:tblW"); tblPr.append(w)
    w.set(qn("w:type"), "pct"); w.set(qn("w:w"), "5000")
    lay = tblPr.find(qn("w:tblLayout"))
    if lay is not None: tblPr.remove(lay)
    tb.autofit = True
    for row in tb.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_after = Pt(0)
                for r in p.runs: r.font.size = Pt(7.5)
doc.save("auss_manuscript.docx")
print("DOCX written")
