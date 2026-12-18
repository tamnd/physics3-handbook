"""M1, Chapter 8, fig:v-equals-omega-r (moving figure v-equals-omega-r). (a) A disc turns counterclockwise about
its centre with the angular velocity omega. Points at 1/4, 1/2, 3/4 and all of the radius, on two radii, have
velocities at right angles to their radius, of size v = omega r. (b) The speed grows in proportion to the distance from
the axis: a straight line through the origin with slope omega. On the site the reader sets omega and the arrows and the
line change together; the static state shows one omega."""

import math

from _m1_08 import Frame, axis_dot, turn_arrow

from phb.figlib import FULL, figure, style, tint

ALT = ("(a) A disc seen face on, turning counterclockwise about its centre. On two radii, points at a quarter, a half, "
       "three quarters and all of the radius carry velocity arrows at right angles to the radius; the arrows grow in "
       "proportion to the distance from the centre. (b) A graph of speed v against the distance r from the axis: a "
       "straight line through the origin, with the four points of one radius on it.")

R = 1.5
K = 0.75     # drawing units of arrow length for a point on the rim
FRACS = (0.25, 0.5, 0.75, 1.0)


@figure("m1-08-v-equals-omega-r", size=(FULL, 2.3), alt=ALT)
def vor(c):
    o = (0.0, 0.0)
    c.circle(o, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.88))
    for ang in (20.0, 140.0):
        a = math.radians(ang)
        u = (math.cos(a), math.sin(a))
        c.segment(o, (R * u[0], R * u[1]), color="muted", width=style.CTRL)
        for f in FRACS:
            p = (f * R * u[0], f * R * u[1])
            c.point(p, r=1.6)
            c.arrow(p, (p[0] - K * f * u[1], p[1] + K * f * u[0]), color="accent", width=style.VECTOR)
    a = math.radians(20.0)
    rim = (R * math.cos(a), R * math.sin(a))
    c.label((rim[0] - K * math.sin(a), rim[1] + K * math.cos(a)), r"\mathbf{v}", pos="right", color="accent")
    c.label((0.5 * R * math.cos(a), 0.5 * R * math.sin(a)), "r", pos="below right")
    axis_dot(c, o)
    turn_arrow(c, o, R + 0.3, 200, 250, label=r"\omega", pos="below left")
    c.text((-R - 0.3, R + 0.25), "(a)", pos="right")
    f = Frame(c, (0, 1.15), (0, 1.15), (3.2, -1.2, 6.6, 1.3))
    f.axes(xlabel="r", ylabel="v", xticks=(0.25, 0.5, 0.75, 1.0),
           xticklabels=(r"\tfrac14 R", r"\tfrac12 R", r"\tfrac34 R", "R"), yticks=(), grid=False)
    c.curve([f(0, 0), f(1.1, 1.1)], color="accent")
    for fr in FRACS:
        c.point(f(fr, fr), color="accent")
        c.helper(f(fr, 0), f(fr, fr))
    c.label(f(1.1, 1.1), r"v = \omega r", pos="right", color="accent")
    c.text((2.9, R + 0.25), "(b)", pos="right")
