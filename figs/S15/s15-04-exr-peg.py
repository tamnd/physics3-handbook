"""S15, Chapter 4, fig:cen-exr-peg (exr:cen-peg). A pendulum from a hatched ceiling, drawn at SC units of the drawing
for each metre: the thread of 1.20 m (PG_L of _s15_04c.py) with the bob at the release, 40 degrees (PG_TH) to the left
of the vertical, and the bob at the lowest point drawn light on a dashed thread. A nail, a dot labelled nail, sits
0.90 m (PG_D) below the support on the vertical line; a double arrow on the right marks that distance. The angle at
the support is marked 40 degrees.
"""

import math

import numpy as np

from _s15_04a import pendulum_bob
from _s15_04c import PG_D, PG_L, PG_TH

from phb.figlib import figure, style
from phb.figlib import physics as ph

SC = 1.8                      # units of the drawing for each metre
P = np.array([0.0, 0.0])
XD = 0.55                     # the double arrow stands here
assert (PG_L, PG_D, PG_TH) == (1.20, 0.90, 40.0)

ALT = ("A pendulum hangs from a hatched ceiling. A solid bob on a solid thread marked 1.20 m is drawn up to the left, "
       "at an angle marked 40 degrees from a dashed vertical line. A grey bob on the dashed vertical line hangs at "
       "the lowest point. On the vertical line, part of the way down, a dot is marked nail. A double arrow on the "
       "right, from the ceiling down to the level of the nail, is marked 0.90 m.")


@figure("s15-04-exr-peg", size=(3.0, 2.6), alt=ALT)
def peg(c):
    L = SC * PG_L
    ph.ceiling(c, -1.6, XD + 0.2, 0.0)
    pendulum_bob(c, P, L, 0.0, r=0.09, dashed=True)
    bob = pendulum_bob(c, P, L, -PG_TH, r=0.09)
    low = P + (0.0, -L)
    c.angle(tuple(P), tuple(bob), tuple(low), None, r=30)
    t = math.radians(PG_TH / 2)
    c.label((-0.75 * math.sin(t), -0.75 * math.cos(t)), r"40^\circ", pos="center")
    c.label(tuple(bob / 2), r"1.20\,\mathrm{m}", pos="left", gap=4)
    nail = (0.0, -SC * PG_D)
    c.point(nail, r=2.6)
    c.text((nail[0] - 0.08, nail[1]), "nail", pos="left")
    c.path([nail, (XD - 0.05, nail[1])], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (XD, 0.0), (XD, nail[1]), r"0.90\,\mathrm{m}", offset=0.0)
