"""B1, Chapter 10, fig:col-snell, Section 3 (the bending at a surface), ex:col-snell. A flat surface between air
(top) and water (bottom, n = 1.333), with the normal dashed. (a) A ray in air at 50 degrees enters at 35.1 degrees
(_b1_10.snell). (b) The reverse path: from the water at 35.1 degrees out at 50 degrees. The weak reflected ray is
drawn thin at the point of entry."""

import math

from phb.figlib import figure

from _b1_10 import snell

ALT = ("Two panels, each with a horizontal line, air above it and water below, and a dashed vertical normal through "
       "a point on the line. Panel a: a ray comes down from the upper left at 50 degrees from the normal, and goes "
       "on into the water at 35.1 degrees, closer to the normal. A thin ray goes back up to the upper right at 50 "
       "degrees. Panel b: a ray comes up from the lower left at 35.1 degrees from the normal and leaves into the "
       "air at 50 degrees, further from the normal. A thin ray goes back down to the lower right.")

T1 = 50.0
T2 = snell(T1, 1.0, 1.333)
assert round(T2, 1) == 35.1
L = 2.0


def d(theta, up):
    s = 1 if up else -1
    return (L * math.sin(math.radians(theta)), s * L * math.cos(math.radians(theta)))


def panel(c, into_water):
    c.region([(-2.2, 0), (2.2, 0), (2.2, -2.0), (-2.2, -2.0)], color="accent", k=0.88)
    c.segment((-2.2, 0), (2.2, 0), color="ink", width=1.0)
    c.segment((0, -2.0), (0, 2.0), color="muted", width=0.6, dash="dashed")
    c.text((-2.1, 1.9), "air", pos="below right")
    c.text((-2.1, -1.9), "water", pos="above right")
    if into_water:
        a, b = d(T1, True), d(T2, False)
        c.arrow((-a[0], a[1]), (0, 0), color="accent", width=1.2)
        c.arrow((0, 0), (b[0], b[1]), color="accent", width=1.2)
        c.arrow((0, 0), (0.6 * a[0], 0.6 * a[1]), color="accent", width=0.5)
        c.angle((0, 0), (0, 2), (-a[0], a[1]), label=r"50^\circ", r=20)
        c.angle((0, 0), (0, -2), (b[0], b[1]), r=22)
        c.label((0.636, -0.397), r"35.1^\circ", pos="right")
    else:
        a, b = d(T2, False), d(T1, True)
        c.arrow((-a[0], a[1]), (0, 0), color="accent", width=1.2)
        c.arrow((0, 0), (b[0], b[1]), color="accent", width=1.2)
        c.arrow((0, 0), (0.6 * a[0], 0.6 * a[1]), color="accent", width=0.5)
        c.angle((0, 0), (b[0], b[1]), (0, 2), label=r"50^\circ", r=20)
        c.angle((0, 0), (-a[0], a[1]), (0, -2), r=22)
        c.label((-0.636, -0.397), r"35.1^\circ", pos="left")
    c.view(-2.3, 2.3, -2.1, 2.1)


@figure("b1-10-snell", size=(5.0, 2.5), panels=2, share=False, alt=ALT)
def snellfig(a, b):
    panel(a, True)
    a.caption = "from air into water"
    panel(b, False)
    b.caption = "from water into air"
