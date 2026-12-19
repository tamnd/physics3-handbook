"""M1, Chapter 8, fig:exr-spool-pull. The spool of exr:spool-pull: radius R = 0.10 m, axle radius r = 0.050 m, on a
level floor. A string wound on the axle leaves it from the bottom and is pulled to the right with the horizontal force
F. The answer: the spool rolls to the right, toward the pull, and the friction of the floor points to the left."""

from _m1_08 import ground

from phb.figlib import WIDE, figure, style, tint

R, r = 1.0, 0.5                # in the drawing, with r/R = 0.050/0.10
assert abs(r / R - 0.050 / 0.10) < 1e-12

ALT = ("A spool seen along its axle, standing on a level floor: a large disc of radius R with a small axle of "
       "radius r at its centre. A string is wound on the axle; it leaves the bottom of the axle and runs to the right, "
       "parallel to the floor, under the centre of the spool, and a hand pulls it with the force F to the right.")


@figure("m1-08-exr-spool-pull", size=(WIDE * 0.6, 1.6), alt=ALT)
def spool(c):
    o = (0.0, R)
    ground(c, -1.4, 3.4)
    c.circle(o, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    c.circle(o, r, color="ink", width=style.VECTOR, fill=tint("muted", 0.55))
    c.point(o, r=1.3)
    c.segment(o, (o[0] - R * 0.7071, o[1] + R * 0.7071), color="ink", width=style.CTRL)
    c.label((o[0] - R * 0.35, o[1] + R * 0.35), "R", pos="below left")
    c.segment(o, (o[0] + r * 0.7071, o[1] + r * 0.7071), color="ink", width=style.CTRL)
    c.label((o[0] + r * 0.5, o[1] + r * 0.5), "r", pos="above left")
    c.segment((0.0, R - r), (2.4, R - r), color="ink", width=style.VECTOR)
    c.arrow((2.4, R - r), (3.2, R - r), color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="above")
