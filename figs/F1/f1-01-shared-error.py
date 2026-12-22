"""F1, Chapter 1, fig:fer-shared-error. The errors of two guesses on the log scale, each with the spread s = ln 3, in 400
simulated pairs: (a) independent, (b) the same error twice (rho = 1).

The error of the product is the sum of the two errors, read along the diagonal x = y. The draws are simulated with a
fixed seed.
"""

import math
import random

from phb.figlib import FULL, figure, tint

from _f1_01 import Frame

PAIRS, SEED = 400, 1950
S = math.log(3)
rng = random.Random(SEED)
IND = [(rng.gauss(0, S), rng.gauss(0, S)) for _ in range(PAIRS)]
SAME = [(e, e) for e, _ in ((rng.gauss(0, S), 0) for _ in range(PAIRS))]


def sd(vals):
    m = sum(vals) / len(vals)
    return math.sqrt(sum((v - m) ** 2 for v in vals) / (len(vals) - 1))


SD_IND = sd([a + b for a, b in IND]) / S
SD_SAME = sd([a + b for a, b in SAME]) / S
assert abs(SD_IND - math.sqrt(2)) < 0.12 and abs(SD_SAME - 2) < 0.15
R = 4.8
assert all(abs(v) < R for p in IND + SAME for v in p)

ALT = ("Two square scatter plots of 400 simulated points each. The axes are the error of the logarithm of guess 1 "
       "across and of guess 2 up, both with ticks at -3, 0 and 3, with a dashed diagonal line through the origin. In plot a the "
       "points fill a round cloud around the origin. In plot b all points lie on the diagonal line.")


def panel(c, pts, note):
    f = Frame(c, (-R, R), (-R, R), (0, 0, 2.0, 2.0))
    ticks = [-3, -2, -1, 0, 1, 2, 3]
    f.axes(xticks=ticks, yticks=ticks, xticklabels=["-3", "", "", "0", "", "", "3"],
           yticklabels=["-3", "", "", "0", "", "", "3"], grid=False, ylabel="error of $\\ln x_2$")
    c.path([f(-R, -R), f(R, R)], color="muted", width=0.6, dash="dashed", layer=0)
    for a, b in pts:
        c.point(f(a, b), color=tint("accent", 0.25), r=0.9)
    c.text(f(0, -R - 1.4), "error of $\\ln x_1$", pos="center")
    c.text(f(R * 0.95, R * 0.95), note, pos="left")


@figure("f1-01-shared-error", size=(FULL, 2.6), panels=2, alt=ALT)
def shared_error(a, b):
    panel(a, IND, "$\\rho = 0$")
    a.caption = "independent errors"
    panel(b, SAME, "$\\rho = 1$")
    b.caption = "a shared error"
