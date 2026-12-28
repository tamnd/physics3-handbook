"""Write the extracts of the beam of C70 molecules behind a slit, Nairz, Arndt and Zeilinger (2002).

Source: O. Nairz, M. Arndt and A. Zeilinger, "Experimental verification of the Heisenberg uncertainty principle for
fullerene molecules", Physical Review A 65, 032109 (2002), doi:10.1103/PhysRevA.65.032109, arXiv:quant-ph/0105061.
The paper prints no table. The points of figures 3 and 4 were read on 2026-12-28 from the drawing commands of the
arXiv version, and scaled with the marks of the axes. Two of them can be compared with the text: 17 um at a slit of
1.4 um, and 43 um at 0.07 um. The dimensions were typed from the text and read twice.

Run: python3 -I fetch.py           writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extracts against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
HEAD = "# Nairz et al. (2002), Phys. Rev. A 65, 032109: "

# width of the slit in um, full width at half maximum of the beam at the detector in um, its error in um
BEAM = [
    (0.067, 42.00, 5.88), (0.269, 22.45, 0.46), (0.479, 18.25, 0.23), (0.667, 17.55, 0.21), (1.371, 16.64, 0.23),
    (2.532, 16.97, 0.23), (3.633, 17.14, 0.23), (5.589, 18.79, 0.23), (7.642, 20.40, 0.23), (10.753, 24.57, 0.23),
    (13.547, 29.09, 0.23), (18.583, 40.11, 0.54),
]
# width of the slit in um, momentum spread in 1e-27 kg m/s (centre to first minimum of the pattern), its error
MOMENTUM = [
    (0.066, 9.54, 1.47), (0.266, 2.86, 0.17), (0.475, 1.19, 0.17), (0.665, 0.952, 0.17), (1.368, 0.357, 0.17),
    (2.527, 0.324, 0.17),
]
APPARATUS = [
    ("molecule_mass", 840, "u", "page 1"),
    ("oven_temperature", 900, "K", "page 1"),
    ("relative_spread_of_velocity", 0.6, "", "page 2"),
    ("first_slit_width", 10, "um", "page 2"),
    ("first_slit_to_second_slit", 1.13, "m", "page 2"),
    ("second_slit_to_detector", 1.33, "m", "page 2"),
    ("detector_width", 10, "um", "page 2"),
    ("detector_extra_width", 3.5, "um", "page 3"),
    ("slit_zero_error", 0.03, "um", "page 3"),
    ("slit_scale_error", 0.03, "", "page 3"),
]


def table(title, names, rows) -> str:
    return "\n".join([HEAD + title, names] + [",".join(str(v) for v in row) for row in rows]) + "\n"


FILES = {
    "apparatus.csv": table("apparatus as printed", "quantity,value,unit,place", APPARATUS),
    "beam.csv": table("width of the beam, read from figure 3", "slit_um,beam_fwhm_um,error_um", BEAM),
    "momentum.csv": table("momentum spread, read from figure 4", "slit_um,dp_1e-27_kg_m_s,error_1e-27_kg_m_s", MOMENTUM),
}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert min(BEAM, key=lambda r: r[1])[0] == 1.371                     # the narrowest beam is not at the narrowest slit
    assert all(0.7 < a * p / 0.6626 < 1.3 for a, p, _ in MOMENTUM)       # the product is near h (1e-33 J s)
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f, t in FILES.items() if sums.get("extract/" + f) != sha(t) or open(os.path.join(OUT, f)).read() != t]
        print("bad:", bad or "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f, t in FILES.items():
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t)
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        fh.write("".join(f"{sha(t)}  extract/{f}\n" for f, t in FILES.items()))
    print("wrote", ", ".join(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
