"""B1, Chapter 1, fig:kck-curve. The path from above of a football under the Magnus force only, for C_L = 0.15,
0.25 and 0.35: the circle of radius R = 2m/(rho C_L A) (solid) and the parabola y = x^2/(2R) (dashed). The vertical
lines are the wall at 9.15 m and the goal line at 25 m. The asserts check the radii and the shifts of the text."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, RHO, area  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M, D, _, _ = BALLS["football"]
CLS = [(0.15, "series1"), (0.25, "series2"), (0.35, "series3")]
RAD = {cl: 2 * M / (RHO * cl * area(D)) for cl, _ in CLS}
assert abs(RAD[0.15] - 125.7) < 0.1 and abs(RAD[0.25] - 75.4) < 0.05 and abs(RAD[0.35] - 53.9) < 0.05
assert abs(25 ** 2 / (2 * RAD[0.25]) - 4.14) < 0.005
assert abs(RAD[0.25] - math.sqrt(RAD[0.25] ** 2 - 25 ** 2) - 4.26) < 0.005
assert abs(9.15 ** 2 / (2 * RAD[0.25]) - 0.555) < 0.001
X1 = 27.0

ALT = ("A graph of the sideways shift in metres, from 0 to 8, against the distance along the kick in metres, from 0 "
       "to 27. Three pairs of curves rise from the origin, a solid circle and a dashed parabola for each lift "
       "coefficient, 0.15, 0.25 and 0.35. The larger the coefficient, the steeper the curves. At the goal line, 25 "
       "metres, the circles reach about 2.5, 4.3 and 6.1 metres, a little above their parabolas. A vertical line "
       "marks the wall at 9.15 metres, where the shifts are under 1 metre.")


@figure("b1-01-curve", size=(4.6, 2.5), aspect="auto", alt=ALT)
def curve(c):
    ph.plot_frame(c, 0, X1, 0, 8, x="x", xunit="m", y="y", yunit="m", xticks=[0, 5, 10, 15, 20, 25],
                  yticks=[0, 2, 4, 6, 8])
    for x, name in ((9.15, "wall"), (25.0, "goal line")):
        c.segment((x, 0), (x, 8), color="muted", width=0.5)
        c.text((x, 8), name, pos="above")
    for cl, col in CLS:
        r = RAD[cl]
        xs = [X1 * k / 200 for k in range(201)]
        circle = [(x, r - math.sqrt(r * r - x * x)) for x in xs]
        c.curve(circle, color=col)
        c.curve([(x, x * x / (2 * r)) for x in xs], color=col, dash="dashed")
        c.label(circle[-1], rf"C_\mathrm{{L}} = {cl}", pos="right", color=col)
