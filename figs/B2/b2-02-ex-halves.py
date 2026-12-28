"""B2, Chapter 2, fig:ebl-ex-halves, the exercises. A planet whose day half is at 300 K and night half at 200 K. The
arrows stand for what each half radiates per square metre, sigma T^4, 459 W/m^2 from the day half and 91 W/m^2 from
the night half, with widths in proportion; the figure does not print the numbers. The mean temperature is 250 K, but
the temperature of a uniform planet that radiates the same power is [(300^4 + 200^4)/2]^(1/4) = 263.9 K."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import SIGMA  # noqa: E402

from phb.figlib import figure  # noqa: E402

HOT, COLD = 300.0, 200.0
M_HOT, M_COLD = SIGMA * HOT ** 4, SIGMA * COLD ** 4
T_EQ = ((HOT ** 4 + COLD ** 4) / 2) ** 0.25
assert round(M_HOT) == 459 and round(M_COLD) == 91 and round(T_EQ, 1) == 263.9
K = 0.0016                  # width of an arrow per W/m^2

ALT = ("A drawing of a circle, a planet, split by a vertical line. The left half is tinted and labelled day, "
       "300 K; the right half is plain and labelled night, 200 K. A broad arrow leaves the left half and a thin "
       "arrow leaves the right half, each labelled sigma T to the fourth of its half.")


def band(c, x0, x1, y, flux, d):
    w = K * flux / 2
    tip = x1 - d * 0.2
    c.region([(x0, y - w), (tip, y - w), (tip, y - w - 0.08), (x1, y), (tip, y + w + 0.08), (tip, y + w),
              (x0, y + w)], color="series1", k=0.55, edge="series1", width=0.3)


@figure("b2-02-ex-halves", size=(4.2, 2.0), aspect="equal", alt=ALT)
def ex_halves(c):
    r = 0.9
    arc = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(90, 271, 3)]
    c.region(arc, color="series2", k=0.75)
    c.circle((0, 0), r, color="ink")
    c.segment((0, -r), (0, r), color="ink", width=0.6)
    c.text((-0.45, 0.15), "day", pos="center")
    c.text((-0.45, -0.2), "300 K", pos="center")
    c.text((0.45, 0.15), "night", pos="center")
    c.text((0.45, -0.2), "200 K", pos="center")
    band(c, -1.0, -2.0, 0, M_HOT, -1)
    band(c, 1.0, 2.0, 0, M_COLD, 1)
    c.label((-1.5, 0.45), "\\sigma T^4", pos="above")
    c.label((1.5, 0.2), "\\sigma T^4", pos="above")
