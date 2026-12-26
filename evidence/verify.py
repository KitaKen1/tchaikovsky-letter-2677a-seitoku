"""Recheck the excerpts, transcription and three letters. No handwriting recognition.
python3 verify.py /path/to/sources /tmp/recheck
Dependencies: Python 3.10+, lxml, pdfplumber 0.11, Poppler pdftoppm for --figures.
"""
import argparse
import csv
import re
import subprocess
import unicodedata
from pathlib import Path
from hashlib import sha256
from lxml import html
import pdfplumber

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("sources", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--figures", action="store_true", help="also render selected PDF excerpts with Poppler")
opt = parser.parse_args()
src, out = opt.sources, opt.output
out.mkdir(parents=True, exist_ok=True)

def emit(name, fields, rows):
    with (out / (name+".csv")).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields)
        w.writerows(rows)

def norm(t):
    return " ".join(unicodedata.normalize("NFC", t).lower().split())

def text_at(path):
    doc = html.parse(str(path))
    return norm(doc.xpath('//td[@class="lettertext"]')[0].text_content())

terms = ["Cher Monsieur Guitry", "ma sympathie", "Hamlet", "Roméo", "Michel", "M[ada]me Guitry"]
hits = []
for code in ("2677a", "2680a", "3710a"):
    text = text_at(src / (code+".html"))
    hits.append([code] + [int(norm(term) in text) for term in terms])
emit("letters", ["letter", *terms], hits)
assert hits[0][1:]==[1]*6 and all(sum(r[1:6])==0 for r in hits[1:])
assert hits[1][-1]==1   # greetings to the actor's wife do not distinguish these two letters

with pdfplumber.open(src / "TRbulletin01.pdf") as doc:
    p = doc.pages[39]
    text = norm(p.extract_text())
    for s in ["ma sympathie [p. 2]", "pro- [p. 4] -mettre", "p. 144 and p. 146"]:
        assert norm(s) in text, s
    # Rectangle geometry in PDF points, origin at top left. These are typeset lines,
    # not measurements of the handwritten strokes.
    lines = []
    for r in p.rects:
        if (180 < r["top"] < 300 or (175 < r["top"] < 176 and r["x0"] > 450)) and 0 < r["height"] < 1:
            words = [w["text"] for w in p.extract_words()
                     if 0 < r["top"] - w["top"] < 12
                     and r["x0"] < (w["x0"]+w["x1"])/2 < r["x1"]]
            lines.append([40,3 if r["top"] < 250 else 4, *[round(r[k],2) for k in ("x0","x1","top")], " ".join(words)])
    assert len(lines)==8 and all(k in row[5] for k,row in zip(("Roméo","Hamlet","Il le faut","déployer","Shakespeare","Hamlet","Roméo","Michel"),lines))
    emit("underlines", ["pdf_page","manuscript_page","x0_pt","x1_pt","y_pt","typeset_words"],lines)

# The first three rows are raw image dimensions inside the source PDFs.
photos=[]
for year,pg,size in [(2006,8,(289,392)),(2011,3,(735,978)),(2016,3,(277,369))]:
    with pdfplumber.open(src / f"seitoku-{year}.pdf") as f:
        im, = [x for x in f.pages[pg-1].images if x["srcsize"]==size]
        photos.append([year,pg,im["name"],*size,round(im["x0"],2),round(im["top"],2)])
emit("photos",["issue","pdf_page","embedded_image","width_px","height_px","x0_pt","y0_pt"],photos)
used = [f"seitoku-{y}.pdf" for y in (2006,2011,2016)]+["TRbulletin01.pdf","2677a.html","2680a.html","3710a.html"]
emit("files",["file","bytes","sha256"],[[n,(src/n).stat().st_size,sha256((src/n).read_bytes()).hexdigest()] for n in used])

# PDF viewport in page points. The magazine photos are extracts from published
# pages. No tracing, contrast adjustment, interpolation of letters or AI redrawing.
views=[
 ("letter","seitoku-2011",3,42.0,103.0,185,111.5,325),
 ("address","seitoku-2011",3,135,112,92,56,460),
 ("outer","seitoku-2011",3,42.5,104,92,62.5,425),
 ("plays","seitoku-2011",3,43,125.4,90.5,11.9,495),
 ("theatre","seitoku-2011",3,43,152.0,90.5,11.5,495),
 ("flash","seitoku-2006",8,699,736.8,65,39,510),
 ("catalogue","seitoku-2016",3,70,401,186,114,185),
 ("tr-plays","TRbulletin01",40,144.5,269.6,98,13.7,480),
 ("tr-theatre","TRbulletin01",40,235.6,282.6,131,13.8,420),
]
emit("regions",["figure","source","page","x_pt","y_pt","width_pt","height_pt","dpi"],views)
if opt.figures:
    for name,pdf,n,x,y,w,h,dpi in views:
        x,y,w,h = (round(z*dpi/72) for z in (x,y,w,h))
        command = ["pdftoppm","-f",n,"-l",n,"-singlefile","-png","-r",dpi,"-x",x,"-y",y,"-W",w,"-H",h,src/(pdf+".pdf"),out/name]
        subprocess.run(list(map(str,command)), check=True, stderr=subprocess.PIPE)
print("Checked the digital texts, page breaks, PDF underline positions and image dimensions.")
print("Assigning words to handwriting is a separate, manual judgment.")
