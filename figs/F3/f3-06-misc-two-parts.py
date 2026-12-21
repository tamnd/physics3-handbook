"""F3, Chapter 6, fig:dvc-misc-two-parts. The two parts of the curl of a plane flow, v/R and -dv/dn.

Three flows, each as three of its lines with arrows as long as the speed (0.30 units of the drawing per unit of
speed) and a small paddle wheel on the middle line. (a) The vortex v = 1/r on the circles r = 0.8, 1.0 and 1.2: the
lines bend, and the speed falls outward; v/R = 1 and -dv/dn = -1 at r = 1, so the curl is 0 and the wheel does not
turn. (b) The rigid rotation v = r: v/R = 1 and -dv/dn = 1, the curl 2, the wheel turns counterclockwise. (c) The
shear v = y along x on the lines y = 0.6, 1.0 and 1.4: v/R = 0 and -dv/dn = -1, the curl -1, the wheel turns
clockwise. Each sum is checked against the curl from eq:dvc-curl-z by central differences (asserted).
"""

import math

import numpy as np
from _f3_06 import curl2, paddle, rigid, shear, turn, vortex

from phb.figlib import FULL, figure, style

K = 0.30


def parts_circle(v, dv_dr, r):
    """v/R and -dv/dn for a counterclockwise flow on circles, with n to the left of the flow, toward the centre."""
    return v(r) / r, dv_dr(r)


va, vb = parts_circle(lambda r: 1 / r, lambda r: -1 / r**2, 1.0), parts_circle(lambda r: r, lambda r: 1.0, 1.0)
assert va == (1.0, -1.0) and abs(sum(va) - curl2(vortex, 0.0, 1.0)) < 1e-6
assert vb == (1.0, 1.0) and abs(sum(vb) - curl2(rigid, 0.0, 1.0)) < 1e-6
assert abs((0.0 - 1.0) - curl2(shear, 0.0, 1.0)) < 1e-6

ALT = ("Three small drawings of a flow, each with three lines and a small paddle wheel on the middle line. (a) "
       "Three arcs of circles round a centre below them, not drawn, with arrows along them that are longest on the inner arc "
       "and shortest on the outer one; the wheel does not turn. (b) The same arcs with arrows that are shortest on "
       "the inner arc and longest on the outer one; the wheel turns counterclockwise. (c) Three straight lines "
       "with arrows that grow from the lowest line to the highest; the wheel turns clockwise.")


def arcs(c, speed):
    c.view(-1.15, 1.15, 0.55, 1.35)
    for r in (0.8, 1.0, 1.2):
        a = np.radians(np.linspace(55, 125, 60))
        c.path(np.stack([r * np.cos(a), r * np.sin(a)], 1), color="muted", width=style.CONSTR)
        for deg in (68, 112):
            t = math.radians(deg)
            p = np.array([r * math.cos(t), r * math.sin(t)])
            d = np.array([-math.sin(t), math.cos(t)]) * K * speed(r)
            c.path([p - d / 2, p + d / 2], color="ink", width=style.VECTOR, arrow="->")
    paddle(c, (0, 1.0), 0.13)


@figure("f3-06-misc-two-parts", size=(FULL, 1.45), panels=3, share=False, alt=ALT)
def two_parts(a, b, c):
    arcs(a, lambda r: 1 / r)
    a.caption = "a vortex"
    arcs(b, lambda r: r)
    turn(b, (0, 1.0), 0.2, +1, a0=200, span=120)
    b.caption = "a rigid rotation"
    c.view(-1.15, 1.15, 0.4, 1.6)
    for y in (0.6, 1.0, 1.4):
        c.segment((-1.0, y), (1.0, y), color="muted", width=style.CONSTR)
        for x in (-0.55, 0.55):
            d = np.array([K * y, 0.0])
            p = np.array([x, y])
            c.path([p - d / 2, p + d / 2], color="ink", width=style.VECTOR, arrow="->")
    paddle(c, (0, 1.0), 0.13)
    turn(c, (0, 1.0), 0.2, -1, a0=200, span=120)
    c.caption = "a shear"
