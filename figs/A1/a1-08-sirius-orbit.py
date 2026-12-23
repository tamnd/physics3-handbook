"""A1, Chapter 8, fig:hrd-sirius-orbit. The relative orbit of Sirius B around Sirius A on the sky, from the elements of
Bond et al. (2017), table 4 (SIRIUS_ORBIT of _a1_08). North is up and east to the left, as on the sky seen from the
ground. The dots mark Sirius B at the dates given; the period is 50.13 yr, so the dates 50 years apart fall nearly on
one dot. Periastron was in 1994.57 and apastron in 2019.6, and Clark first saw the companion in 1862.

The program checks the offsets against the values worked out by hand from the elements: at periastron (true
separation 3.06 arcsec) B sits at north -1.04, east -2.67, 2.86 arcsec from A on the sky; at apastron (11.93 arcsec)
at north 4.03, east 10.40, 11.15 arcsec on the sky, position angle about 69 degrees.
The tilt of the orbit moves the least separation on the sky to 1993.4 (2.54 arcsec) and the greatest to 2022.9
(11.33 arcsec), as the caption says.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

O = t.SIRIUS_ORBIT
PERI, APO = t.sirius_b(O["t0"]), t.sirius_b(O["t0"] + O["p"] / 2)
assert abs(math.hypot(*PERI) - 2.86) < 0.01 and abs(math.hypot(*APO) - 11.15) < 0.01
assert abs(PERI[0] + 1.04) < 0.01 and abs(PERI[1] + 2.67) < 0.01
assert 68 < math.degrees(math.atan2(APO[1], APO[0])) < 70
assert abs(math.hypot(*t.sirius_b(1900.0)) - math.hypot(*t.sirius_b(1950.0))) < 0.2
SEP = [(math.hypot(*t.sirius_b(1975.0 + k / 10)), 1975.0 + k / 10) for k in range(501)]
assert abs(min(SEP)[1] - 1993.4) < 0.15 and abs(max(SEP)[1] - 2022.9) < 0.15

XR, YR = (12.5, -5.0), (-6.0, 8.0)
BOX = (0.0, 0.0, 3.5, 2.8)
DATES = [(1862.1, "1862", "above left"), (1900.0, "1900, 1950", "below"), (1925.0, "1925, 1975", "below left"),
         (O["t0"], "1994", "below"), (2010.0, "2010", "left"), (2019.6, "2019", "above")]

ALT = ("A tilted ellipse on the sky, with north up and east to the left, about 17 arcseconds across. Sirius A, a large "
       "dot, sits near the right end of the ellipse, at a focus. Small dots on the ellipse mark Sirius B: 1994 is "
       "the point nearest Sirius A, about 3 arcseconds to the lower right of it; 2019 is the point farthest away, "
       "about 12 arcseconds up and to the left. The dates 1900 and 1950 share one dot, and so do 1925 and 1975. "
       "The dot of 1862, when the companion was first seen, lies about 10 arcseconds to the left of Sirius A. "
       "A compass shows north up and east left, and a bar shows 5 arcseconds.")


@figure("a1-08-sirius-orbit", size=(4.25, 3.4), aspect="auto", alt=ALT)
def sirius_orbit(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    years = np.linspace(O["t0"], O["t0"] + O["p"], 401)
    pts = [t.sirius_b(y) for y in years]
    c.path([f(e, n) for n, e in pts], color="series1", width=style.CURVE, closed=True)
    c.point(f(0, 0), color="ink", r=3.2)
    c.text(f(0, 0), "Sirius A", pos="right", gap=5, size="footnotesize", halo=True)
    for year, lab, pos in DATES:
        n, e = t.sirius_b(year)
        c.point(f(e, n), color="series1", r=1.7)
        c.text(f(e, n), lab, pos=pos, gap=3, size="footnotesize", halo=True)
    top = max(pts)
    c.text(f(top[1], top[0]), "Sirius B", pos="above", gap=3, size="footnotesize", color="series1", halo=True)
    o = f(-2.5, 5.8)
    c.arrow(o, o + (0, 0.5), color="ink", width=style.CTRL)
    c.arrow(o, o + (-0.5, 0), color="ink", width=style.CTRL)
    c.text(o + (0, 0.5), "N", pos="above", gap=1, size="footnotesize")
    c.text(o + (-0.5, 0), "E", pos="left", gap=1, size="footnotesize")
    a, b = f(0.0, -5.2), f(-5.0, -5.2)
    c.path([a, b], color="ink", width=style.VECTOR)
    for p in (a, b):
        c.tick(p, (0, 1), length=3)
    c.label((a + b) / 2, r"5''", pos="above", gap=2, size="footnotesize")
