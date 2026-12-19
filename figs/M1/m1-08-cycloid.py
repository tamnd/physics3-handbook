"""M1, Chapter 8, fig:cycloid. The path of a point of the rim of a wheel that rolls without slipping: the cycloid
x = R(phi - sin phi), y = R(1 - cos phi). The wheel is drawn at phi = 0, pi/2, pi, 3pi/2 and 2pi with the point. The
point touches the ground at phi = 0 and 2pi, where it stops and leaves straight up (a cusp), and is highest, at 2R, at
phi = pi."""

import math

from _m1_08 import ground

from phb.figlib import WIDE, figure, style

ALT = ("A wheel rolls to the right along the ground and is drawn at five positions in one turn, faint, with one point "
       "of its rim marked. The marked point traces an arch: it starts on the ground, rises to a top at twice the "
       "radius above the ground when the wheel has made half a turn, and comes down to the ground again after one "
       "turn, where the path has a sharp point. A dashed line marks the height 2 R.")

R = 0.6


def cyc(phi):
    return (R * (phi - math.sin(phi)), R * (1 - math.cos(phi)))


assert abs(cyc(math.pi)[1] - 2 * R) < 1e-12 and abs(cyc(2 * math.pi)[0] - 2 * math.pi * R) < 1e-12
# The speed of the point is 2 v sin(phi/2): zero at the contact, 2 v at the top.
_d = 1e-6
_s = math.hypot(*(b - a for a, b in zip(cyc(math.pi - _d), cyc(math.pi + _d)))) / (2 * _d)
assert abs(_s - 2 * R) < 1e-6


@figure("m1-08-cycloid", size=(WIDE, 1.6), alt=ALT)
def cycloid(c):
    span = 2 * math.pi * R
    ground(c, -0.5, span + 0.6)
    for k in range(5):
        phi = k * math.pi / 2
        o = (R * phi, R)
        c.circle(o, R, color="muted", width=style.CONSTR)
        c.point(o, r=1.0, color="muted")
        p = cyc(phi)
        c.segment(o, p, color="muted", width=style.CONSTR)
        c.point(p, color="accent", r=2.0)
    n = 200
    c.curve([cyc(2 * math.pi * i / n) for i in range(n + 1)], color="accent")
    c.helper((-0.3, 2 * R), (span + 0.3, 2 * R))
    c.label((span + 0.3, 2 * R), "2R", pos="right")
    c.arrow((span / 2 - 0.5, -0.45), (span / 2 + 0.5, -0.45), color="ink", width=style.VECTOR,
            label=r"\mathbf{v}_\mathrm{cm}", pos="right")
