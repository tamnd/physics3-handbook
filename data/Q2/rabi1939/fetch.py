"""Write the extracts of the magnetic resonance of lithium and fluorine, Rabi and others (1939).

Source: I. I. Rabi, S. Millman, P. Kusch, J. R. Zacharias, "The Molecular Beam Resonance Method for Measuring Nuclear
Magnetic Moments", Physical Review 55, 526-535 (1939), doi:10.1103/PhysRev.55.526.
The points of figure 4 were read by eye on 2026-12-29 from a scan of the paper at 500 dots per inch. The numbers of
Table I and of the text were typed and read twice.

Run: python3 -I fetch.py           writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extracts against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
HEAD = "# Rabi et al. (1939), Phys. Rev. 55, 526: "

# steady field in gauss, beam at the detector in percent
CURVE = [
    (3313, 99.8), (3327, 99.7), (3341, 99.5), (3355, 96.3), (3361, 93.5), (3368, 82.3), (3373.5, 71.3), (3377, 63.7),
    (3382, 61.2), (3385, 62.3), (3389, 66.5), (3395, 75.2), (3402, 83.2), (3408, 90.2), (3421.5, 97.1), (3435, 99.5),
    (3457, 99.9), (3475, 99.9),
]
# nucleus, molecule, frequency in MHz, field in gauss
RESONANCES = [
    ("Li7", "LiCl", 5.611, 3399), ("Li7", "LiCl", 5.610, 3400), ("Li7", "LiCl", 6.587, 3992), ("Li7", "LiCl", 2.113, 1278),
    ("Li7", "LiCl", 5.552, 3383), ("Li7", "LiF", 5.621, 3401), ("Li7", "LiF", 6.580, 3981), ("Li7", "LiF", 3.517, 2133),
    ("Li7", "Li2", 3.056, 1862), ("Li7", "Li2", 3.084, 1879), ("Li7", "Li2", 3.129, 1907),
    ("Li6", "LiCl", 2.127, 3405), ("Li6", "LiCl", 2.127, 3400), ("Li6", "LiCl", 2.155, 3455), ("Li6", "LiCl", 2.155, 3446),
    ("Li6", "Li2", 1.714, 2742), ("Li6", "Li2", 1.714, 2744), ("Li6", "LiF", 2.193, 3506), ("Li6", "LiF", 2.193, 3501),
    ("F19", "NaF", 5.634, 1407), ("F19", "NaF", 5.634, 1409), ("F19", "NaF", 7.799, 1949), ("F19", "NaF", 7.799, 1953),
    ("F19", "NaF", 7.799, 1952), ("F19", "LiF", 4.204, 1053), ("F19", "LiF", 4.204, 1055),
]
APPARATUS = [
    ("magnet_A_length", 52, "cm", "the first magnet, bends the beam"),
    ("magnet_B_length", 58, "cm", "the last magnet, bends the beam back"),
    ("magnet_C_length", 10, "cm", "the steady field in the middle"),
    ("loop_length", 4, "cm", "two copper tubes inside the magnet C"),
    ("loop_field", 2, "gauss/ampere", "the alternating field between the tubes, about"),
    ("frequency", 5.585, "MHz", "figure 4"),
]


def table(title, names, rows) -> str:
    return "\n".join([HEAD + title, names] + [",".join(str(v) for v in row) for row in rows]) + "\n"


FILES = {
    "apparatus.csv": table("numbers of the text", "quantity,value,unit,place", APPARATUS),
    "curve.csv": table("beam at the detector near the resonance of Li7 in LiCl at 5.585 MHz, read from figure 4",
                       "field_gauss,beam_percent", CURVE),
    "resonances.csv": table("Table I, as printed", "nucleus,molecule,frequency_mhz,field_gauss", RESONANCES),
}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(CURVE) == 18 and all(a[0] < b[0] for a, b in zip(CURVE, CURVE[1:]))
    assert len(RESONANCES) == 26
    want = {"Li7": 1651, "Li6": 625, "F19": 3995}                    # 1e-6 times MHz per gauss, column 5 of Table I
    odd = [(f, h) for n, _, f, h in RESONANCES if abs(f / h * 1e6 / want[n] - 1) > 0.004]
    assert odd == [(5.552, 3383), (3.056, 1862), (3.084, 1879), (3.129, 1907)]          # see CITATION.md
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
