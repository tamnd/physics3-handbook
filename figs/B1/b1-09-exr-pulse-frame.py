"""B1, Chapter 9, fig:mus-exr-pulse-frame, exr:mus-pulse-speed. The top of a hump seen by a runner who moves with
it: the string slides through the still hump at v. The top is an arc of radius R about the centre O; a short piece of
length Delta s at the top (from 80° to 100° here, far longer than in the derivation) is pulled along the string at
each end by F_T, and the two pulls add to a force towards O. The slope is drawn far larger than on a real string."""

import math

from phb.figlib import figure

ALT = ("The top of a hump on a string, drawn as an arc of a circle whose centre O lies below it. Two dashed lines "
       "run from O to the two ends of a short thick piece at the top of the arc, and one of them is labelled R. The "
       "piece is labelled delta s. From each end of the piece an arrow points away along the string and a little "
       "down, each labelled F_T. An arrow above the arc points to the right and is labelled v.")

R = 2.2
A0, A1 = math.radians(80), math.radians(100)


def at(phi, r=R):
    return (r * math.cos(phi), -R + r * math.sin(phi))


@figure("b1-09-exr-pulse-frame", size=(3.8, 2.6), alt=ALT)
def exr_pulse_frame(c):
    c.curve([at(math.radians(48 + 84 * k / 120)) for k in range(121)], color="ink", width=1.1)
    c.curve([at(A0 + (A1 - A0) * k / 20) for k in range(21)], color="accent", width=2.6)
    o = (0.0, -R)
    for phi in (A0, A1):
        c.segment(o, at(phi), color="muted", width=0.6, dash="dashed")
    c.point(o, color="ink", r=1.8)
    c.label(o, "O", pos="below")
    c.label(((o[0] + at(A0)[0]) / 2, (o[1] + at(A0)[1]) / 2), "R", pos="right")
    c.label(at(math.pi / 2), r"\Delta s", pos="above")
    for phi, sgn in ((A0, 1), (A1, -1)):
        p = at(phi)
        t = (sgn * math.sin(phi), -sgn * math.cos(phi))
        q = (p[0] + 0.9 * t[0], p[1] + 0.9 * t[1])
        c.arrow(p, q, color="accent", width=1.1)
        c.label(q, r"F_\mathrm{T}", pos="above right" if sgn > 0 else "above left")
    c.arrow((-0.6, 0.65), (0.6, 0.65), color="ink", width=1.0)
    c.label((0.6, 0.65), "v", pos="right")
    c.view(-2.2, 2.2, -R - 0.35, 0.9)
