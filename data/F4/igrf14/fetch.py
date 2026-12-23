"""Fetch the IGRF-14 coefficients and check the table of them in extract/.

The International Geomagnetic Reference Field, 14th generation (IGRF-14), of the International Association of
Geomagnetism and Aeronomy (IAGA), gives the main field of the Earth as a sum of spherical harmonics, with Schmidt
semi-normalised Gauss coefficients g and h in nanotesla at the reference radius 6371.2 km. It has one set of
coefficients every five years from 1900.0 to 2025.0, to degree 10 up to 1995.0 and to degree 13 from 2000.0, and a
secular variation (SV) for 2025 to 2030 to degree 8, in nanotesla each year.

extract/igrf14-coefficients.csv  The coefficients, one row for each g or h of degree n and order m. The columns are
                                 kind (g or h), n, m, one column for each epoch from 1900.0 to 2025.0, and sv, the
                                 rate of change for 2025 to 2030. The values are those of the NCEI file, unchanged;
                                 a coefficient that a model does not have is 0, as in the file.

Use:
    python3 -I fetch.py DIR           download the coefficients into DIR (a new, empty directory) and check
    python3 -I fetch.py DIR --write   the same, and write extract/igrf14-coefficients.csv again

The program compares the SHA-256 of the coefficient file with SHA256SUMS and the table in extract/ with the file, and
checks the count of coefficients and the dipole coefficients of 2025.0.
"""

import csv
import hashlib
import os
import sys
import urllib.request

URL = "https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf14coeffs.txt"
NAME = "igrf14coeffs.txt"
HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "extract", "igrf14-coefficients.csv")
EPOCHS = [f"{1900 + 5 * k}.0" for k in range(26)]
FIELDS = ["kind", "n", "m", *EPOCHS, "sv"]


def sums():
    out = {}
    with open(os.path.join(HERE, "SHA256SUMS")) as f:
        for line in f:
            h, name = line.split()
            out[name] = h
    return out


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rows_of(path):
    """The rows of the coefficient file as dictionaries of strings, in the order of the file."""
    out = []
    with open(path) as f:
        for line in f:
            p = line.split()
            if not p or p[0] not in ("g", "h"):
                continue
            if len(p) != len(FIELDS):
                raise ValueError(f"a row with {len(p)} fields: {line!r}")
            out.append(dict(zip(FIELDS, p, strict=True)))
    return out


def main(folder, write=False):
    bad = 0
    path = os.path.join(folder, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    got = sha256(path)
    ok = got == sums()[NAME]
    bad += not ok
    print(f"{NAME}: sha256 {'matches' if ok else 'DIFFERS: ' + got}")
    rows = rows_of(path)
    if write:
        with open(TABLE, "w", newline="") as f:
            w = csv.DictWriter(f, FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print("wrote extract/igrf14-coefficients.csv")
    with open(TABLE, newline="") as f:
        mine = list(csv.DictReader(f))
    if mine != rows:
        print("extract/igrf14-coefficients.csv differs from the file")
        bad += 1
    if len(rows) != 195:
        print(f"{len(rows)} coefficients; IGRF to degree 13 has 195")
        bad += 1
    dip = {(r["kind"], r["n"], r["m"]): float(r["2025.0"]) for r in rows if r["n"] == "1"}
    if dip != {("g", "1", "0"): -29350.0, ("g", "1", "1"): -1410.3, ("h", "1", "1"): 4545.5}:
        print("the dipole coefficients of 2025.0 differ:", dip)
        bad += 1
    print("all checks pass" if not bad else f"{bad} checks fail")
    return bad


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] != "--write"):
        sys.exit(__doc__)
    sys.exit(1 if main(sys.argv[1], len(sys.argv) == 3) else 0)
