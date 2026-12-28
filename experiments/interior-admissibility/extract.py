"""Optional regeneration of the tabulated remnant sample. Needs PyMuPDF."""
import re, tempfile, csv, hashlib
from pathlib import Path
import pymupdf
from urllib.request import urlopen

out = Path(__file__).resolve().parent
papers = {"2111.03606":[29], "2508.18082v1":[12,13],
          "2605.27225":[12,13,14], "2612.23563":[11,12]}
data = []
for paper, pages in papers.items():
    path = Path(tempfile.gettempdir()) / (paper + ".pdf")
    if not path.exists():
        path.write_bytes(urlopen("https://arxiv.org/pdf/"+paper, timeout=60).read())
    print(paper, hashlib.sha256(path.read_bytes()).hexdigest())
    pdf = pymupdf.open(path)
    for page in pages:
        s = pdf[page-1].get_text().split("Candidate\nM\n",1)[1].replace("\u2212","-")
        rows = re.split(r"(GW\d{6}[ _]\d{6})",s)
        for ev, row in zip(rows[1::2], rows[2::2]):
            cols = re.findall(r"(-?[\d.]+)\+([\d.]+)\s*-([\d.]+)",row)
            if len(cols)!=10:
                print('Skipped non-table mention',ev)
                continue
            (m,mp,mm),(a,ap,am)=cols[7:9]
            data.append([ev.replace(" ","_"),paper,page,m,mm,mp,a,am,ap])
assert len(data)==len(set(row[0] for row in data))==294
with (out/"remnants.csv").open("w",newline="") as file:
    writer=csv.writer(file,lineterminator="\n")
    writer.writerow("event,arxiv,page,mass_solar,mass_minus,mass_plus,chi,chi_minus,chi_plus".split(","))
    writer.writerows(data)
