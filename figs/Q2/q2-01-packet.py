"""Q2, Chapter 1, fig:wfn-packet. The packet of _q2_01b at the start, moved to x = 5 nm: the real and the imaginary part, and
the density with the current. The current is divided by the speed hbar k/m, so it equals the density at this moment
(asserted for the packet at t = 0) and is drawn a little lower to be seen.
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01b import K0, V, cur, rho  # noqa: E402

ALT = ("Two graphs one above the other along x. The upper one shows a short train of waves that moves to the right. "
       "The solid curve is the real part and the dashed curve is the imaginary part, shifted by a quarter of a wave to "
       "the right. The lower one shows two bell curves of the same shape and place, the thin one the density and the "
       "thick one, a little lower, the current.")
assert abs(cur(0.7, 0) / V - rho(0.7, 0)) < 1e-12


def env(x):
    return math.exp(-x * x / 4)


@figure("q2-01-packet", size=(WIDE, 3.1), alt=ALT)
def packet(c):
    g = ph.Frame(c, (-3.6, 3.6), (-1, 1), box=(0, 3.0, 9.0, 5.4))
    c.arrow(g(-3.6, 0), g(3.6, 0) + (0.35, 0), color="ink", width=style.AXIS)
    c.label(g(3.6, 0) + (0.35, 0), "x", pos="right")
    g.curve(lambda x: env(x) * math.sin(K0 * x), n=700, color="series2", dash="dashed", width=style.CURVE)
    g.curve(lambda x: env(x) * math.cos(K0 * x), n=700, color="accent", width=style.VECTOR)
    c.label(g(-1.75, 0.75), r"\mathrm{Re}\,\Psi", pos="left", color="accent", gap=2)
    c.label(g(1.7, 0.75), r"\mathrm{Im}\,\Psi", pos="right", color="series2", gap=2)
    c.arrow(g(2.6, 0.62), g(3.5, 0.62), color="ink")
    c.label(g(-3.6, 1), "(a)", pos="left", math=False, gap=4)
    h = ph.Frame(c, (-3.6, 3.6), (0, 1.15), box=(0, 0, 9.0, 2.1))
    c.arrow(h(-3.6, 0), h(3.6, 0) + (0.35, 0), color="ink", width=style.AXIS)
    c.label(h(3.6, 0) + (0.35, 0), "x", pos="right")
    h.curve(lambda x: env(x) ** 2, n=301, color="accent", width=style.CURVE)
    h.curve(lambda x: 0.8 * env(x) ** 2, n=301, color="series2", width=1.8)
    c.label(h(0.75, 0.78), r"|\Psi|^2", pos="right", color="accent", gap=3)
    c.label(h(-0.95, 0.5), "j", pos="left", color="series2", gap=4)
    c.label(h(-3.6, 1.1), "(b)", pos="left", math=False, gap=4)
