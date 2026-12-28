"""Q2, Chapter 2, fig:sst-revival. A packet of box states at six times: a bell of the width 0.05a around 0.3a with the
mean number n = 12, so it moves to the right. The sum of eq:sst-sum over 60 states, with the times in units of the
revival time h/E_1 (eq:sst-revival). Asserted: the start comes back, mirrored at one half.
"""

import cmath
import math
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import box  # noqa: E402

ALT = ("Six panels, each a density over a box. Panel a: a narrow hump on the left. Panel b: the packet at the right "
       "wall, cut into thin stripes that grow towards the wall. Panel c: a low irregular pattern of many peaks over "
       "the whole box. Panel d: two equal narrow humps, one on the left and one on the right, each half as high as "
       "the first. Panel e: one narrow hump on the right, as high as the first. Panel f: the same picture as panel "
       "a.")
N = 200
XS = [i / N for i in range(N + 1)]
START = [math.exp(-((x - 0.3) / 0.1) ** 2) * cmath.exp(12j * math.pi * x) for x in XS]
NORM = math.sqrt(sum(abs(p) ** 2 for p in START) / N)
AMP = [sum(p * box(n, x) for p, x in zip(START, XS)) / N / NORM for n in range(1, 61)]
assert abs(sum(abs(c) ** 2 for c in AMP) - 1) < 1e-3
TIMES = [(0, "0"), (0.0146, "0.015"), (0.13, "0.13"), (0.25, "0.25"), (0.5, "0.5"), (1, "1")]


def density(t):
    turn = [c * cmath.exp(-2j * math.pi * t * n * n) for n, c in enumerate(AMP, 1)]
    return [abs(sum(c * box(n, x) for n, c in enumerate(turn, 1))) ** 2 for x in XS]


ROWS = [density(t) for t, _ in TIMES]
assert max(abs(p - q) for p, q in zip(ROWS[0], ROWS[5])) < 1e-6
assert max(abs(p - q) for p, q in zip(ROWS[0], reversed(ROWS[4]))) < 1e-6
assert max(map(max, ROWS)) < 10
assert abs(max(ROWS[3]) / max(ROWS[0]) - 0.5) < 0.02


@figure("q2-02-revival", size=(FULL, 3.1), panels=6, cols=3, share=True, alt=ALT)
def revival(*panels):
    for c, ys, (t, name) in zip(panels, ROWS, TIMES):
        g = ph.Frame(c, (0, 1), (0, 10), box=(0, 0, 4.1, 2.2))
        c.region([g(0, 0)] + [g(x, y) for x, y in zip(XS, ys)] + [g(1, 0)], color="accent", k=0.75)
        g.axes("x", "", "", "", xticks=[], yticks=[], over=(0.1, 0.0))
        c.segment(g(1, 0), g(1, 10), color="ink", width=style.AXIS)
        g.curve((XS, ys), color="accent", width=style.VECTOR)
        c.label(g(0, 0), "0", pos="below", size="footnotesize")
        c.label(g(1, 0), "a", pos="below", size="footnotesize")
        c.caption = {"0": "$t = 0$", "1": r"$t = T_\mathrm{rev}$"}.get(name, rf"$t = {name}\,T_\mathrm{{rev}}$")
