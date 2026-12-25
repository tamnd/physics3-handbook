"""Write the extract of the three values of kappa of Sinha and others (2010), the test of Born's rule with three slits.

Source: U. Sinha, C. Couteau, T. Jennewein, R. Laflamme and G. Weihs, "Ruling out multi-order interference in quantum
mechanics", Science 329, 418-421 (2010), doi:10.1126/science.1190545, caption of Fig. 3, in the arXiv version
1007.4193. The values were typed on 2026-12-25 and read twice. The text of the paper repeats the third uncertainty as
0.0120; the extract keeps 0.0119 of the caption.

Run: python3 -I fetch.py           writes extract/kappa.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILE = "kappa.csv"

# light source, detector, kappa, standard deviation
TABLE = [
    ("laser", "power meter", "0.0073", "0.0018"),
    ("attenuated laser", "photon counter", "0.0034", "0.0038"),
    ("heralded single photons", "photon counter", "0.0064", "0.0119"),
]


def text() -> str:
    out = ["# Sinha et al. (2010), Science 329, 418, Fig. 3: kappa at the central maximum of three slits",
           "source,detector,kappa,standard_deviation"]
    out += [",".join(str(v) for v in row) for row in TABLE]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    ratios = [float(k) / float(u) for _, _, k, u in TABLE]
    assert [f"{r:.1f}" for r in ratios] == ["4.1", "0.9", "0.5"]        # the distances from zero that the book prints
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
