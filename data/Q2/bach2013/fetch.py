"""Write the extract of the dimensions and conditions of the double-slit experiment of Bach and others (2013).

Source: R. Bach, D. Pope, S.-H. Liou and H. Batelaan, "Controlled double-slit electron diffraction", New Journal of
Physics 15, 033018 (2013), doi:10.1088/1367-2630/15/3/033018, sections 1 to 3 and the captions of figures 1 to 3.
The values were typed from the paper on 2026-12-25 and read twice. The paper prints no table of its counts: its curves
are normalized images, so the extract holds the apparatus and the numbers of electrons in the five pictures of the
build-up (figure 3), and no curve.

The paper gives 2.3e6 m for the mean distance between two electrons at 1 per second. An electron of 600 eV moves at
1.45e7 m/s, so the distance is 1.45e7 m; the extract keeps the printed value and the book uses its own.

Run: python3 -I fetch.py           writes extract/apparatus.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILE = "apparatus.csv"

H, ME, QE = 6.62607015e-34, 9.1093837139e-31, 1.602176634e-19      # SI, CODATA 2022
# quantity, value as printed, unit, place in the paper
TABLE = [
    ("electron_energy", 600, "eV", "section 2"),
    ("de_broglie_wavelength", 50, "pm", "section 2"),
    ("slit_width", 62, "nm", "section 2"),
    ("slit_distance_centre_to_centre", 272, "nm", "section 2"),
    ("slit_height", 4, "um", "section 2"),
    ("membrane_thickness", 100, "nm", "section 2"),
    ("gold_coat", 2, "nm", "section 2"),
    ("mask_opening_width", 4.5, "um", "section 2"),
    ("mask_distance_from_slits", 240, "um", "section 2"),
    ("detection_rate", 1, "1/s", "section 3"),
    ("mean_distance_between_electrons", 2.3e6, "m", "section 3"),
    ("system_length", 1, "m", "section 3"),
    ("diffraction_orders_seen", 5, "", "section 3"),
    ("electrons_picture_a", 2, "", "figure 3"),
    ("electrons_picture_b", 7, "", "figure 3"),
    ("electrons_picture_c", 209, "", "figure 3"),
    ("electrons_picture_d", 1004, "", "figure 3"),
    ("electrons_picture_e", 6235, "", "figure 3"),
]


def text() -> str:
    out = ["# Bach et al. (2013), New J. Phys. 15, 033018: apparatus and conditions as printed",
           "quantity,value,unit,place"]
    out += [",".join(str(v) for v in row) for row in TABLE]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    v = dict((row[0], row[1]) for row in TABLE)
    lam = H / math.sqrt(2 * ME * v["electron_energy"] * QE)
    assert abs(lam * 1e12 - v["de_broglie_wavelength"]) < 0.5          # the printed wavelength is h/p, rounded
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
