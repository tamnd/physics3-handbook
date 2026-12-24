"""F4, Chapter 8, fig:stl-lab-setup. The set-up of the lab of the hanging chain.

Left, seen from the phone: a binder clip holds the ball chain at the edge of a shelf, and a ruler taped upright on the
wall beside it has its zero at the height of the lower end, with marks every 10 cm up to 80 cm. The first mode S(lam1
x) (dashed) and the second mode S(lam2 x) (dotted) are drawn on the chain, the second with its node at x/L = lam1/lam2
= 0.1898 (asserted). Right, seen from the side: the wall with the shelf, the chain, and the phone on its stand 1.5 m
in front. A drawing of the set-up; the chain is drawn 80 cm long.
"""

import numpy as np
from _f4_08 import S, Z

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

H = 1.6                     # the drawn length of the chain, 80 cm
X0, Y0 = 0.55, 0.25         # the lower end of the chain in the front view
NODE = Z[0] / Z[1]
assert round(NODE, 4) == 0.1898
U = np.linspace(0.0, 1.0, 161)
SWING = 0.28

ALT = ("Two drawings. Left, the view from the phone: a hatched shelf at the top, a small clip on its edge, and a "
       "chain of small balls hanging straight down from the clip. A ruler stands to the right of the chain, marked "
       "0 at the lower end of the chain and up to 80 centimetres. A dashed curve swings the whole chain to one side, "
       "most at the bottom: the first mode. A dotted curve swings the lower end one way and the middle the other "
       "way, crossing the chain at a node 0.19 L above the lower end: the second mode. Right, the side view: a wall "
       "with the shelf, the chain hanging in front of the wall, and a phone on a stand 1.5 metres away, facing it.")


@figure("f4-08-lab-setup", size=(WIDE, 2.3), alt=ALT)
def lab_setup(c):
    c.view(-0.1, 4.45, -0.15, 2.3)
    top = Y0 + H
    # the front view
    ph.ceiling(c, 0.05, 1.45, top + 0.08)
    c.polygon([(X0 - 0.06, top + 0.08), (X0 + 0.06, top + 0.08), (X0 + 0.04, top - 0.04), (X0 - 0.04, top - 0.04)],
              fill="white", color="ink", width=style.VECTOR)
    for y in np.arange(Y0, top - 0.02, 0.04):
        c.point((X0, float(y)), r=1.0)
    c.path([(X0 + SWING * float(s), Y0 + H * float(u)) for u, s in zip(U, S(Z[0] * U))], color="ink",
           width=style.VECTOR, dash="dashed")
    c.path([(X0 + SWING * float(s), Y0 + H * float(u)) for u, s in zip(U, S(Z[1] * U))], color="ink",
           width=style.VECTOR, dash="dotted")
    c.label((X0, Y0 + H * NODE), "0.19\\,L", pos="left", size="small", gap=9)
    xr = 1.15
    c.polygon([(xr, Y0), (xr + 0.12, Y0), (xr + 0.12, top - 0.02), (xr, top - 0.02)], fill="white", color="ink",
              width=style.CTRL)
    for k in range(9):
        y = Y0 + H * k / 8
        c.path([(xr, y), (xr + (0.07 if k % 2 else 0.11), y)], color="ink", width=style.CTRL)
    for k in (0, 4, 8):
        c.label((xr + 0.12, Y0 + H * k / 8), f"{10 * k}", pos="right", size="small", gap=2)
    c.text((xr + 0.06, Y0), "ruler (cm)", pos="below", size="small")
    c.text((X0 + 0.06, top - 0.04), "clip", pos="right", size="small")
    # the side view
    xw, xc, xp = 2.15, 2.45, 4.15
    ph.wall(c, xw, 0.0, top + 0.3, side="left")
    ph.ground(c, xw, 4.4, 0.0)
    c.path([(xw, top + 0.08), (xc + 0.15, top + 0.08)], color="ink", width=style.VECTOR)
    c.polygon([(xc - 0.04, top + 0.08), (xc + 0.04, top + 0.08), (xc + 0.04, top - 0.04), (xc - 0.04, top - 0.04)],
              fill="white", color="ink", width=style.VECTOR)
    for y in np.arange(Y0, top - 0.02, 0.04):
        c.point((xc, float(y)), r=1.0)
    c.polygon([(xp - 0.05, 0.85), (xp + 0.02, 0.85), (xp + 0.02, 1.15), (xp - 0.05, 1.15)], fill="white", color="ink",
              width=style.VECTOR)
    c.path([(xp, 0.85), (xp, 0.0)], color="ink", width=style.VECTOR)
    c.path([(xp - 0.15, 0.0), (xp, 0.35), (xp + 0.15, 0.0)], color="ink", width=style.CTRL)
    c.text((xp, 1.15), "phone", pos="above", size="small")
    ph.dimension(c, (xc, 0.6), (xp, 0.6), "1.5\\,\\mathrm{m}")
