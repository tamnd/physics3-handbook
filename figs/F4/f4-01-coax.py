"""F4, Chapter 1, fig:anf-coax. The coaxial cable and its image under w = ln z.

In units with a = 1 and b = 3.27a (the ratio of the cable of sec:anf-edges, 1.47 mm/0.45 mm = 3.267, rounded).
(a) The cross section: the inner conductor r <= a and the outer one b <= r <= 1.15b (shaded), the equipotentials
r = a (b/a)^(k/4), k = 1, 2, 3 (dashed circles; equal steps of the potential, which is linear in ln r), and twelve
field lines, rays 30 degrees apart with arrows outward. (b) The image under w = ln z: the rectangle
ln a <= u <= ln b, -pi < v <= pi. The conductors go to its two long sides u = ln a and u = ln b (thick), the
equipotentials to the lines u = (k/4) ln(b/a) (dashed) and the field lines to the lines v = k pi/6 (arrows to +u).
The long sides, labelled ln a and ln b, are 2 pi long, longer than the short ones, ln 3.27 = 1.185 (asserted).
"""

import math

import numpy as np
from _f4_01 import zaxes

from phb.figlib import WIDE, figure, style

B = 3.27
LB = math.log(B)
assert abs(1.47 / 0.45 - B) < 0.005 and round(LB, 3) == 1.185 and 2 * math.pi > LB
RK = [B ** (k / 4) for k in (1, 2, 3)]

ALT = ("(a) The cross section of a coaxial cable: a small shaded disc at the centre and a shaded ring round it. "
       "Between them, three dashed circles, closer together near the centre, and twelve rays from the disc to the "
       "ring with arrows pointing outward. (b) A tall rectangle with axes u and v. Its left and right sides, drawn "
       "thick, are the two conductors; three dashed vertical lines between them, evenly spaced, are the "
       "equipotentials, and evenly spaced horizontal lines with arrows to the right are the field lines.")


def ring(r0, r1, n=145):
    t = np.linspace(0, 2 * math.pi, n)
    outer = np.stack([r1 * np.cos(t), r1 * np.sin(t)], 1)
    inner = np.stack([r0 * np.cos(t[::-1]), r0 * np.sin(t[::-1])], 1)
    return np.concatenate([outer, inner])


@figure("f4-01-coax", size=(WIDE, 2.2), panels=2, ratios=(0.58, 0.42), share=False, alt=ALT)
def coax(a, b):
    a.view(-3.95, 3.95, -3.95, 3.95)
    t = np.linspace(0, 2 * math.pi, 145)
    a.region(np.stack([np.cos(t), np.sin(t)], 1), color="muted", k=0.6)
    a.region(ring(B, 1.15 * B), color="muted", k=0.6)
    for r in (1.0, B, 1.15 * B):
        a.circle((0.0, 0.0), r, color="ink", width=style.VECTOR)
    for r in RK:
        a.circle((0.0, 0.0), r, color="muted", width=style.CTRL, dash="dashed")
    for k in range(12):
        u = np.array([math.cos(k * math.pi / 6), math.sin(k * math.pi / 6)])
        a.segment(u, B * u, color="ink", width=style.VECTOR)
        a.arrow(1.6 * u, 1.65 * u, color="ink", width=style.VECTOR)
    a.caption = "the cross section"

    b.view(-1.25, 2.6, -4.1, 4.3)
    zaxes(b, -0.3, 2.0, -3.75, 3.75, xticks=[], yticks=[-math.pi, math.pi],
          yticklabels=["-\\pi", "\\pi"], names=("u", "v"), zero="")
    for k in (1, 2, 3):
        b.segment((k * LB / 4, -math.pi), (k * LB / 4, math.pi), color="muted", width=style.CTRL, dash="dashed")
    for k in range(-6, 7):
        v = k * math.pi / 6
        b.segment((0.0, v), (LB, v), color="ink", width=style.VECTOR)
        b.arrow((0.45 * LB, v), (0.45 * LB + 0.04, v), color="ink", width=style.VECTOR)
    for u in (0.0, LB):
        b.segment((u, -math.pi), (u, math.pi), color="ink", width=2.4)
    b.label((0.0, -1.6), "\\ln a", pos="left")
    b.label((LB, -1.6), "\\ln b", pos="right")
    b.caption = "its image"
