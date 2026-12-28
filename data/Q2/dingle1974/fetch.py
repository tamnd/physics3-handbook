"""Write the extract of the absorption peaks of thin layers of gallium arsenide, Dingle and others (1974).

Source: R. Dingle, W. Wiegmann and C. H. Henry, "Quantum States of Confined Carriers in Very Thin
AlxGa1-xAs-GaAs-AlxGa1-xAs Heterostructures", Physical Review Letters 33, 827-830 (1974),
doi:10.1103/PhysRevLett.33.827, absorption spectra at 2 K. The paper prints curves and no table. The energies were
read by eye on 2026-12-26 from a redrawn copy of the curves in a book chapter on the web (fiberoptics4sale.com), not
from the paper itself. The axis of that copy is linear in the wavelength. The reading error is about 0.002 eV.

Run: python3 -I fetch.py           writes extract/peaks.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILE = "peaks.csv"

# thickness of the layer in nm, number of the peak from below, energy in eV
TABLE = [
    ("400", "1", "1.513"),
    ("21", "1", "1.517"),
    ("21", "2", "1.546"),
    ("21", "3", "1.592"),
    ("21", "4", "1.651"),
    ("14", "1", "1.529"),
    ("14", "2", "1.588"),
    ("14", "3", "1.679"),
]


def text() -> str:
    out = ["# Dingle et al. (1974), Phys. Rev. Lett. 33, 827: absorption peaks at 2 K, from a redrawn figure",
           "thickness_nm,peak,energy_eV"]
    out += [",".join(row) for row in TABLE]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    first = {t: min(float(e) for u, _, e in TABLE if u == t) for t, _, _ in TABLE}
    assert first["14"] > first["21"] > first["400"]                   # a thinner layer absorbs first at a higher energy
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
