"""M1, Chapter 4, fig:misconception-normal-equals-weight. Three bodies with the same weight and three normal forces.

Each body has a mass of 1.0 kg, so each weight is 9.81 N. (a) A book at rest on a table, pressed down by a hand with
5.0 N: F_N = 9.81 + 5.0 = 14.81 N. (b) A block at rest on a slope of 30 degrees: F_N = mg cos 30 = 8.50 N, and static
friction mg sin 30 = 4.91 N holds it along the slope. (c) A parcel on the floor of a lift that accelerates upward at
2.0 m/s^2: F_N = m (g + a) = 11.81 N. All the arrows are drawn to one scale, 0.12 units of the drawing for each newton.
"""

import math

from _m1_04 import (FRICTION, G, NORMAL, PUSH, WEIGHT, add, block, block_on, ceiling, force, ground, mul, polar,
                    rot, wedge)

from phb.figlib import FULL, figure, style

S = 0.12
M = 1.0
TH = 30.0
HAND = 5.0
A_LIFT = 2.0
FN = [M * G + HAND, M * G * math.cos(math.radians(TH)), M * (G + A_LIFT)]
F_S = M * G * math.sin(math.radians(TH))
assert all(abs(x - y) < 0.006 for x, y in zip(FN, [14.81, 8.50, 11.81])) and abs(F_S - 4.905) < 0.001

ALT = ("Three panels with bodies of 1.0 kilogram and the forces on them drawn to one scale. Left: a book on a table "
       "pressed down by a hand with 5.0 newtons; the normal force of 14.81 newtons is longer than the weight of 9.81 "
       "newtons. Middle: a block at rest on a slope of 30 degrees; the normal force of 8.50 newtons, at a right angle "
       "to the slope, is shorter than the weight, and friction points up the slope. Right: a parcel on the floor of "
       "a lift that accelerates upward at 2.0 metres per second squared; the normal force of 11.81 newtons is longer "
       "than the weight.")


@figure("m1-04-misconception-normal-equals-weight", size=(FULL, 2.6), panels=3, alt=ALT)
def normal_not_weight(a, b, c):
    # (a) the book pressed by a hand
    ground(a, -1.3, 1.3, 0)
    block(a, (0, 0.3), 1.0, 0.6)
    force(a, (-0.18, 0.3), (0, -S * M * G), "\\mathbf{F}_g", color=WEIGHT, pos="left")
    force(a, (0.18, 0.3), (0, S * FN[0]), "\\mathbf{F}_N", color=NORMAL, pos="right")
    force(a, (-0.3, 0.6 + S * HAND), (0, -S * HAND), "\\mathbf{F}_\\text{hand}", color=PUSH, pos="left", at=0.0)
    a.label((0, -1.55), "F_N = 14.81\\,\\mathrm{N}", pos="center", size="footnotesize")

    # (b) the block on a slope at 30 degrees
    o = (-1.7, -0.7)
    wedge(b, o, 3.4, TH)
    b.arc(o, 0.7, 0, TH, color="ink", width=style.CTRL)
    b.label(add(o, polar(0.7, TH / 2)), "30°", pos="right", size="footnotesize", math=False)
    u = polar(1, TH)
    n = rot(u, 90)
    p = add(o, mul(2.0, u))
    centre = block_on(b, p, 0.7, 0.45, TH)
    force(b, centre, (0, -S * M * G), "\\mathbf{F}_g", color=WEIGHT, pos="right", at=0.45)
    force(b, centre, mul(S * FN[1], n), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(b, add(p, mul(0.35, u)), mul(S * F_S, u), "\\mathbf{F}_{f,s}", color=FRICTION, pos="above")
    b.label((0, -1.55), "F_N = 8.50\\,\\mathrm{N}", pos="center", size="footnotesize")

    # (c) the parcel in a lift that speeds up on its way up
    c.polygon([(-1.0, -0.15), (1.0, -0.15), (1.0, 2.1), (-1.0, 2.1)], fill=None, color="ink", width=style.VECTOR)
    c.segment((0, 2.1), (0, 2.6), color="ink", width=style.VECTOR)
    ceiling(c, -0.5, 0.5, 2.6)
    c.segment((-1.0, 0.0), (1.0, 0.0), color="ink", width=style.VECTOR)
    block(c, (-0.1, 0.25), 0.8, 0.5)
    force(c, (-0.28, 0.25), (0, -S * M * G), "\\mathbf{F}_g", color=WEIGHT, pos="left")
    force(c, (0.08, 0.25), (0, S * FN[2]), "\\mathbf{F}_N", color=NORMAL, pos="right")
    c.arrow((1.35, 0.6), (1.35, 1.4), color="muted", width=style.VECTOR, label="\\mathbf{a}", pos="right")
    c.label((0, -1.55), "F_N = 11.81\\,\\mathrm{N}", pos="center", size="footnotesize")
