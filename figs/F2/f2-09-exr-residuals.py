"""F2, Chapter 9, fig:lsq-exr-residuals (exr:lsq-residual-plots). Four simulated residual plots, in units of u.

Each panel has twelve points at x = 1 to 12, drawn here from one random.Random(RP_SEED) of _f2_09, panel after panel:
(a) a normal scatter of standard deviation 1; (b) a U, 0.15 (x - 6.5)^2 - 1.5 plus a normal scatter of 0.3;
(c) a funnel, (0.3 + 0.3 x) z with z of size from 0.6 to 1 and six signs of each kind in a random order, so that
the points stay within about +-1 on the left and reach about +-4 on the right; (d) a normal scatter of 1 cut at +-2,
with the eighth point set to +6. The grey band runs from -1 to +1. The exercise asks only what each plot shows, so
the text needs none of these numbers. The asserts check the shapes that the caption describes and that every point
lies inside the frame.
"""

import random

from _f2_09 import RP_SEED

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

X = list(range(1, 13))
_r = random.Random(RP_SEED)
RA = [_r.gauss(0, 1) for _ in X]
RB = [0.15 * (x - 6.5) ** 2 - 1.5 + _r.gauss(0, 0.3) for x in X]
SIGNS = [1, -1] * 6
_r.shuffle(SIGNS)
RC = [(0.3 + 0.3 * x) * s * _r.uniform(0.6, 1.0) for x, s in zip(X, SIGNS)]
RD = [max(-2.0, min(2.0, _r.gauss(0, 1))) for _ in X]
RD[7] = 6.0
PANELS = (("a", RA), ("b", RB), ("c", RC), ("d", RD))

assert max(abs(v) for v in RA) < 2
assert min(RB[:2] + RB[-2:]) > 1 and max(RB[4:8]) < -0.5                      # high at both ends, low in the middle
assert max(abs(v) for v in RC[:3]) < 1.25 and max(abs(v) for v in RC[-3:]) > 3.5
assert min(RC[-4:]) < -3 and max(RC[-4:]) > 2.5                             # both signs on the right
assert RD[7] == 6.0 and max(abs(v) for k, v in enumerate(RD) if k != 7) <= 2
Y0, Y1 = -5, 7
assert all(Y0 < v < Y1 for _, r in PANELS for v in r) and min(RA) > Y0 + 2   # the label simulated stays free

ALT = ("Four small plots in two rows, each of a residual d/u from -5 to 7 against x from 1 to 12, with a grey band "
       "from -1 to +1 and twelve dots. (a) The dots scatter within about plus or minus 2 with no pattern. (b) The dots "
       "form a U, near +3.5 at both ends and near -1.8 in the middle. (c) The dots stay within about plus or minus 1 "
       "on the left and spread to about plus or minus 4 on the right. (d) Eleven dots scatter within plus or minus 2, "
       "and the eighth lies at +6. The word simulated stands in the lower right corner of (a).")


def panel(c, name, res):
    f = ph.Frame(c, (0, 13), (Y0, Y1), box=(0, 0, 2.0, 1.15))
    c.polygon([f(0.3, -1), f(12.7, -1), f(12.7, 1), f(0.3, 1)], fill="light", color=None)
    f.axes("x", "d/u", "", "", xticks=(1, 4, 8, 12), yticks=(-4, -2, 0, 2, 4, 6), grid=False, over=0.1)
    for x, v in zip(X, res):
        f.point(x, v, color="accent", r=1.6)
    if name == "a":
        c.label(f(13, Y0), r"\text{simulated}", pos="above left", gap=3, color="muted")


@figure("f2-09-exr-residuals", size=(FULL, 3.4), panels=4, cols=2, alt=ALT)
def exr_residuals(a, b, c, d):
    for cv, (name, res) in zip((a, b, c, d), PANELS):
        panel(cv, name, res)
