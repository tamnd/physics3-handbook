"""S15, Chapter 7, fig:mom-dart, not to scale. (a) Didymos, the orbit of Dimorphos (counterclockwise here), and DART
coming in nearly head on, at 14 degrees to the track of Dimorphos; the ejecta fly back along the path of DART.
(b) The momentum along the track, positive in the direction of DART: before, the momentum of DART (1 unit); after,
the momentum that Dimorphos gets (3.5 units, the factor of Cheng et al. 2023 at 2400 kg/m3, rounded) and the momentum
of the ejecta (-2.5 units), tip to tail, so that the total after ends where the momentum of DART ends.
"""

import math

import numpy as np

from _s15_06a import mom_arrow, positive
from _s15_07d import D_ANGLE, FACTOR, pool_ball

from phb.figlib import figure
from phb.figlib import physics as ph

R_ORB, R_DID, R_DIM = 1.05, 0.38, 0.1
K = 0.62                                  # units for the momentum of DART in (b)
F = round(FACTOR, 1)
assert F == 3.5 and abs(D_ANGLE - 14.05) < 1e-9

ALT = ("Two panels, not to scale. (a) A large ball, marked Didymos, with a dashed circle around it, the orbit of a "
       "small ball, marked Dimorphos, which goes around counterclockwise, as a small arrow on the circle shows. A "
       "spacecraft, marked DART, comes from above and moves down toward Dimorphos, nearly against its motion. Short "
       "lines, marked ejecta, spray up from Dimorphos, back along the path of DART. (b) Arrows with hollow heads, "
       "with the positive direction to the right. Before: a short arrow, marked DART. After: a long arrow, marked "
       "Dimorphos, about three and a half times as long, and from its tip an arrow back to the left, marked ejecta, "
       "which ends below the tip of the DART arrow, as a dashed line shows.")


def orbit(a):
    pool_ball(a, (0.0, 0.0), r=R_DID)
    a.text((0.0, -R_DID - 0.05), "Didymos", pos="below")
    a.circle((0.0, 0.0), R_ORB, color="muted", width=0.6, dash="dashed")
    # the sense of the orbit: a small arrow on the circle at the left side
    t0, t1 = math.radians(160), math.radians(195)
    pts = [(R_ORB * math.cos(t), R_ORB * math.sin(t)) for t in np.linspace(t0, t1, 12)]
    a.path(pts, color="ink", width=0.8, arrow="->")
    d = np.array([R_ORB, 0.0])
    pool_ball(a, d, r=R_DIM)
    a.text((d[0] + R_DIM + 0.06, d[1] - 0.05), "Dimorphos", pos="right")
    # DART moves down, against the track (+y at Dimorphos), turned by the angle of the data
    u = np.array([math.sin(math.radians(D_ANGLE)), -math.cos(math.radians(D_ANGLE))])
    s = d - 1.05 * u
    a.arrow(s, d - (R_DIM + 0.04) * u, color="ink", width=1.0)
    a.polygon([s + (-0.07, -0.04), s + (0.07, -0.04), s + (0.07, 0.04), s + (-0.07, 0.04)], fill="white")
    a.text(s + (0.1, 0.0), "DART", pos="right")
    for k in range(-2, 3):
        t = math.radians(18 * k)
        e = np.array([-u[0] * math.cos(t) + u[1] * math.sin(t), -u[1] * math.cos(t) - u[0] * math.sin(t)])
        p0 = d + (R_DIM + 0.04) * e
        a.path([p0, p0 + 0.28 * e], color="muted", width=0.6)
    a.text(d + (0.18, 0.36), "ejecta", pos="right")


def bars(b):
    yb, ya, yc = 1.0, 0.45, 0.2
    b.text((-0.08, yb), "before", pos="left")
    mom_arrow(b, (0.0, yb), (K, yb))
    b.text((K / 2, yb + 0.06), "DART", pos="above")
    b.text((-0.08, (ya + yc) / 2), "after", pos="left")
    mom_arrow(b, (0.0, ya), (F * K, ya))
    b.text((F * K / 2, ya + 0.06), "Dimorphos", pos="above")
    mom_arrow(b, (F * K, yc), (K, yc))
    b.text(((F + 1) * K / 2, yc - 0.06), "ejecta", pos="below")
    b.helper((K, yb - 0.08), (K, yc - 0.05))
    b.helper((F * K, ya), (F * K, yc))
    positive(b, (0.0, -0.3), 0.5)


@figure("s15-07-dart", size=(5.2, 2.2), panels=2, ratios=(1.0, 1.05), alt=ALT)
def fig(a, b):
    a.caption = "the hit"
    b.caption = "momentum"
    orbit(a)
    bars(b)
