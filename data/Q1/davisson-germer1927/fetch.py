"""Write the extract of the numbers of the electron diffraction experiment of Davisson and Germer (1927) and check it.

Source: C. Davisson and L. H. Germer, "Diffraction of Electrons by a Crystal of Nickel", Physical Review 30, 705-740
(1927), doi 10.1103/PhysRev.30.705. The numbers were read from the pages of the paper on 2026-12-25: Table I (the
"space lattice" beams in three azimuths), Table II (the "plane grating" beams near the surface) and the apparatus of
pages 707 to 710. The short letter in Nature 119, 558-560 (1927), doi 10.1038/119558a0, announced the results.

Table I gives for each beam the bombarding potential V in volts, the wavelength (150/V)^(1/2) in angstrom as printed,
the colatitude theta in degrees (the angle from the incident beam; "<20" where the beam lay inside 20 degrees, the
smallest angle the collector reaches), the intensity of the beam and the ratio of beam to background, both in the
arbitrary units of the paper. Table II gives for each grating beam the colatitude, the potential and the product
V^(1/2) sin(theta) as printed.

Run: python3 -I fetch.py           writes extract/lattice.csv, extract/grating.csv, extract/setup.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

# azimuth, V (volts), lambda (angstrom, printed), colatitude (degrees), intensity, beam/background
LATTICE = [
    ("111", "54", "1.67", "50", "1.0", "7.0"),
    ("111", "106", "1.19", "28", "0.4", "1.4"),
    ("111", "174", "0.928", "22", "2.0", "1.3"),
    ("111", "181", "0.910", "55", "0.7", "1.0"),
    ("111", "248", "0.778", "44", "1.0", "2.6"),
    ("111", "258", "0.762", "<20", "4.5", "1.8"),
    ("111", "343", "0.661", "34", "3.0", "1.5"),
    ("111", "347", "0.657", "62", "0.07", "0.3"),
    ("100", "65", "1.52", "44", "1.0", "7.0"),
    ("100", "126", "1.09", "28", "2.0", "3.8"),
    ("100", "160", "0.968", "60", "0.8", "5.7"),
    ("100", "190", "0.889", "20", "2.0", "1.3"),
    ("100", "230", "0.807", "46", "0.4", "1.2"),
    ("100", "292", "0.716", "<20", "7.0", "2.0"),
    ("100", "310", "0.695", "70", "0.15", "0.8"),
    ("100", "312", "0.693", "37", "1.5", "1.2"),
    ("100", "370", "0.636", "57", "0.15", "0.4"),
    ("110", "143", "1.024", "56", "0.2", "0.9"),
    ("110", "170", "0.940", "46", "0.1", "0.5"),
    ("110", "188", "0.893", "43", "0.3", "1.0"),
    ("110", "248", "0.778", "34", "0.45", "0.6"),
]

# azimuth, colatitude (degrees), V (volts), V^(1/2) sin(theta) as printed
GRATING = [
    ("100", "85", "32.0", "5.64"),
    ("100", "80", "33.0", "5.66"),
    ("100", "75", "35.0", "5.72"),
    ("100", "70", "36.0", "5.64"),
    ("100", "65", "38.5", "5.63"),
    ("100", "60", "42.5", "5.65"),
    ("111", "85", "32.5", "5.68"),
    ("111", "80", "34.0", "5.75"),
    ("111", "75", "35.0", "5.72"),
    ("111", "70", "36.5", "5.68"),
    ("111", "65", "35.0", "5.37"),
    ("110", "85", "97.5", "9.83"),
    ("110", "80", "100.0", "9.85"),
    ("110", "75", "103.5", "9.83"),
    ("110", "70", "108.0", "9.77"),
    ("110", "65", "112.5", "9.62"),
]

# quantity, value, unit
SETUP = [
    ("target size", "8 x 5 x 3", "mm"),
    ("target face", "{111} planes of a single nickel crystal", ""),
    ("incidence", "normal", ""),
    ("gun aperture diameter", "1", "mm"),
    ("gun to target", "7", "mm"),
    ("collector outer opening diameter", "1.0", "mm"),
    ("collector inner opening diameter", "2.0", "mm"),
    ("target to collector opening", "11", "mm"),
    ("colatitude range", "20 to 90", "degree"),
    ("54 V beam colatitude", "50", "degree"),
    ("54 V beam first seen", "40", "V"),
    ("54 V beam still strong", "64", "V"),
    ("angular width of the 54 V beam", "25", "degree"),
]


def table(head: str, cols: str, rows) -> str:
    return "\n".join([head, cols] + [",".join(r) for r in rows]) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(LATTICE) == 21 and len(GRATING) == 16
    for _, v, lam, *_ in LATTICE:
        assert abs(math.sqrt(150 / float(v)) - float(lam)) < 0.004, v
    for _, t, v, p in GRATING:
        assert abs(math.sqrt(float(v)) * math.sin(math.radians(float(t))) - float(p)) < 0.01, (t, v)
    files = {
        "lattice.csv": table("# Davisson and Germer, Phys. Rev. 30, 705 (1927), Table I: the space lattice beams of the"
                             " nickel crystal, written by data/Q1/davisson-germer1927/fetch.py; V in volts, lambda ="
                             " (150/V)^(1/2) in angstrom as printed, colatitude in degrees (<20 inside the smallest"
                             " angle of the collector), intensity and beam/background in arbitrary units",
                             "azimuth,V,lambda_angstrom,colatitude_deg,intensity,beam_to_background", LATTICE),
        "grating.csv": table("# Davisson and Germer, Phys. Rev. 30, 705 (1927), Table II: the plane grating beams near"
                             " the surface, written by data/Q1/davisson-germer1927/fetch.py; colatitude in degrees,"
                             " V in volts, V^(1/2) sin(theta) as printed",
                             "azimuth,colatitude_deg,V,sqrtV_sin_printed", GRATING),
        "setup.csv": table("# Davisson and Germer, Phys. Rev. 30, 705 (1927), pages 707 to 711: the apparatus and the"
                           " 54 V beam, written by data/Q1/davisson-germer1927/fetch.py",
                           "quantity,value,unit", SETUP),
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
