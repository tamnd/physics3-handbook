"""Q2, Chapter 1, fig:wfn-two-humps. The density directly behind the two slits of Bach and others (2013), its mean at
0 and the range of one standard deviation to both sides, sqrt(d^2/4 + a^2/12) = 137 nm (eq:wfn-slits-spread,
asserted).
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01 import A, D  # noqa: E402

ALT = ("A density over the axis x with two equal boxes, one around minus 136 nanometres and one around plus 136 "
       "nanometres, and nothing between them. A dashed line stands at 0, the mean. Below the axis a double arrow "
       "reaches from minus 137 to plus 137 nanometres.")
DX = math.sqrt(D * D / 4 + A * A / 12)
assert f"{DX:.0f}" == "137"


@figure("q2-01-two-humps", size=(WIDE, 2.0), alt=ALT)
def two_humps(c):
    g = ph.Frame(c, (-220, 220), (0, 1.3), box=(0, 0, 9.0, 2.5))
    for m in (-D / 2, D / 2):
        c.polygon([g(m - A / 2, 0), g(m - A / 2, 1), g(m + A / 2, 1), g(m + A / 2, 0)], fill="accent!30",
                  color="accent", width=style.VECTOR)
    c.segment(g(0, 0), g(0, 1.2), color="ink", dash="dashed")
    c.label(g(0, 1.1), r"\langle x \rangle", pos="right", gap=4)
    g.axes("x", r"|\Psi|^2", "nm", "", xticks=[-200, -100, 0, 100, 200], yticks=[], over=(0.05, 0.1))
    y = -0.95
    for s in (-1, 1):
        c.arrow((g(0, 0)[0], y), (g(s * DX, 0)[0], y), color="ink")
    c.label((g(DX, 0)[0], y), r"\langle x \rangle \pm \Delta x", pos="right", color="ink", gap=4)
