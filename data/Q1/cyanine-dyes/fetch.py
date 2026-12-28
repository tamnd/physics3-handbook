"""Write the extract of the absorption bands of cyanine dyes and polyenes used with the box model, and check it.

Sources:
- J. Autschbach, "Why the particle-in-a-box model works well for cyanine dyes but not for conjugated polyenes",
  J. Chem. Educ. 84, 1840-1845 (2007), doi 10.1021/ed084p1840, Table 1: the longest absorption wavelength of the
  symmetric cyanines Me2N-(CH=CH)k-CH=NMe2+ for k = 0 to 3, measured (taken there from M. Klessinger, Chemie in unserer
  Zeit 12, 1 (1978)) and computed with the box length L = [249(k + 1) + 567] pm.
- H. Kuhn, "A quantum-mechanical theory of light absorption of organic dyes and similar compounds", J. Chem. Phys.
  17, 1198-1212 (1949), doi 10.1063/1.1747143, Table I: the longest absorption wavelength of eight polyenes in hexane
  against the number j of double bonds, measured and computed by Kuhn with a periodic potential of depth 2.00 eV.
The values were copied from the printed tables on 2026-12-28. Kuhn gives angstroms; the extract gives nanometres.

Run: python3 -I fetch.py           writes extract/cyanines.csv, extract/polyenes.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

# Autschbach (2007), Table 1: k, n_HOMO, computed (nm), measured (nm)
CYANINES = [(0, 3, 314, 313), (1, 4, 416, 416), (2, 5, 518, 519), (3, 6, 621, 625)]

# Kuhn (1949), Table I: polyene, double bonds j, measured (angstrom), computed for V0 = 2.00 eV (angstrom)
POLYENES = [
    ("butadiene", 2, 2170, 2330), ("hexatriene", 3, 2600, 2820), ("octatetraene", 4, 3020, 3200),
    ("axerophtene", 5, 3460, 3500), ("anhydro vitamin A", 6, 3690, 3750), ("beta-carotene", 11, 4510, 4510),
    ("dehydro-beta-carotene", 12, 4750, 4610), ("dehydrolycopene", 15, 5040, 4860),
]


def table(head: str, cols: str, rows) -> str:
    return "\n".join([head, cols] + [",".join(str(x) for x in r) for r in rows]) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert [r[0] for r in CYANINES] == [0, 1, 2, 3] and all(r[1] == r[0] + 3 for r in CYANINES)
    assert [r[1] for r in POLYENES] == [2, 3, 4, 5, 6, 11, 12, 15]
    files = {
        "cyanines.csv": table("# J. Autschbach, J. Chem. Educ. 84, 1840 (2007), Table 1: symmetric cyanines"
                              " Me2N-(CH=CH)k-CH=NMe2+, written by data/Q1/cyanine-dyes/fetch.py; the number of pi"
                              " electrons is 2 n_homo; wavelengths in nm",
                              "k,n_homo,lambda_calc_nm,lambda_exp_nm", CYANINES),
        "polyenes.csv": table("# H. Kuhn, J. Chem. Phys. 17, 1198 (1949), Table I: polyenes in hexane, written by"
                              " data/Q1/cyanine-dyes/fetch.py; j is the number of double bonds; wavelengths in nm,"
                              " computed for V0 = 2.00 eV",
                              "polyene,double_bonds,lambda_exp_nm,lambda_calc_nm",
                              [(n, j, e / 10, c / 10) for n, j, e, c in POLYENES]),
    }
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f, t in files.items()
               if sums.get("extract/" + f) != sha(t) or open(os.path.join(OUT, f)).read() != t]
        print("bad:", bad or "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f, t in files.items():
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write("".join(f"{sha(t)}  extract/{f}\n" for f, t in files.items()))
    print("wrote", ", ".join(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
