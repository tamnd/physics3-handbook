"""S15, Chapter 4, fig:cen-exr-launcher (exr:cen-launcher). A toy track over hatched ground: a wall on the left, a
spring squashed against it and a cart pushed back on the spring, on the level part of the track; then a smooth hump,
half a cosine wave up and down, and a level part again. A thin dashed upright line marks where the end of the spring
would be at its natural length, and a double arrow above the cart marks the squash, 0.10 m (LN_X of _s15_04c.py).
A double arrow marks the height of the hump, 1.5 m (LN_H). Not to scale.
"""

import math

from _s15_04c import LN_H, LN_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

XW, YS = 0.0, 0.17          # the wall and the height of the axis of the spring
XC = 0.55                   # the back of the cart
CW = 0.42                   # the width of the cart
XN = XC + 0.25              # the end of the spring at its natural length (drawn)
X0, X1, XE = 1.6, 3.6, 4.4  # the hump runs from X0 to X1; the track ends at XE
HD = 1.0                    # the height of the hump as drawn
assert f"{LN_X:.2f}" == "0.10" and f"{LN_H:.1f}" == "1.5"

ALT = ("A toy track. On the left a spring is squashed against a wall by a cart that stands on the level part of the "
       "track. A thin dashed line marks where the end of the spring would be when it is not squashed, and a double "
       "arrow above the cart marks 0.10 m. To the right the track rises over a smooth hump and comes down to a level "
       "part again. A double arrow from the level of the track up to the top of the hump is marked 1.5 m.")


def hump(x):
    if X0 <= x <= X1:
        return HD * (1 - math.cos(2 * math.pi * (x - X0) / (X1 - X0))) / 2
    return 0.0


@figure("s15-04-exr-launcher", size=(4.6, 1.5), alt=ALT)
def launcher(c):
    ph.ground(c, XW, XE, 0.0)
    ph.wall(c, XW, 0.0, 0.45, side="left")
    pts = [(X0 + (X1 - X0) * i / 80, hump(X0 + (X1 - X0) * i / 80)) for i in range(81)]
    c.path(pts, color="ink", width=style.CURVE, fill="muted!20")
    ph.spring(c, (XW, YS), (XC, YS), coils=6, width=0.14, lead=0.05)
    ph.cart(c, (XC + CW / 2, 0.0), w=CW, h=0.18, color="muted", k=0.6)
    c.path([(XN, 0.0), (XN, 0.52)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (XC, 0.47), (XN, 0.47), r"0.10\,\mathrm{m}", offset=0.0)
    xm = (X0 + X1) / 2
    ph.dimension(c, (xm, 0.0), (xm, HD), r"1.5\,\mathrm{m}", offset=0.0)
