"""E1, Chapter 8, fig:bsv-wire-circles. (a) The field of a long straight wire with the current out of the page: the
field lines are circles, drawn at radii r_k = 0.35 * 1.45^k (equal steps of ln r), counterclockwise. On each circle
four arrows of length proportional to B = mu0 I/(2 pi r) show that the field falls as 1/r. (b) The right-hand rule,
as a sketch: a vertical wire with the current up (the thumb) and a tilted circle round it with arrows (the curled
fingers), counterclockwise seen from above."""

import math

import numpy as np
from _e1_08 import circle_line, current_arrow, wire_field, wire_out

from phb.figlib import FULL, figure, style

RS = [0.35 * 1.45**k for k in range(5)]
assert abs(math.log(RS[1] / RS[0]) - math.log(RS[4] / RS[3])) < 1e-12

ALT = ("(a) A wire seen end on, with the current out of the page, in the centre of five circles whose spacing grows "
       "outward. Arrows along the circles point counterclockwise; they are long on the inner circles and short on "
       "the outer ones. (b) A vertical wire with an arrow up labelled I, the thumb, and a tilted ellipse round it with "
       "arrows that go counterclockwise seen from above, labelled B, the fingers.")


@figure("e1-08-wire-circles", size=(FULL, 2.4), panels=2, ratios=(1.25, 0.75), share=False, alt=ALT)
def circles(a, b):
    for r in RS:
        circle_line(a, (0, 0), r, heads=(), width=0.7)
        for k in range(4):
            t = math.radians(45 + 90 * k)
            p = np.array([r * math.cos(t), r * math.sin(t)])
            d = np.array([-math.sin(t), math.cos(t)])
            length = 0.16 * float(wire_field(r)) / float(wire_field(RS[0])) * 2.2
            a.arrow(p - 0.5 * length * d, p + 0.5 * length * d, color="accent", width=style.VECTOR)
    wire_out(a, (0, 0), r=0.13, label="I", pos="below right")
    a.label((RS[-1] * math.cos(math.radians(20)), RS[-1] * math.sin(math.radians(20))), r"\mathbf{B}",
            pos="right", color="accent", gap=3)
    a.caption = "circles round the wire"

    current_arrow(b, (0, -1.3), (0, 1.5), label="I", pos="right", at=0.92, width=style.CURVE)
    t = np.linspace(0, 2 * math.pi, 121)
    pts = np.stack([0.75 * np.cos(t), 0.22 * np.sin(t) + 0.1], axis=1)
    front = pts[:, 1] < 0.1
    b.path(pts[front], color="accent", width=style.VECTOR)
    b.path(pts[~front][2:-2], color="accent", width=style.CTRL, dash="dashed")
    for t0 in (-math.pi / 2 - 0.3, -0.3):
        p = np.array([0.75 * math.cos(t0), 0.22 * math.sin(t0) + 0.1])
        d = np.array([-0.75 * math.sin(t0), 0.22 * math.cos(t0)])
        d = d / np.linalg.norm(d)
        b.arrow(p - 0.08 * d, p + 0.08 * d, color="accent", width=style.VECTOR)
    b.label((0.75, 0.1), r"\mathbf{B}", pos="right", color="accent", gap=3)
    b.text((0, -1.3), "thumb along I, fingers along B", pos="below", size="small", gap=4)
    b.caption = "the right-hand rule"
