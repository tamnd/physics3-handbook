"""S15, Chapter 4, fig:cen-exr-runout (exr:cen-runout). A straight snowy slope that falls to the right at 18.0 degrees
(RO_TH of _s15_04c.py), drawn to scale as LD units long (40.0 m, RO_LS), then a long level run-out, not to scale,
over hatched ground. A stick skier stands on skis at the top. A dimension line along the slope is marked 40.0 m and
the angle at the foot is marked 18.0 degrees. On the run-out a dashed upright line marked v = 0 shows where the skier
stops, and a double arrow from the foot to it is marked d.
"""

import math

from _s15_02b import angle_mark
from _s15_03a import person
from _s15_04c import RO_LS, RO_TH

from phb.figlib import figure, style
from phb.figlib import physics as ph

LD = 1.6                      # the slope as drawn
c18, s18 = math.cos(math.radians(RO_TH)), math.sin(math.radians(RO_TH))
FOOT = (LD * c18, 0.0)
TOP = (0.0, LD * s18)
XS = 4.6                      # the stop (not to scale)
assert (RO_LS, RO_TH) == (40.0, 18.0)

ALT = ("A straight slope falls to the right from a skier who stands on skis at its top. A dimension line along the "
       "slope is marked 40.0 m, and the angle between the slope and the level at its foot is marked 18.0 degrees. "
       "From the foot a long level run-out goes on to the right. Far along it a dashed upright line is marked v = 0, "
       "and a double arrow below the snow from the foot to that line is marked d.")


@figure("s15-04-exr-runout", size=(5.2, 1.6), alt=ALT)
def runout(c):
    ph.ground(c, -0.1, XS + 0.4, 0.0)
    c.path([(-0.1, TOP[1]), TOP, FOOT, (-0.1, 0.0)], color="ink", width=style.CURVE, closed=True, fill="muted!20")
    c.path([TOP, FOOT, (XS + 0.4, 0.0)], color="ink", width=style.CURVE)
    angle_mark(c, FOOT, 180.0, 180.0 - RO_TH, r"18.0^\circ", r=40.0)
    u = (c18, -s18)
    sk = (0.12, TOP[1] - 0.12 * s18 / c18)
    c.path([(sk[0] - 0.14 * u[0], sk[1] - 0.14 * u[1]), (sk[0] + 0.18 * u[0], sk[1] + 0.18 * u[1])], color="ink",
           width=style.VECTOR)
    person(c, (sk[0], sk[1] + 0.02), 0.42, arm=-40.0, lean=0.04, stride=0.08)
    ph.dimension(c, TOP, FOOT, r"40.0\,\mathrm{m}", offset=-0.18)
    c.path([(XS, 0.0), (XS, 0.5)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((XS, 0.5), r"v = 0", pos="above", gap=2)
    ph.dimension(c, (FOOT[0], -0.3), (XS, -0.3), r"d", offset=0.0)
