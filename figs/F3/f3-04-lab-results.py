"""F3, Chapter 4, fig:mul-lab-results. The simulated readings of @lab:mul-cardboard round the centre of mass.

A square of 1 cm of the card, x from 12.1 to 13.1 cm and y from 10.2 to 11.2 cm, at equal scales, with a grid of
0.1 cm. The three plumb lines of the tables of the lab (solid, thin): A from (1.0, 5.0) to (24.0, 16.60), B from
(23.0, 5.0) to (0.0, 17.45) and C from (12.0, 17.0) to (12.95, 7.45). Their crossings, computed here, agree with the
readings of the table, (12.40, 10.75), (12.65, 10.60) and (12.60, 10.85), to the reading step of 0.05 cm (asserted);
the dots are the readings. Their mean is (12.55, 10.73), the standard deviations are 0.13 cm in x and in y, and the
standard uncertainty of the mean is 0.13/sqrt(3) = 0.08 cm (asserted): the open circle with error bars. The count of
1 cm squares gives (432 x 12 - 104 x 10)/328 = 12.63 and (432 x 9 - 360)/328 = 10.76 (asserted; the cross), and the
exact centre of mass is (12.607, 10.700) cm (asserted; the accent dot).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1, Y0, Y1 = 12.1, 13.1, 10.2, 11.2
LINES = {"A": ((1.0, 5.0), (24.0, 16.60)), "B": ((23.0, 5.0), (0.0, 17.45)), "C": ((12.0, 17.0), (12.95, 7.45))}
READ = np.array([(12.40, 10.75), (12.65, 10.60), (12.60, 10.85)])     # lines 1-2, 2-3, 1-3 of the table
MEAN = READ.mean(axis=0)
SD = READ.std(axis=0, ddof=1)
U = 0.08                                          # cm, the standard uncertainty of the mean, as printed
assert np.allclose(np.round(MEAN, 2), (12.55, 10.73)) and np.allclose(np.round(SD, 2), (0.13, 0.13))
assert round(0.13 / math.sqrt(3), 2) == U


def cross(p, q):
    """The crossing of the lines p and q, each given by two points."""
    (a, b), (c, d) = np.asarray(p, float), np.asarray(q, float)
    m = np.array([b - a, c - d]).T
    s = np.linalg.solve(m, c - a)
    return a + s[0] * (b - a)


CROSS = np.array([cross(LINES["A"], LINES["B"]), cross(LINES["B"], LINES["C"]), cross(LINES["A"], LINES["C"])])
assert np.abs(CROSS - READ).max() < 0.03          # the table rounds to the step of 0.05 cm
COUNT = ((432 * 12 - 104 * 10) / 328, (432 * 9 - 360) / 328)
assert np.allclose(np.round(COUNT, 2), (12.63, 10.76))
NOTCH = math.pi * 8.0 ** 2 / 2                    # the half disc of radius 8.0 cm, centred at x = 10.0 cm
EXACT = ((432 * 12.0 - NOTCH * 10.0) / (432 - NOTCH), (432 * 9.0 - NOTCH * 4 * 8.0 / (3 * math.pi)) / (432 - NOTCH))
assert np.allclose(np.round(EXACT, 3), (12.607, 10.700))
assert abs(MEAN[0] - EXACT[0]) < U and abs(MEAN[1] - EXACT[1]) < U

ALT = ("Simulated readings in a square of 1 centimetre of the card, x from 12.1 to 13.1 centimetres and y from 10.2 "
       "to 11.2 centimetres, with a light grid of 1 millimetre. Three thin straight lines, the plumb lines A, B and "
       "C, cross in pairs and form a small triangle about 3 millimetres across; its corners are dots at (12.40, "
       "10.75), (12.65, 10.60) and (12.60, 10.85). Their mean, an open circle at (12.55, 10.73), carries error bars "
       "of 0.08 centimetres in x and in y. A cross marks the count of squares at (12.63, 10.76), and an accent dot "
       "the exact centre of mass at (12.607, 10.700). The mean, the cross and the dot lie within about 1 millimetre "
       "of each other.")


def clip(p, q):
    """The part of the line through p and q inside the window."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    lo, hi = -np.inf, np.inf
    for k, (a, b) in enumerate(((X0, X1), (Y0, Y1))):
        t0, t1 = sorted(((a - p[k]) / d[k], (b - p[k]) / d[k]))
        lo, hi = max(lo, t0), min(hi, t1)
    return p + lo * d, p + hi * d


@figure("f3-04-lab-results", size=(3.5, 3.1), alt=ALT)
def results(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 4.0, 4.0))
    ticks = [round(X0 + 0.1 * k, 1) for k in range(11)]
    yt = [round(Y0 + 0.1 * k, 1) for k in range(11)]
    f.axes("x", "y", "cm", "cm", xticks=ticks, yticks=yt,
           xticklabels=[f"{t:.1f}" if k % 2 == 1 else "" for k, t in enumerate(ticks)],
           yticklabels=[f"{t:.1f}" if k % 2 == 0 else "" for k, t in enumerate(yt)], over=0.3)
    c.path([f(X1, Y0), f(X1, Y1), f(X0, Y1)], color="light", width=style.GRID)
    ends = {}
    for k, (p, q) in LINES.items():
        s, e = clip(p, q)
        c.segment(f(*s), f(*e), color="ink", width=style.CONSTR)
        ends[k] = (s, e)
    c.label(f(*ends["A"][1]), "\\mathrm{A}", pos="right", gap=2)
    c.label(f(*ends["B"][1]), "\\mathrm{B}", pos="right", gap=2)
    c.label(f(*ends["C"][0]), "\\mathrm{C}", pos="right", gap=2)
    for x, y in READ:
        f.point(x, y, r=1.8)
    f.errorbars([MEAN[0]], [MEAN[1]], yerr=U, xerr=U, cap=3.0, r=2.4, hollow=True)
    lead = f(12.47, 10.60)
    c.construction(f(MEAN[0] - 0.012, MEAN[1] - 0.012), lead)
    c.text(lead, "mean", pos="below left", gap=1)
    s = 0.12
    p = f(*COUNT)
    c.segment(p + (-s, -s), p + (s, s), color="ink", width=style.VECTOR)
    c.segment(p + (-s, s), p + (s, -s), color="ink", width=style.VECTOR)
    c.text(p + (s, s), "count", pos="above right", gap=1)
    f.point(*EXACT, color="accent", r=2.2)
    c.text(f(*EXACT) + (0.1, -0.05), "exact", pos="below right", gap=1, color="accent")
