"""S15, Chapter 9, fig:trq-bus-tilt (sec:trq-stability). A double-deck bus seen from behind, drawn in metres, on a
platform tilted to 28 degrees (_s15_09d.BUS_TILT), low side on the right. The body is 2.55 m wide and 4.4 m high,
and the wheels are 2.0 m apart, centre to centre (BUS_TRACK, a model value). The centre of gravity sits on the middle
line, 1.3 m above the platform (BUS_HDRAW, a drawing value below the highest allowed, BUS_HMAX = 1.9 m). The weight
F_g acts there, and its dashed line goes on to the platform, which it meets inside the lower wheels. The platform
turns about a hinge at its low end, and a post holds up its high end. The angle of 28 degrees is marked at the hinge.
"""

import math

from _s15_09d import BUS_HDRAW, BUS_HMAX, BUS_TALL, BUS_TILT, BUS_TRACK, BUS_WIDE, turn

from phb.figlib import figure, style
from phb.figlib import physics as ph

W2 = BUS_WIDE / 2
TYRE = 0.4                     # m, the width of a pair of tyres seen from behind
PL = (-1.9, 1.9, -0.18)        # the platform in the frame of the bus: from x0 to x1, down to y
WT = 0.8                       # the length of the weight arrow

ALT = ("A double-deck bus seen from behind, with two rows of windows, stands on a platform tilted to the right. "
       "The platform turns about a hinge at its low right end on the ground, and a post holds up its high left end. "
       "The angle between the ground and the platform is marked 28 degrees. A centre of mass sign sits on the middle "
       "line of the bus, low in its body. An arrow marked F g points straight down from it, and a dashed line goes "
       "on to the platform. A dot marks where the line meets the platform, a little inside the lower wheels.")


def T(p):
    return turn(p, -BUS_TILT)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([T((x0, y0)), T((x1, y0)), T((x1, y1)), T((x0, y1))], **kw)


@figure("s15-09-bus-tilt", size=(3.2, 3.0), alt=ALT)
def bus_tilt(c):
    hinge = T((PL[1], PL[2]))
    ph.ground(c, -2.1, 3.4, hinge[1])
    # the post under the high end, and the platform
    q = T((PL[0] + 0.4, PL[2]))
    c.polygon([(q[0] - 0.07, hinge[1]), (q[0] + 0.07, hinge[1]), (q[0] + 0.07, q[1] + 0.04),
               (q[0] - 0.07, q[1] + 0.04)], fill="muted!25", color="ink", width=style.VECTOR)
    rect(c, PL[0], PL[2], PL[1], 0.0, fill="muted!25", color="ink", width=style.VECTOR)
    c.circle(hinge, 0.06, color="ink", width=style.VECTOR, fill="white")
    c.angle(hinge, T((PL[0], PL[2])), (hinge[0] - 1.0, hinge[1]), r"28^\circ", r=40)
    # the bus: tyres, body with a rounded roof, windows
    for s in (-1, 1):
        rect(c, s * BUS_TRACK / 2 - TYRE / 2, 0.0, s * BUS_TRACK / 2 + TYRE / 2, 0.6, fill="ink", color="ink",
             width=style.VECTOR)
    r = 0.25
    roof = [(W2 - r + r * math.cos(math.radians(a)), BUS_TALL - r + r * math.sin(math.radians(a)))
            for a in range(0, 91, 10)]
    roof += [(-x, y) for x, y in reversed(roof)]
    body = [(-W2, 0.4), (W2, 0.4)] + roof
    c.polygon([T(p) for p in body], fill="light", color="ink", width=style.CURVE)
    rect(c, -W2, 2.75, W2, 2.85, fill="muted!25", color="ink", width=style.VECTOR)
    rect(c, -1.0, 3.15, 1.0, 4.05, fill="white", color="ink", width=style.VECTOR)
    rect(c, -0.8, 1.95, 0.8, 2.5, fill="white", color="ink", width=style.VECTOR)
    # the centre of gravity, the weight and its line
    cg = T((0.0, BUS_HDRAW))
    tip = ph.force(c, cg, (0.0, -WT), "F_g", kind="weight", pos="right")
    meet = (cg[0], -math.tan(math.radians(BUS_TILT)) * cg[0])
    d = cg[0] / math.cos(math.radians(BUS_TILT))                 # from the middle, along the platform
    assert d < BUS_TRACK / 2 - TYRE / 2 and BUS_HDRAW < BUS_HMAX
    c.segment((tip[0], tip[1]), meet, dash="dashed", color="muted", width=style.CONSTR)
    c.point(meet, r=1.8)
    ph.cm_mark(c, cg, r=0.12)
