"""M1, Chapter 8, fig:rolling-contact-point. A wheel that rolls to the right without slipping, at v_cm = omega R. The
velocity of a point of the rim is the velocity of the centre plus the velocity of the turn about the centre.
(a) The motion of the centre: v_cm at every point. (b) The turn (clockwise): omega R = v_cm along the rim at each point.
(c) The sum: the bottom P is at rest, the top moves at 2 v_cm, the front and the back at sqrt(2) v_cm, each at right
angles to the line from P."""

import math

from _m1_08 import ground

from phb.figlib import FULL, figure, style, tint

ALT = ("Three drawings of the same wheel on the ground, each with arrows at the centre and at four points of the rim: "
       "the top, the front, the bottom and the back. (a) Motion of the centre: five equal arrows v cm point to the "
       "right. (b) The turn about the centre, clockwise: the top arrow points right, the front arrow down, the bottom "
       "arrow left and the back arrow up, all of the same length, and the centre has none. (c) The sum: the top "
       "arrow is twice as long, 2 v cm, the bottom point P has no arrow, it is at rest, and the front and back arrows "
       "slant. Dashed lines from P to each point meet the arrows at right angles.")

R = 0.8
V = 0.55                     # the length of v_cm in the drawing
ANG = [90, 0, -90, 180]       # top, front, bottom, back


def turn_v(a):
    """The velocity of the clockwise turn at the rim point at angle a: omega x r with omega = -V/R."""
    return (V * math.sin(math.radians(a)), -V * math.cos(math.radians(a)))


# At the bottom the turn cancels the motion of the centre; at the top it doubles it.
assert abs(turn_v(-90)[0] + V) < 1e-12 and abs(turn_v(90)[0] - V) < 1e-12


@figure("m1-08-rolling-contact-point", size=(FULL, 1.75), alt=ALT)
def contact(c):
    for k, mode in enumerate(("cm", "turn", "sum")):
        o = (k * 2.75, R)
        ground(c, o[0] - 1.15, o[0] + 1.2)
        c.circle(o, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.88))
        c.point(o, r=1.4)
        if mode != "turn":
            c.arrow(o, (o[0] + V, o[1]), color="accent", width=style.CURVE,
                    label=r"\mathbf{v}_\mathrm{cm}" if mode == "cm" else None, pos="above")
        bottom = (o[0], o[1] - R)
        for a in ANG:
            p = (o[0] + R * math.cos(math.radians(a)), o[1] + R * math.sin(math.radians(a)))
            tv = turn_v(a)
            if mode == "cm":
                v = (V, 0.0)
            elif mode == "turn":
                v = tv
            else:
                v = (V + tv[0], tv[1])
            c.point(p, r=1.4)
            if math.hypot(*v) > 1e-9:
                c.arrow(p, (p[0] + v[0], p[1] + v[1]), color="accent", width=style.CURVE)
            if mode == "sum" and a != -90:
                c.helper(bottom, p)
                assert abs((p[0] - bottom[0]) * v[0] + (p[1] - bottom[1]) * v[1]) < 1e-12
        if mode == "turn":
            c.label((o[0] + V, o[1] + R), r"\omega R", pos="above")
            c.arc(o, 0.35, 60, 120, color="ink", width=style.VECTOR, arrow="<-")
            c.label((o[0], o[1] + 0.35), r"\omega", pos="above", size="footnotesize")
        if mode == "sum":
            c.label((o[0] + 2 * V, o[1] + R), r"2v_\mathrm{cm}", pos="above")
            c.point(bottom, "P", pos="below right", color="accent")
        c.text((o[0] - 1.15, 2 * R + 0.35), "(" + "abc"[k] + ")", pos="right")
