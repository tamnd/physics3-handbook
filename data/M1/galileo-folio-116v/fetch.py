"""Write the extract of Galileo's folio 116v (Ms. Gal. 72, Florence), and check it.

Source: S. Drake, "Galileo's Experimental Confirmation of Horizontal Inertia: Unpublished Manuscripts (Galileo
Gleanings XXII)", Isis 64 (3), 291-305 (1973), doi:10.1086/351124. Drake prints and reads folio 116v of Galileo's
notes on motion, Ms. Gal. 72 of the Biblioteca Nazionale Centrale in Florence. A ball rolls down an inclined plane
from five heights h, leaves a table horizontally and lands at the distance d from the foot of the table. Galileo's
unit is the punto. The page records no uncertainty.

The folio is a manuscript page, not a data file, so there is nothing to download as data. The five pairs (h, d)
and the height of the table were typed from Drake (1973). The electronic edition of Ms. Gal. 72 of the Max Planck
Institute for the History of Science shows the page and transcribes its calculations:
https://www.mpiwg-berlin.mpg.de/Galileo_Prototype/HTML/F116_V/F116_V.HTM
With --web the script downloads that page to a cache outside the repository ($XDG_CACHE_HOME/physics3/
galileo-folio-116v) and checks that the transcribed calculations use the table height 828 and the heights 800 and
1000 (calculations C06, C07 and C09 of the edition).

Run: python fetch.py           writes extract/folio116v.csv and extract/meta.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
     python fetch.py --web     also checks the transcription of the MPIWG edition (needs the network)
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("folio116v.csv", "meta.json")
URL = "https://www.mpiwg-berlin.mpg.de/Galileo_Prototype/HTML/F116_V/F116_V.HTM"
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "galileo-folio-116v")

# height h of the start on the plane and distance d of the landing point from the foot of the table, in punti
H_PUNTI = [300, 600, 800, 828, 1000]
D_PUNTI = [800, 1172, 1328, 1340, 1500]
TABLE_PUNTI = 828

META = {
    "source": "Galileo Galilei, Ms. Gal. 72, folio 116v (Biblioteca Nazionale Centrale, Florence), as read by Drake 1973, Isis 64, 291-305, doi:10.1086/351124",
    "edition": URL,
    "unit": "punto (Galileo's unit of length)",
    "table_height_punti": TABLE_PUNTI,
    "uncertainty_note": "the folio records no uncertainty; the book estimates it from the scatter of the points about d = A sqrt(h)",
    "columns": {"h_punti": "height of the start of the ball on the inclined plane, in punti",
                "d_punti": "distance of the landing point from the foot of the table, in punti"},
    "rows": len(H_PUNTI),
}


def table() -> str:
    lines = ["h_punti,d_punti"] + [f"{h},{d}" for h, d in zip(H_PUNTI, D_PUNTI)]
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(H_PUNTI) == len(D_PUNTI) == 5
    assert all(a < b for a, b in zip(H_PUNTI, H_PUNTI[1:])), "the heights grow"
    assert all(a < b for a, b in zip(D_PUNTI, D_PUNTI[1:])), "the distances grow"
    assert TABLE_PUNTI in H_PUNTI, "one start is at the height of the table"


def web():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "F116_V.HTM")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    text = " ".join(open(path, encoding="latin-1").read().split())
    for want in ("Folio 116 v", "828 * 800", "800 * 800", "1000 * 800"):
        assert want in text, f"the edition no longer has {want!r}"
    print(f"edition ok, sha256 {sha(path)[:16]}")


if __name__ == "__main__":
    checks()
    if "--web" in sys.argv:
        web()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "folio116v.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "folio116v.csv"), "w").write(table())
    json.dump(META, open(os.path.join(OUT, "meta.json"), "w"), indent=1)
    open(os.path.join(OUT, "meta.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(H_PUNTI)} runs, h from {H_PUNTI[0]} to {H_PUNTI[-1]} punti, d from {D_PUNTI[0]} to {D_PUNTI[-1]} punti")
