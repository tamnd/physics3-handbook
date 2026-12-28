"""Q2, Chapter 2, fig:sst-ex-half-well. The model of the deuteron: a wall at r = 0, a well up to R = 2.1 fm, and u(r)
with z = 1.83 inside and a tail of 4.3 fm outside, twice R (exr:sst-deuteron, asserted).
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import bisect  # noqa: E402

HBARC2 = 1.054571817e-34 ** 2 / (2 * 8.37e-28) / 1.602176634e-13 * 1e30        # hbar^2/2m in MeV fm^2
ZETA = 2.1 * math.sqrt(2.22 / HBARC2)
Z = bisect(lambda z: ZETA + z / math.tan(z), math.pi / 2, 3)
assert (f"{2.1 / ZETA:.1f}", f"{Z:.2f}", f"{HBARC2 / 2.1 ** 2 * (Z * Z + ZETA * ZETA):.0f}") == ("4.3", "1.83", "34")
ALT = ("The potential energy against the distance r. A hard wall stands at r = 0. From 0 to R the floor lies at zero, "
       "at R it jumps up by U zero and stays there. A curve u of r starts at zero at the wall, rises to its top a "
       "little before R and falls outside in a long tail.")


@figure("q2-02-ex-half-well", size=(WIDE, 2.4), alt=ALT)
def ex_half_well(c):
    g = ph.Frame(c, (0, 7), (-0.1, 1.5), box=(0, 0, 7.6, 3.8))
    c.arrow(g(0, 0), g(7.3, 0), color="ink", width=style.AXIS)
    c.label(g(7.3, 0), "r", pos="right", gap=3)
    c.polygon([g(-0.35, 0), g(0, 0), g(0, 1.5), g(-0.35, 1.5)], fill="muted!50", color="ink", width=style.AXIS)
    c.path([g(0, 0), g(1, 0), g(1, 1.3), g(7, 1.3)], color="ink", width=style.CURVE)
    ph.dimension(c, g(3.6, 0), g(3.6, 1.3), "U_0", offset=0)

    def u(x):
        return 0.85 * (math.sin(Z * x) if x <= 1 else math.sin(Z) * math.exp(-ZETA * (x - 1)))
    g.curve(u, 0, 7, n=300, color="accent")
    c.label(g(1.9, u(1.9)), "u(r)", pos="above right", color="accent", gap=3)
    c.label(g(0, 0), "0", pos="below", size="footnotesize")
    c.label(g(1, 0), "R", pos="below", size="footnotesize")
