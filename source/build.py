"""Build the note beside these sources. The published copy is left untouched."""
from pathlib import Path
import shutil, subprocess, tempfile
import pymupdf

here = Path(__file__).resolve().parent
compiler = shutil.which("pdflatex")
if not compiler:
    raise SystemExit("Install a TeX distribution with pdflatex and put it on PATH.")
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder)
    for file in ['proof.tex', 'fig.pdf']:
        shutil.copy(here/file,path/file)
    for _ in range(2):
        command = [compiler, "-no-shell-escape", "-interaction=nonstopmode", "-halt-on-error", "proof.tex"]
        subprocess.run(command, cwd=path, check=True)
    with pymupdf.open(path/'proof.pdf') as doc, pymupdf.open(here/'heads.pdf') as art:
        if len(doc)!=len(art):
            raise SystemExit("Page count changed. Check layout and regenerate the headers in graphs.py.")
        for i,p in enumerate(doc):
            assert abs(p.rect.width-612)<1 and abs(p.rect.height-792)<1
            p.show_pdf_page(p.rect,art,i)
        doc.save(here/'rebuilt.pdf', garbage=4, deflate=True)
        print('Wrote', here/'rebuilt.pdf',len(doc),'pages')
