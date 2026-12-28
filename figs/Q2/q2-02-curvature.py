"""Q2, Chapter 2, fig:sst-curvature. The state number 4 of an electron in the potential 8 x^2 (eV, nm), computed by
_q2_02.level, with its turning points at E = U.
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import grid, level  # noqa: E402

XS = grid(-1.4, 1.4, 1400)
E, YS = level(lambda x: 8 * x * x, 4, XS)
TURN = math.sqrt(E / 8)
ALT = ("A valley-shaped potential and a horizontal line at the energy E. Two dashed vertical lines stand where the "
       "line meets the valley. Between them a wave with four bumps and three nodes swings about the energy line. "
       "The outer bumps are the highest. Outside the dashed lines the wave falls to zero in two tails.")


@figure("q2-02-curvature", size=(WIDE, 2.6), alt=ALT)
def curvature(c):
    g = ph.Frame(c, (-1.2, 1.2), (0, 6.6), box=(0, 0, 7.8, 4.4))
    g.axes("x", "", "", "", xticks=[], yticks=[], over=(0.25, 0.0))
    top = math.sqrt(6.4 / 8)
    g.curve(lambda x: 8 * x * x, -top, top, color="ink")
    c.label(g(top, 6.4), "U(x)", pos="right", gap=4)
    c.segment(g(-1.2, E), g(1.2, E), color="muted", width=style.CTRL)
    c.label(g(-1.2, E), "E", pos="left", gap=4)
    for s in (-1, 1):
        c.segment(g(s * TURN, 0), g(s * TURN, 6.6), color="ink", dash="dashed", width=style.CTRL)
    sel = [(x, E + 1.1 * y) for x, y in zip(XS, YS) if abs(x) <= 1.2]
    g.curve(([p[0] for p in sel], [p[1] for p in sel]), color="accent")
    for x, w in ((-1.0, "E < U"), (0, "E > U"), (1.0, "E < U")):
        c.label(g(x, 0.35), w, pos="center", size="footnotesize")
