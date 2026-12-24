"""Write the extract of the excitation and emission spectra of the phosphor SrAl2O4:Eu2+,Dy3+ of Matsuzawa et al.
(1996), and check it.

Source: T. Matsuzawa, Y. Aoki, N. Takeuchi and Y. Murayama, "A new long phosphorescent phosphor with high brightness,
SrAl2O4:Eu2+,Dy3+", Journal of the Electrochemical Society 143, 2670-2673 (1996), doi:10.1149/1.1837067. The figure
is reproduced as Fig. 3 of K. Van den Eeckhout, P. F. Smet and D. Poelman, "Persistent luminescence in Eu2+-doped
compounds: a review", Materials 3, 2536-2566 (2010), doi:10.3390/ma3042536 (open access, CC BY 3.0). The values were
read on 2026-12-24 from the image of that figure in the review (771 by 560 pixels).

The figure plots the relative intensity (0 to 100) against the wavelength (200 to 700 nm). The excitation spectrum,
the glow at 520 nm against the wavelength of the light that charges the phosphor, runs from 247 nm to 452 nm; it is
flat near 85 from 260 to 305 nm, peaks at 100 near 363 nm and falls to 40 at 450 nm, where it ends. The emission
spectrum runs from 427 nm to 632 nm and peaks at 100 near 525 nm. The line was followed column by column on the image,
and the values were converted with the ticks of the axes (300, 400, 500 and 600 nm; 0, 50 and 100). One pixel is
0.8 nm and 0.26 of the intensity; the line is 5 to 9 pixels thick, so the values are good to about 2 nm and 2 in the
intensity, and to about 5 nm on the steep sides of the emission and at the end of the excitation curve. The review
gives the emission maximum as 520 nm and an afterglow of more than 30 hours.

Run: python3 -I fetch.py           writes the two files of extract/ and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("excitation.csv", "emission.csv")

# relative intensity at 250, 255, ..., 450 nm
EXCITATION = """
82.0 83.4 84.1 84.7 84.7 85.1 85.1 85.1 85.1 85.2 85.5 85.9 86.7 87.9 89.2 90.6 92.2 93.7 95.1 96.3 97.0 98.0 99.6
100.3 99.1 97.4 95.2 92.1 89.2 86.2 83.2 80.2 77.4 74.9 72.9 70.6 67.0 62.4 56.1 46.9 40.2
""".split()
# relative intensity at 430, 435, ..., 630 nm
EMISSION = """
5.8 5.8 6.1 6.6 7.4 8.8 10.8 13.8 18.5 24.6 33.8 44.9 57.5 68.4 76.9 84.8 92.2 96.6 98.9 100.1 98.6 95.0 90.2 84.6
79.0 73.0 67.4 61.5 56.1 51.0 45.5 40.9 36.7 32.2 28.6 25.4 22.6 20.7 18.7 17.0 15.6
""".split()


def text() -> dict[str, str]:
    head = ("# Matsuzawa, Aoki, Takeuchi and Murayama, J. Electrochem. Soc. 143, 2670 (1996), SrAl2O4:Eu2+,Dy3+, {}"
            " spectrum, read from Fig. 3 of Van den Eeckhout, Smet and Poelman, Materials 3, 2536 (2010) by"
            " data/Q1/matsuzawa1996/fetch.py; about 2 nm and 2 in the intensity")
    a = [head.format("excitation"), "wavelength_nm,relative_intensity"]
    a += [f"{250 + 5 * k},{v}" for k, v in enumerate(EXCITATION)]
    b = [head.format("emission"), "wavelength_nm,relative_intensity"]
    b += [f"{430 + 5 * k},{v}" for k, v in enumerate(EMISSION)]
    return {"excitation.csv": "\n".join(a) + "\n", "emission.csv": "\n".join(b) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(EXCITATION) == 41 and len(EMISSION) == 41
    ex = [float(v) for v in EXCITATION]
    em = [float(v) for v in EMISSION]
    # the excitation peaks near 365 nm, the emission near 525 nm, both at 100 within the reading
    assert 250 + 5 * ex.index(max(ex)) == 365 and abs(max(ex) - 100) < 1
    assert 430 + 5 * em.index(max(em)) == 525 and abs(max(em) - 100) < 1
    t = text()
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f in FILES if sums.get("extract/" + f) != sha(t[f])
               or open(os.path.join(OUT, f)).read() != t[f]]
        print("bad:", bad if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t[f])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        for f in FILES:
            fh.write(f"{sha(t[f])}  extract/{f}\n")
    print("wrote", ", ".join(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
