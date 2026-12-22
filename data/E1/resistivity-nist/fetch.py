"""Fetch the sources of the resistivity-nist data set and check it.

Three reviews of the Journal of Physical and Chemical Reference Data,
which NIST gives as free reprints of its Standard Reference Data:

  R. A. Matula, "Electrical resistivity of copper, gold, palladium, and
  silver", J. Phys. Chem. Ref. Data 8, 1147-1298 (1979),
  doi:10.1063/1.555614.
  P. D. Desai, T. K. Chu, H. M. James and C. Y. Ho, "Electrical
  resistivity of selected elements", J. Phys. Chem. Ref. Data 13,
  1069-1096 (1984), doi:10.1063/1.555723.
  P. D. Desai, H. M. James and C. Y. Ho, "Electrical resistivity of
  aluminum and manganese", J. Phys. Chem. Ref. Data 13, 1131-1172
  (1984), doi:10.1063/1.555725.

The files in extract/ are a hand transcription of the recommended values
of the solid metals, corrected for thermal expansion:

  copper.csv     Matula 1979, Table 2 (page 1161), total resistivity of
                 annealed copper of purity 99.999 percent, 1 K to the
                 melting point 1357.6 K.
  tungsten.csv   Desai et al. 1984, Table 5 (page 1094), tungsten of
                 purity 99.99 percent, 100 K to 3600 K.
  aluminium.csv  Desai, James and Ho 1984, Table 1 (page 1134),
                 aluminium of purity 99.99 percent, 100 K to 900 K.

Columns: T_K is the temperature in kelvin, rho_1e-8_ohm_m the
resistivity in units of 1e-8 ohm m, and u_percent the uncertainty that
the text of each review states for that range of temperature, in
percent. Matula states 0 below 10 K, 3 to 100 K, 1 to 250 K, 0.5 to
350 K, 1 to 500 K and 4 above 500 K. Desai et al. state for tungsten 5
below 100 K, 3 from 100 K to 300 K, 2 from 300 K to 2500 K and 3 above,
and for aluminium 1 below 400 K and 2 from 400 K to the melting point.
The value of tungsten at 700 K was read from the page image, because
the text layer of the scan is damaged there.

Use:
    python3 -I fetch.py DIR

The program downloads the three PDFs into DIR (a new, empty directory),
checks their SHA-256 against SHA256SUMS and then runs the checks of the
extract. The PDFs are not in the repository.

Checks (on the extract only): the checksums of the CSV files; the
temperature and the resistivity grow down each table; the values of
log(rho) against log(T) have no step (the slope between two rows changes
by less than a factor 3 from one pair of rows to the next, above 20 K).
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

BASE = "https://srd.nist.gov/jpcrdreprint/"
PDFS = ("1.555614.pdf", "1.555723.pdf", "1.555725.pdf")
TABLES = ("extract/copper.csv", "extract/tungsten.csv", "extract/aluminium.csv")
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


def check_extract():
    bad = 0
    want = sums()
    for name in TABLES:
        if sha256(os.path.join(HERE, name)) != want[name]:
            print("checksum differs:", name)
            bad += 1
        with open(os.path.join(HERE, name)) as f:
            rows = [(float(r["T_K"]), float(r["rho_1e-8_ohm_m"])) for r in csv.DictReader(f)]
        for (t0, r0), (t1, r1) in zip(rows, rows[1:]):
            if t1 <= t0 or r1 < r0:
                print(name, "not growing at", t1)
                bad += 1
        hot = [(math.log(t), math.log(r)) for t, r in rows if t > 20]
        slopes = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(hot, hot[1:])]
        for s0, s1, (lt, _) in zip(slopes, slopes[1:], hot[1:]):
            if not 1 / 3 < s1 / s0 < 3:
                print(name, "step in the slope near", round(math.exp(lt)), "K")
                bad += 1
        print(name, len(rows), "rows")
    return bad


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    want = sums()
    for name in PDFS:
        pdf = os.path.join(out, name)
        if not os.path.exists(pdf):
            req = urllib.request.Request(BASE + name, headers={"User-Agent": "Mozilla/5.0 (data check)"})
            with urllib.request.urlopen(req) as r, open(pdf, "wb") as f:
                f.write(r.read())
        if sha256(pdf) != want[name]:
            print(name, "differs from the checked copy; compare the tables by hand")
    return 1 if check_extract() else 0


if __name__ == "__main__":
    sys.exit(main())
