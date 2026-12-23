"""Fetch NBS Circular 514 and write the extract of the dielectric constants of eleven liquids.

Source: A. A. Maryott and E. R. Smith, "Table of dielectric constants of pure liquids", National Bureau of Standards
Circular 514 (1951), a work of the United States government. The scan is on the NIST server, nvlpubs.nist.gov.
Fetched on 2026-12-20.

The circular gives the static dielectric constant (the relative permittivity, kappa in the book) of each liquid.
Part A, "Standard liquids" (printed page 1), gives kappa at 20 C and at 25 C for eight liquids that serve to calibrate
a cell. Part C, "Organic liquids", gives the chosen value of each liquid at one temperature. The extract takes:
  - the eight liquids of Part A, both temperatures;
  - ethanol (24.30 at 25 C, printed page 8), acetone (20.7 at 25 C, printed page 10; the last digit of the printed
    20.70 is a small subscript, a digit of less weight, so the extract keeps 20.7) and glycerol (42.5 at 25 C,
    printed page 11) from Part C.
The values are typed below from the page images. The text layer of the scan comes from OCR and has errors, so the
script checks each typed value against the text of one page where the OCR has it right (pdftotext, if installed).
The value of benzene at 20 C reads "2.2811" on the page of Part A, so it is checked on printed page 18 (Part C), which
gives the same 2.284.

The column "polar" says whether the molecule has a permanent dipole moment. Cyclohexane, carbon tetrachloride and
benzene have none, by the symmetry of the molecule; the other eight have one.

Run: python fetch.py  (standard library only). The PDF goes to a cache outside the repository
($XDG_CACHE_HOME/physics3/maryott1951). The script checks the SHA-256 of the PDF and the values, writes
extract/kappa.csv and then SHA256SUMS (of the extract).
"""
import csv
import hashlib
import os
import shutil
import subprocess
import urllib.request

URL = "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular514.pdf"
PDF_SHA256 = "cb3fa9239fd977d7fa85389fbc219baea69667d5cc7c9e5382b09157fda40683"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "maryott1951")
OUT = os.path.join(HERE, "extract")
SHIFT = 8  # PDF page = printed page + 8

# liquid, formula, polar, kappa at 20 C ("" if not taken), kappa at 25 C, printed page of the check of each value
ROWS = [
    ("cyclohexane", "C6H12", "no", "2.023", "2.015", 1, 1),
    ("carbon tetrachloride", "CCl4", "no", "2.238", "2.228", 1, 1),
    ("benzene", "C6H6", "no", "2.284", "2.274", 18, 1),
    ("chlorobenzene", "C6H5Cl", "yes", "5.708", "5.621", 1, 1),
    ("1,2-dichloroethane", "C2H4Cl2", "yes", "10.65", "10.36", 1, 1),
    ("acetone", "C3H6O", "yes", "", "20.7", None, 10),
    ("ethanol", "C2H6O", "yes", "", "24.30", None, 8),
    ("methanol", "CH4O", "yes", "33.62", "32.63", 1, 1),
    ("nitrobenzene", "C6H5NO2", "yes", "35.74", "34.82", 1, 1),
    ("glycerol", "C3H8O3", "yes", "", "42.5", None, 11),
    ("water", "H2O", "yes", "80.37", "78.54", 1, 1),
]


def fetch():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "nbscircular514.pdf")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    print("pdf sha256", digest)
    assert digest == PDF_SHA256, "the PDF differs from the one the values were typed from"
    return path


def check_text(path):
    if not shutil.which("pdftotext"):
        print("pdftotext not found: the typed values are not checked against the PDF")
        return
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout
    pages = text.split("\f")
    for name, _, _, k20, k25, p20, p25 in ROWS:
        for value, page in ((k20, p20), (k25, p25)):
            if not value:
                continue
            check = value[:-1] if name == "acetone" else value
            assert check in pages[page + SHIFT - 1], (name, value, page)
    print("all", sum(bool(r[3]) + bool(r[4]) for r in ROWS), "values match the text of their pages")


def main():
    check_text(fetch())
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "kappa.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["liquid", "formula", "polar", "kappa_20C", "kappa_25C", "part", "page_printed"])
        for name, formula, polar, k20, k25, _, p25 in ROWS:
            w.writerow([name, formula, polar, k20, k25, "A" if p25 == 1 else "C", p25])
    names = ["extract/kappa.csv"]
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for n in names:
            f.write(hashlib.sha256(open(os.path.join(HERE, n), "rb").read()).hexdigest() + "  " + n + "\n")
    print("wrote", ", ".join(names), "and SHA256SUMS")


if __name__ == "__main__":
    main()
