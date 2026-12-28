"""M3, Chapter 4, fig:noe-cone. The bead of @ex:noe-cone on a cone of half angle 30 degrees, tip down, started level
0.10 m above the tip at 0.80 m/s, computed for 1.2 s. (a) From the side: the cone, the band between 0.076 m and
0.10 m, and the path. (b) From above: the path between the circles of the two heights."""

import math

import numpy as np

import _m3_04 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS, S, SD, PH = k.cone_path(1.2, 4800)
Z = S * math.cos(k.ALPHA)
RHO = S * math.sin(k.ALPHA)
X, Y = RHO * np.cos(PH), RHO * np.sin(PH)
TA = math.tan(k.ALPHA)
assert abs(Z.min() - k.Z_LOW) < 2e-4 and abs(k.Z_LOW - 0.0757) < 1e-4
P = slice(None, None, 3)
ALT = ("Two panels. (a) A cone seen from the side, a V with its tip at the bottom. Two dashed level lines mark "
       "0.10 and 0.076 metres above the tip, and the path of the bead swings from side to side between them. (b) "
       "From above, the path winds round the centre between an outer dashed circle and an inner dashed circle, "
       "touching each in turn.")


@figure("m3-04-cone", size=(FULL, 2.4), panels=2, alt=ALT)
def cone(a, b):
    zt = 0.13
    a.path([(-zt * TA, zt), (0, 0), (zt * TA, zt)], color="ink", width=style.VECTOR)
    a.segment((0, -0.006), (0, zt + 0.006), color="muted", width=style.CONSTR, dash="dash dot")
    for z, lab in ((k.Z0C, r"0.10\,\mathrm{m}"), (k.Z_LOW, r"0.076\,\mathrm{m}")):
        a.segment((-z * TA, z), (z * TA, z), color="muted", width=style.CONSTR, dash="dashed")
        a.label((z * TA, z), lab, pos="right", gap=4, size="footnotesize", color="mutedtext")
    a.path(np.stack([X[P], Z[P]], axis=1), color="series1", width=style.VECTOR)
    a.point((X[0], Z[0]), color="series1", r=2.0)
    a.caption = "from the side"
    for z in (k.Z0C, k.Z_LOW):
        b.circle((0, 0), z * TA, color="muted", width=style.CONSTR, dash="dashed")
    b.path(np.stack([X[P], Y[P]], axis=1), color="series1", width=style.CURVE)
    b.point((X[0], Y[0]), color="series1", r=2.0)
    b.point((0, 0), color="ink", r=1.2)
    b.caption = "from above"
