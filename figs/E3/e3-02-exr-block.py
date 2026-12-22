"""E3, Chapter 2, fig:rfr-exr-block (exr:rfr-block). A block of glass 5.0 cm thick (n = 1.52) on a page. Two rays from
a point P of the print leave the top face and bend away from the normal; drawn back, they meet at P', at the apparent
depth d' below the top. The rays are drawn at angles larger than those that reach an eye straight above.
"""

import math

import numpy as np

from _e3_02 import N_GLASS, W, glass, ray, snell
from phb.figlib import figure, style
from phb.figlib import physics as ph

T = 5.0
P = np.array([0.0, 0.0])
XS = (-1.2, 1.2)


def out(x):
    t2 = math.degrees(math.atan2(abs(x), T))
    t1 = snell(t2, N_GLASS, 1.0)
    return np.array([math.copysign(math.sin(math.radians(t1)), x), math.cos(math.radians(t1))])


Q = [np.array([x, T]) for x in XS]
DOUT = [out(x) for x in XS]
DI = abs(XS[1]) / math.tan(math.asin(abs(DOUT[1][0])))
PI = np.array([0.0, T - DI])
assert 0 < PI[1] < T

ALT = ("A block of glass, shaded, lies on a page. A point P of the print is on the page under the block. Two rays go "
       "up from P, one to each side, leave the top face of the block and bend away from the normal. Dashed lines "
       "continue them back into the block, where they meet at P', above P. The depth of P' below the top face is "
       "marked d prime, and the thickness of the block is 5.0 centimetres.")


@figure("e3-02-exr-block", size=(W(0.6), 2.3), alt=ALT)
def exr_block(c):
    c.view(-4.4, 4.2, -0.9, 7.9)
    glass(c, [(-3.0, 0.0), (3.0, 0.0), (3.0, T), (-3.0, T)])
    c.polygon([(-3.0, 0.0), (3.0, 0.0), (3.0, T), (-3.0, T)], color="ink", width=style.VECTOR)
    c.segment((-4.2, 0.0), (4.2, 0.0), color="ink", width=style.VECTOR)
    c.text((4.2, 0.0), "page", pos="below left")
    for q, d in zip(Q, DOUT):
        ray(c, P, q, width=style.VECTOR)
        ray(c, q, q + 2.4 * d, width=style.VECTOR)
        c.segment(q, PI, color="muted", width=style.CTRL, dash="dashed")
    c.point(P, "P", pos="below")
    c.point(PI, "P'", pos="below", hollow=True)
    ph.dimension(c, (-3.0, 0.0), (-3.0, T), r"5.0\ \mathrm{cm}", offset=-0.5)
    ph.dimension(c, (3.0, T), (3.0, T - DI), "d'", offset=-0.5)
