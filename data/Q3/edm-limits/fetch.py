"""Write the extract of the measured electric dipole moments of the electron, from the table of the Particle Data Group.

Source: Particle Data Group, "Review of Particle Physics", listing of the electron, electric dipole moment (data block S003EDM of
pdglive.lbl.gov), edition of 2026, read on 2026-12-29. The unit is 1e-28 e cm. The second error is that of the apparatus. It is left
empty where the listing gives one error only. The entry of 1968 is a limit without a value and is left out.

Run: python3 -I fetch.py           writes extract/electron.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILE = "electron.csv"

# year, first author, what was measured, value, error, second error, in 1e-28 e cm
TABLE = [
    ("1970", "Player and Sandars", "Xe atom", "7000", "22000", ""),
    ("1989", "Murthy", "Cs atom", "-150", "550", "150"),
    ("1990", "Abdullah", "Tl atom", "-27", "83", ""),
    ("1994", "Commins", "Tl atom", "18", "12", "10"),
    ("2002", "Regan", "Tl atom", "6.9", "7.4", ""),
    ("2011", "Hudson", "YbF molecule", "-2.4", "5.7", "1.5"),
    ("2014", "Baron", "ThO molecule", "-0.21", "0.37", "0.25"),
    ("2017", "Cairncross", "HfF+ molecule", "0.09", "0.77", "0.17"),
    ("2018", "Andreev", "ThO molecule", "0.043", "0.031", "0.026"),
    ("2023", "Roussy", "HfF+ molecule", "-0.013", "0.020", "0.006"),
]


def text() -> str:
    out = ["# Electric dipole moment of the electron, Particle Data Group listing S003EDM (2026), in 1e-28 e cm", "year,first_author,system,value,error,error_apparatus"]
    out += [",".join(row) for row in TABLE]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    for _, _, _, v, a, b in TABLE:
        assert abs(float(v)) < 2 * (float(a) ** 2 + float(b or 0) ** 2) ** 0.5      # every value agrees with zero
    t = text()
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = sums.get("extract/" + FILE) != sha(t) or open(os.path.join(OUT, FILE)).read() != t
        print("bad:", [FILE] if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, FILE), "w") as fh:
        fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write(f"{sha(t)}  extract/{FILE}\n")
    print("wrote", FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
