"""Q2, Chapter 6, fig:cmt-lab-momentum. The spread of the momentum behind five slits, worked out as in the lab, and the values of the authors.
"""

import csv
import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import BEAM, H, L2, ROOT, balls  # noqa: E402

P = 2.79e-22                         # the numbers that the lab prints, in kg m/s, um and m
MINE = []
for a, w, e in BEAM[:5]:
    q = math.sqrt(w * w - round(balls(a), 2) ** 2)
    MINE.append((a, P * q * 1e-6 / 0.89 / L2 * 1e27, w * e / q / q))        # slit, spread in 1e-27, relative error
with open(os.path.join(ROOT, "momentum.csv")) as fh:
    THEIRS = [tuple(float(v) for v in r) for r in csv.reader(fh) if r and r[0][0].isdigit()]
C = H * 1e6 * 1e27                   # h / a for a in um
assert [f"{a * p / C:.2f}" for a, p, _ in MINE] == ["0.93", "1.50", "1.48", "1.68", "1.95"]
assert [f"{p:.2f}" for _, p, _ in MINE] == ["9.15", "3.70", "2.05", "1.67", "0.94"]
assert [f"{a * p / C:.1f}" for a, p, _ in THEIRS[:5]] == ["1.0", "1.1", "0.9", "1.0", "0.7"]
X0, Y0, KX, KY = math.log10(0.05), math.log10(0.15), 4.6, 1.9
ALT = ("A plot with equal factors on both axes. Across: the slit from 0.05 to 2 micrometres. Up: the spread of the momentum "
       "from 0.2 to 20 in units of 10 to the minus 27 kilogram metres per second. A straight line falls from 13 to 0.33. "
       "Five filled dots start on the line at the left and lie more and more above it on the right. Five open dots lie "
       "close to the line.")


def at(a, p):
    return KX * (math.log10(a) - X0), KY * (math.log10(p) - Y0)


@figure("q2-06-lab-momentum", size=(FULL, 2.9), alt=ALT)
def momentum(c):
    xe, ye = at(2.4, 25)
    for a in (0.05, 0.1, 0.2, 0.5, 1, 2):
        c.segment(at(a, 0.15), (at(a, 1)[0], ye), color="light", width=style.GRID)
        c.tick(at(a, 0.15), (0, 1))
        c.label(at(a, 0.15), f"{a:g}", pos="below", size="footnotesize", gap=3, tick=True)
    for p in (0.2, 0.5, 1, 2, 5, 10, 20):
        c.segment((0, at(1, p)[1]), (xe, at(1, p)[1]), color="light", width=style.GRID)
        c.tick((0, at(1, p)[1]), (1, 0))
        c.label((0, at(1, p)[1]), f"{p:g}", pos="left", size="footnotesize", gap=3, tick=True)
    c.arrow((0, 0), (xe + 0.1, 0), color="ink", width=style.AXIS)
    c.arrow((0, 0), (0, ye + 0.1), color="ink", width=style.AXIS)
    c.label((0, ye + 0.1), r"\Delta p\ (10^{-27}\,\mathrm{kg\,m/s})", pos="above right", size="footnotesize", gap=3)
    c.text((xe / 2, -0.5), "width of the slit in micrometres", pos="below", size="footnotesize")
    c.segment(at(0.05, C / 0.05), at(2, C / 2), color="ink", width=style.VECTOR)
    c.label(at(0.13, C / 0.13), "h/a", pos="below left", size="footnotesize", gap=3)
    for a, p, e in THEIRS[:5]:
        c.circle(at(a * 0.965, p), 0.075, color="ink", width=style.VECTOR)
    for a, p, r in MINE:
        c.segment(at(a, p * (1 - r)), at(a, p * (1 + r)), color="accent", width=style.CTRL)
        c.point(at(a, p), color="accent", r=2.6)
    c.view(-0.6, xe + 0.3, -0.95, ye + 0.5)
