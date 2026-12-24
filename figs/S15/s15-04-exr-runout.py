"""S15, Chapter 4, fig:cen-exr-runout (exr:cen-runout). A short flat top on the left, where a stick skier stands on
skis; then a straight snowy slope that falls to the right at 18.0 degrees (RO_TH of _s15_04c.py), LD units long as
drawn (40.0 m, RO_LS); then a long level run-out, not to scale, over hatched ground. A dimension line above the slope
is marked 40.0 m and the angle at the foot is marked 18.0 degrees. On the run-out a dashed upright line marked v = 0
shows where the skier stops, and a double arrow below the snow from the foot to it is marked d.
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
XT = -0.65                    # the left end of the flat top
XS = 4.4                      # the stop (not to scale)
assert (RO_LS, RO_TH) == (40.0, 18.0)

ALT = ("A skier stands on skis on a flat top. From there a straight slope falls to the right. A dimension line along "
       "the slope is marked 40.0 m, and the angle between the slope and the level at its foot is marked 18.0 "
       "degrees. From the foot a long level run-out goes on to the right. Far along it a dashed upright line is "
       "marked v = 0, and a double arrow below the snow from the foot to that line is marked d.")


@figure("s15-04-exr-runout", size=(5.2, 1.6), alt=ALT)
def runout(c):
    ph.ground(c, XT - 0.1, XS + 0.4, 0.0)
    c.path([(XT, TOP[1]), TOP, FOOT, (XT, 0.0)], color=None, closed=True, fill="muted!20")
    c.path([(XT, TOP[1]), TOP, FOOT, (XS + 0.4, 0.0)], color="ink", width=style.CURVE)
    angle_mark(c, FOOT, TOP, (FOOT[0] - 1.0, 0.0), r"18.0^\circ", r=30.0, at=0.8)
    c.path([(-0.5, TOP[1] + 0.02), (-0.1, TOP[1] + 0.02)], color="ink", width=style.VECTOR)
    person(c, (-0.3, TOP[1] + 0.03), 0.42, arm=-40.0, lean=0.04, stride=0.08)
    ph.dimension(c, TOP, FOOT, r"40.0\,\mathrm{m}", offset=0.2)
    c.path([(XS, 0.0), (XS, 0.5)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((XS, 0.5), r"v = 0", pos="above", gap=2)
    ph.dimension(c, (FOOT[0], -0.3), (XS, -0.3), r"d", offset=0.0)
