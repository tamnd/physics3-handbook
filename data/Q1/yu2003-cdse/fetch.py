"""Write the extract of the sizing curve of cadmium selenide dots of Yu and co-workers (2003), and check it.

Source: W. W. Yu, L. Qu, W. Guo and X. Peng, "Experimental Determination of the Extinction Coefficient of CdTe, CdSe,
and CdS Nanocrystals", Chem. Mater. 15, 2854-2860 (2003), doi 10.1021/cm034081k. The authors measured the diameter
of dots of many sizes under a transmission electron microscope and fitted the diameter D (nm) of a CdSe dot as a
polynomial of fourth order in the wavelength lambda (nm) of its first absorption peak:
    D = 1.6122e-9 lambda^4 - 2.6575e-6 lambda^3 + 1.6242e-3 lambda^2 - 0.4277 lambda + 41.57.
The coefficients were copied from the paper on 2026-12-28. The table of diameters is computed from the polynomial
every 10 nm from 470 to 640 nm, the range of the first peaks used in the book; it is not a set of measured points.

Run: python3 -I fetch.py           writes extract/coefficients.csv, extract/sizing.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

# power of lambda (nm), coefficient (nm per nm^power)
COEF = [(4, "1.6122e-9"), (3, "-2.6575e-6"), (2, "1.6242e-3"), (1, "-0.4277"), (0, "41.57")]


def diameter(lam: float) -> float:
    return sum(float(c) * lam ** p for p, c in COEF)


def table(head: str, cols: str, rows) -> str:
    return "\n".join([head, cols] + [",".join(str(x) for x in r) for r in rows]) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert f"{diameter(550):.2f}" == "3.04" and f"{diameter(470):.2f}" == "2.10"
    sizing = [(lam, f"{diameter(lam):.3f}") for lam in range(470, 641, 10)]
    files = {
        "coefficients.csv": table("# W. W. Yu, L. Qu, W. Guo and X. Peng, Chem. Mater. 15, 2854 (2003): the fit of the"
                                  " diameter D (nm) of CdSe dots against the wavelength lambda (nm) of the first"
                                  " absorption peak, D = sum of coefficient * lambda^power, written by"
                                  " data/Q1/yu2003-cdse/fetch.py", "power,coefficient", COEF),
        "sizing.csv": table("# Diameters computed from the fit of Yu et al. (2003) for CdSe, not measured points,"
                            " written by data/Q1/yu2003-cdse/fetch.py; wavelength in nm, diameter in nm",
                            "lambda_nm,diameter_nm", sizing),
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
