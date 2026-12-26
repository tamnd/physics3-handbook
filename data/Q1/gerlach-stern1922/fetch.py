"""Write the extract of the numbers of the Stern-Gerlach experiment (1922) and check it.

Sources: W. Gerlach and O. Stern, "Der experimentelle Nachweis der Richtungsquantelung im Magnetfeld", Zeitschrift
fuer Physik 9, 349-352 (1922), doi 10.1007/BF01326983, read in the English translation of M. Bauer, arXiv:2301.11343
(2023), which keeps the wording and the numbers of the original. The oven temperature of 1323 K is from W. Gerlach
and O. Stern, Annalen der Physik 379, 673-699 (1924), as quoted by F. Mostafaeipour and co-workers, arXiv:2408.14530
(2024). The four values of the field gradient are those that Gerlach and Stern measured near the knife edge and gave in
"Das magnetische Moment des Silberatoms", Zeitschrift fuer Physik 9, 353-355 (1922), doi 10.1007/BF01326984. They were
read on 2026-12-24 from the black crosses of Fig. 4 of Mostafaeipour and co-workers, page 4 of the arXiv PDF rendered
at 600 dots per inch, where 0.1 mm is 350.7 pixels and 1 T/mm is 205.5 pixels. The centre of each cross was found by
a program that groups the dark pixels; the reading error is about 0.003 mm in the distance and 0.02 T/mm in the
gradient. The cross at 0.2 mm touches a dash of a drawn curve, so its centre was taken from its upper edge.

The distance is measured from the tip of the knife edge, along the field, towards the groove of the other pole.

Run: python3 -I fetch.py           writes extract/setup.csv, extract/gradient.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

# quantity, value, unit, source
SETUP = [
    ("oven hole area", "1", "mm2", "gerlach1922"),
    ("oven hole to first aperture", "2.5", "cm", "gerlach1922"),
    ("first aperture area", "0.003", "mm2", "gerlach1922"),
    ("first aperture to slit", "3.3", "cm", "gerlach1922"),
    ("slit length", "0.8", "mm", "gerlach1922"),
    ("slit width smallest", "0.03", "mm", "gerlach1922"),
    ("slit width largest", "0.04", "mm", "gerlach1922"),
    ("knife edge length", "3.5", "cm", "gerlach1922"),
    ("pressure", "1e-5", "mmHg", "gerlach1922"),
    ("exposure without field", "4.5", "h", "gerlach1922"),
    ("trace without field length", "1.1", "mm", "gerlach1922"),
    ("trace without field width smallest", "0.06", "mm", "gerlach1922"),
    ("trace without field width largest", "0.10", "mm", "gerlach1922"),
    ("exposure with field", "8", "h", "gerlach1922"),
    ("trace with field length", "1.1", "mm", "gerlach1922"),
    ("trace with field width a", "0.11", "mm", "gerlach1922"),
    ("trace with field width b", "0.20", "mm", "gerlach1922"),
    ("oven temperature", "1323", "K", "gerlach1924 via mostafaeipour2024"),
]

# distance from the knife edge in mm, field gradient in T/mm
GRADIENT = [("0.150", "2.35"), ("0.201", "1.81"), ("0.300", "1.36"), ("0.400", "1.12")]


def setup() -> str:
    out = ["# Gerlach and Stern, Z. Phys. 9, 349 (1922), and the oven temperature of Ann. Phys. 379, 673 (1924):"
           " the apparatus and the traces on the glass plate, written by data/Q1/gerlach-stern1922/fetch.py",
           "quantity,value,unit,source"]
    out += [",".join(r) for r in SETUP]
    return "\n".join(out) + "\n"


def gradient() -> str:
    out = ["# Gerlach and Stern, Z. Phys. 9, 353 (1922): the field gradient near the knife edge, read from Fig. 4 of"
           " Mostafaeipour et al., arXiv:2408.14530 by data/Q1/gerlach-stern1922/fetch.py; distance in mm (about"
           " 0.003 mm), gradient in T/mm (about 0.02 T/mm)",
           "distance_mm,gradient_T_per_mm"]
    out += [",".join(r) for r in GRADIENT]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(SETUP) == 18 and len({r[0] for r in SETUP}) == 18
    d = [float(x) for x, _ in GRADIENT]
    g = [float(y) for _, y in GRADIENT]
    assert d == sorted(d) and g == sorted(g, reverse=True)
    # about 10 T/cm near the edge, the value Friedrich and Herschbach (2003) give
    assert 1.0 < min(g) and max(g) < 2.5
    files = {"setup.csv": setup(), "gradient.csv": gradient()}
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
