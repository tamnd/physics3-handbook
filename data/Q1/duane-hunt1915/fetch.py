"""Write the extract of the table of Duane and Hunt (1915), the shortest wavelength of X-rays at six voltages.

Source: W. Duane and F. L. Hunt, "On X-ray wave-lengths", Physical Review 6, 166-172 (1915),
doi:10.1103/PhysRev.6.166, the table on page 169. The values were typed from a scan of the issue at the Internet
Archive (sim_physical-review_1915-08_6_2, page 169) on 2026-12-22 and read twice against the scan.

Duane and Hunt reflected the X-rays of the tungsten target of a Coolidge tube from the cleavage planes of calcite,
set the spectrometer at a fixed glancing angle theta_0, and raised the voltage of a storage battery until the
ionization chamber first saw rays: the least voltage V_0 for the wavelength lambda_0. They used
lambda = 2 a sin(theta) with a = 3.04e-8 cm for calcite (from Bragg), e = 4.71e-10 esu, and they added a correction of
2.5 minutes of arc to theta_0 for the width of the slit and of the source when they computed h; the printed lambda_0
and nu_0 are without it. The columns are V_0 (volts), theta_0 (degrees), lambda_0 (1e-8 cm), nu_0 (1e18 Hz) and h
(1e-27 erg s), as printed.

Run: python3 -I fetch.py           writes extract/duane-hunt.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILE = "duane-hunt.csv"

# The table of page 169: V_0 (volts), theta_0 (degrees), lambda_0 (1e-8 cm), nu_0 (1e18 Hz), h (1e-27 erg s)
TABLE = [
    (39150, "2.90", ".307", "9.77", "6.39"),
    (37950, "3.00", ".318", "9.44", "6.41"),
    (34900, "3.25", ".345", "8.69", "6.38"),
    (32250, "3.50", ".371", "8.08", "6.34"),
    (28400, "4.00", ".425", "7.06", "6.37"),
    (25000, "4.60", ".486", "6.18", "6.44"),
]
A_CALCITE = 3.04e-8         # cm, the spacing that Duane and Hunt used
E_ESU = 4.71e-10            # esu, their charge of the electron
CORR = 2.5 / 60             # degrees, their correction of theta_0


def text() -> str:
    out = ["V0_volts,theta0_deg,lambda0_1e-8cm,nu0_1e18Hz,h_1e-27ergs"]
    out += [f"{v},{t},0{lam},{nu},{h}" for v, t, lam, nu, h in TABLE]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    for v, t, lam, nu, h in TABLE:
        lam_c = 2 * A_CALCITE * math.sin(math.radians(float(t))) * 1e8
        assert abs(lam_c - float(lam)) < 0.003, (v, lam_c, lam)
        assert abs(2.9979e10 / (float(lam) * 1e-8) / 1e18 / float(nu) - 1) < 0.004, (v, nu)
        lam_k = 2 * A_CALCITE * math.sin(math.radians(float(t) + CORR))
        h_c = E_ESU * v / 299.79 / (2.9979e10 / lam_k) * 1e27
        assert abs(h_c / float(h) - 1) < 0.006, (v, h_c, h)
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
