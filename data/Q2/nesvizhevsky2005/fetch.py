"""Write the extracts of the neutrons in a slit over a mirror, Nesvizhevsky et al. (2005).

Source: V. V. Nesvizhevsky et al., "Study of the neutron quantum states in the gravity field", European Physical
Journal C 40, 479-491 (2005), doi:10.1140/epjc/s2005-02135-y, arXiv:hep-ph/0502081.
The paper prints no table. The points of figure 12 were read on 2026-12-29 from the drawing commands of the arXiv
version, and scaled with the marks of the axes. Other numbers were typed from the text and read twice.

Run: python3 -I fetch.py           writes extract/*.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extracts against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
HEAD = "# Nesvizhevsky et al. (2005), Eur. Phys. J. C 40, 479: "

# height of the slit in um, neutrons per second behind it, error of the rate
RATES = [
    (9.00, 0.00034, 0.00068), (10.30, 0.00050, 0.00068), (11.39, 0.00034, 0.00068), (12.40, 0.00092, 0.00068),
    (13.50, 0.00103, 0.00068), (14.50, 0.00198, 0.00068), (15.50, 0.00312, 0.00068), (16.51, 0.00560, 0.00068),
    (17.51, 0.00844, 0.00068), (18.50, 0.01315, 0.00072), (19.41, 0.01745, 0.00086), (20.40, 0.01936, 0.00089),
    (21.31, 0.02586, 0.00106), (22.30, 0.02669, 0.00105), (23.30, 0.03031, 0.00112), (24.21, 0.03410, 0.00122),
    (25.10, 0.04001, 0.00131), (26.00, 0.04600, 0.00143), (27.00, 0.05137, 0.00146), (28.01, 0.05384, 0.00150),
    (28.90, 0.05715, 0.00154), (29.80, 0.06232, 0.00162),
]
APPARATUS = [
    ("mirror_length", 12, "cm", "section 2.2"),
    ("scatterer_length", 10, "cm", "section 2.2"),
    ("horizontal_speed", 4.9, "m/s", "figure 12"),
    ("scatterer_roughness", 0.7, "um", "section 2.2"),
    ("background", 0.0006, "1/s", "figure 12 between the lines at 0.0005 and 0.0007"),
    ("height_1_measured", 12.2, "um", "conclusion; errors 1.8 systematic and 0.7 statistical"),
    ("height_2_measured", 21.6, "um", "conclusion; errors 2.2 systematic and 0.7 statistical"),
    ("height_1_theory", 13.7, "um", "equation 7"),
    ("height_2_theory", 24.0, "um", "equation 7"),
]


def table(title, names, rows) -> str:
    return "\n".join([HEAD + title, names] + [",".join(str(v) for v in row) for row in rows]) + "\n"


FILES = {
    "apparatus.csv": table("numbers as printed", "quantity,value,unit,place", APPARATUS),
    "rates.csv": table("neutrons per second behind the slit, read from figure 12", "slit_um,rate_per_s,error_per_s", RATES),
}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(RATES) == 22 and all(a[0] < b[0] for a, b in zip(RATES, RATES[1:]))
    assert all(r < 0.0011 for h, r, _ in RATES if h < 13.7)          # below the first level only the background is left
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
