"""Fetch the source of the petit-dulong-1819 data set and check it.

A. T. Petit and P. L. Dulong, "Recherches sur quelques points importans de
la Theorie de la Chaleur", Annales de Chimie et de Physique 10, 395-413
(1819). The table is on page 403 of the volume, page 9 of the PDF below.
The volume is also on Gallica, record ark:/12148/bpt6k6570892b; Gallica
refuses requests from scripts, so the program takes the scan from a copy
of the article by itself.

The file in extract/ is a hand transcription of the table of page 403:

  table.csv  13 elements. name is the French name as printed, symbol is the
             modern symbol. c_water1 is the specific heat with that of water
             taken as 1 (footnote 1 of the table), weight_O1 the relative
             weight of the atom with that of oxygen taken as 1 (footnote 2),
             and product the printed product of the two. The decimal commas
             of the print are written as points.

Use:
    python3 -I fetch.py DIR

The program downloads the PDF into DIR (a new, empty directory), checks its
SHA-256 against SHA256SUMS and then runs the checks of the extract. The PDF
is not in the repository.

Consistency check (it runs on the extract only): for each row the product
c_water1 * weight_O1 must agree with the printed product to the printed
digits. The two factors are rounded, so the program allows half a unit of
the last digit of each, carried through the product, and half a unit of the
last digit of the product. A row that fails is printed. One row fails, and
the extract keeps the printed values: for platinum 0.0314 * 11.16 = 0.3504,
while the table prints 0.3740.
"""

import csv
import hashlib
import os
import sys
import urllib.request

URL = "https://gilles.montambaux.com/files/histoire-physique/Dulong-Petit-1819.pdf"
PDF = "Dulong-Petit-1819.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))


def sums():
    out = {}
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            h, name = line.split()
            out[name] = h
    return out


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 16), b""):
            h.update(block)
    return h.hexdigest()


def half_unit(s):
    """Half a unit of the last printed digit of the number s."""
    return 0.5 * 10.0 ** -len(s.split(".")[1]) if "." in s else 0.5


def check_extract():
    bad = 0
    if sha256(os.path.join(HERE, "extract/table.csv")) != sums()["extract/table.csv"]:
        print("checksum differs: extract/table.csv")
        bad += 1
    with open(os.path.join(HERE, "extract/table.csv")) as f:
        rows = list(csv.DictReader(f))
    flagged = []
    for r in rows:
        c, a, p = float(r["c_water1"]), float(r["weight_O1"]), float(r["product"])
        tol = half_unit(r["c_water1"]) * a + half_unit(r["weight_O1"]) * c + half_unit(r["product"])
        if abs(c * a - p) > tol:
            print(r["name"], ": c * weight =", round(c * a, 4), "but the table prints", r["product"])
            flagged.append(r["symbol"])
    prods = [float(r["product"]) for r in rows]
    print(len(rows), "rows; mean of the printed products", round(sum(prods) / len(prods), 4))
    if len(rows) != 13 or flagged != ["Pt"]:
        bad += 1
    return bad


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    pdf = os.path.join(out, PDF)
    if not os.path.exists(pdf):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req) as r, open(pdf, "wb") as f:
            f.write(r.read())
    if sha256(pdf) != sums()[PDF]:
        print("the PDF differs from the checked copy; compare the table by hand")
    return 1 if check_extract() else 0


if __name__ == "__main__":
    sys.exit(main())
