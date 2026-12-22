"""A1, Chapter 5, fig:spc-exr-grating-angles (exr:spc-grating-angles). The lines that a lamp shows through a grating
of 500 lines per millimetre, light falling square onto it, against the angle from the straight beam, on one side.
The lamp is mercury (the three bright lines at 404.66, 435.83 and 546.08 nm in air, data/Q1/nist-hg-lines, NIST ASD,
kramida2026), seen in the first and the second order, so six lines; the angles from eq:spc-grating, rounded to 0.01
degree, are printed above them. Each line is drawn in the colour of its wavelength, which the second order keeps.

The program checks the six printed angles, and that each wavelength found back from its printed angle in the right
order is within 0.3 nm of the NIST value.
"""

import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_05 as s

D = 1e6 / 500                               # nm, the spacing of 500 lines per millimetre
ROWS = s.rows(os.path.join(s.ROOT, "data", "Q1", "nist-hg-lines", "extract", "hg-lines.csv"))
NIST = {round(r["obs_wl_air_nm"]): r["obs_wl_air_nm"] for r in ROWS}
LAMS = [NIST[405], NIST[436], NIST[546]]
LINES = sorted((round(math.degrees(math.asin(m * lam / D)), 2), lam, m) for m in (1, 2) for lam in LAMS)
assert [t for t, _, _ in LINES] == [11.67, 12.59, 15.85, 23.87, 25.84, 33.10]
assert all(abs(D * math.sin(math.radians(t)) / m - lam) < 0.3 for t, lam, m in LINES)
ROW = {11.67: 0, 12.59: 1, 15.85: 0, 23.87: 0, 25.84: 1, 33.10: 0}

XR, YR = (8.0, 36.0), (0.0, 3.0)

ALT = ("A grey strip against the angle from the straight beam, from 8 to 36 degrees, with six thin coloured lines "
       "across it. From the left: violet at 11.67 degrees, blue at 12.59, green at 15.85, then violet again at 23.87, "
       "blue at 25.84 and green at 33.10 degrees. Each angle is printed above its line.")


@figure("a1-05-exr-grating-angles", size=(FULL, 1.3), aspect="auto", alt=ALT)
def grating_angles(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 11.5, 2.2))
    y0, y1 = 0.0, 1.2
    c.path([f(XR[0], y0), f(XR[1], y0), f(XR[1], y1), f(XR[0], y1)], color="ink", width=style.AXIS, closed=True,
           fill="ink!10", layer=1)
    for t, lam, m in LINES:
        c.segment(f(t, y0), f(t, y1), color=s.spectrum_colour(lam), width=1.6)
        top = y1 + 0.25 + 0.75 * ROW[t]
        if ROW[t]:
            c.segment(f(t, y1), f(t, top), color="muted", width=style.CONSTR)
        c.label(f(t, top), rf"{t:.2f}^\circ", pos="above", gap=1.5, size="footnotesize")
    for t in range(10, 36, 5):
        c.tick(f(t, y0), (0, 1))
        c.label(f(t, y0), rf"{t}^\circ", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(XR[1], y0), r"\theta", pos="right", gap=4)
