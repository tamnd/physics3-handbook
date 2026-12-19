"""E1, Chapter 4, fig:pot-exr-alpha. The energy of an alpha particle that moves straight toward a gold nucleus
(exr:pot-alpha).

U(r) = k(2e)(79e)/r falls as 1/r; the total energy E = K0 is a horizontal line. The turning point r_min is where
U = K0. The drawing uses units with U(1) = 1 and K0 = 1/1.6, so r_min = 1.6; it shows the shape, not the numbers of the
problem.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

K0 = 1 / 1.6
RMIN = 1 / K0
assert abs(RMIN - 1.6) < 1e-12

ALT = ("A graph of energy against the distance r from a gold nucleus. The potential energy U falls along a curve "
       "like one over r. A horizontal dashed line is the total energy of the alpha particle, which is its kinetic "
       "energy far away. The curve meets the line at the distance r min, where the particle stops and turns back. "
       "An arrow along the line shows the particle coming in from the right.")


@figure("e1-04-exr-alpha", size=(WIDE, 2.2), alt=ALT)
def alpha(c):
    f = ph.Frame(c, (0, 5), (0, 1.6), box=(0, 0, 3.8, 2.0))
    f.axes("r", "U", xticks=[], yticks=[], xticklabels=[], yticklabels=[])
    f.curve(lambda r: 1 / r, 1 / 1.55, 5, color="accent", label=r"U(r)", at=0.12, pos="right")
    f.curve(lambda r: K0, 0.3, 5, color="ink", dash="dashed", width=style.VECTOR)
    c.label(f(5, K0), r"K_0", pos="right")
    c.path([f(RMIN, 0), f(RMIN, K0)], color="muted", width=style.CONSTR, dash="dotted")
    c.label(f(RMIN, 0), r"r_\text{min}", pos="below", gap=3)
    f.point(RMIN, K0, color="ink")
    c.arrow(f(4.2, K0 + 0.12), f(2.6, K0 + 0.12), color="ink", width=style.VECTOR)
