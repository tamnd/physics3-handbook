"""Write the extract of the peak positions in Fig. 4 of Compton (1923), the spectra of molybdenum K-alpha rays
scattered by graphite at 45, 90 and 135 degrees.

Source: A. H. Compton, "The spectrum of scattered X-rays", Physical Review 22, 409-413 (1923),
doi:10.1103/PhysRev.22.409, Fig. 4 on page 411. The paper prints no table of its data. The positions below were read
by eye on 2026-12-22 from a scan of the issue at the Internet Archive (sim_physical-review_1923-11_22_5, the page
with Fig. 4), and each was read twice.

Fig. 4 has four panels, one above the other: the primary ray (A) and the rays scattered at 45 (B), 90 (C) and 135
degrees (D). Each panel plots the ionization against the glancing angle of the calcite crystal of the spectrometer,
on one scale from 6 degrees 30 minutes to 7 degrees 30 minutes with a tick every 10 minutes of arc. On the scan the
scale has about 8.5 pixels to a minute of arc. Compton drew a line P at the angle of the primary line and a line T at
the angle that his theory gives for each panel. The positions are the tops of the peaks, in minutes of arc after
6 degrees 30 minutes; the reading error of a top is about 0.3 minute. At 45 degrees the two peaks overlap, and each
top is pulled towards the other.

Run: python3 -I fetch.py           writes extract/compton-fig4.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILE = "compton-fig4.csv"

# panel, scattering angle (degrees, 0 for the primary ray), top of the unmodified peak, top of the modified peak
# (minutes of arc after 6 degrees 30 minutes; empty for the primary ray), line P, line T (as drawn)
TABLE = [
    ("A", 0, "12.5", "", "12.1", ""),
    ("B", 45, "12.0", "15.1", "12.1", "16.1"),
    ("C", 90, "12.2", "25.9", "12.1", "25.7"),
    ("D", 135, "11.8", "35.4", "12.1", "35.4"),
]
LAMBDA0 = 71.07              # pm, the mean of K-alpha 1 and K-alpha 2 of molybdenum, weights 2 and 1
COMPTON = 2.42631024         # pm, h/(m c), CODATA 2022


def text() -> str:
    out = ["# Compton (1923), Fig. 4: tops of the peaks read from the scan, minutes of arc after 6 deg 30 min",
           "panel,angle_deg,unmodified_arcmin,modified_arcmin,line_P_arcmin,line_T_arcmin"]
    out += [",".join(str(v) for v in row) for row in TABLE]
    return "\n".join(out) + "\n"


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    for panel, deg, p, t, lp, lt in TABLE:
        assert abs(float(p) - float(lp)) < 0.5, panel          # the unmodified peak is on the line P
        if not t:
            continue
        tp, tt = math.radians(6.5 + float(p) / 60), math.radians(6.5 + float(t) / 60)
        shift = LAMBDA0 * (math.sin(tt) / math.sin(tp) - 1)
        theory = COMPTON * (1 - math.cos(math.radians(deg)))
        assert abs(shift - theory) < 0.2, (panel, shift, theory)
        assert abs(float(t) - float(lt)) < 1.05, panel        # Compton: within 1 minute of arc of the line T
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
