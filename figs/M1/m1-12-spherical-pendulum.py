"""M1, Chapter 12, fig:spherical-pendulum. The home lab lab:spherical-pendulum: the set-up and the path.

(a) A sketch of the set-up from the side, in metres: a broom handle across the backs of two chairs 0.9 m high, a
bottle on a string of length l = 0.7 m, and a phone lying on the handle beside the knot, its camera looking down.
(b) The path for small swings, x = A cos(w t), y = B sin(w t) with A = 10 cm and B = 4 cm, in cm, with the rest
point O at the centre: the force -(m g / l) r is central and linear. The ten sectors from O, each swept in a tenth
of a period, have the area pi A B / 10 = 12.57 cm^2, which the program checks with the shoelace sum. The foci are at
+-sqrt(A^2 - B^2) = 9.17 cm from O.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

A, B = 10.0, 4.0
L = 0.70
FOC = math.sqrt(A * A - B * B)


def arc(f0, f1, n=40):
    t = np.linspace(2 * math.pi * f0, 2 * math.pi * f1, n)
    return np.column_stack([A * np.cos(t), B * np.sin(t)])


for k in range(10):
    q = arc(k / 10, (k + 1) / 10, 400)
    area = 0.5 * np.sum(q[:-1, 0] * q[1:, 1] - q[1:, 0] * q[:-1, 1])
    assert abs(area - math.pi * A * B / 10) < 1e-3
assert abs(FOC - 9.17) < 0.01

ALT = ("Two panels. Left: a side view of two chairs with a broom handle across their backs; a string hangs from the "
       "middle of the handle to a small bottle, and a phone lies on the handle next to the knot, with dashed lines "
       "showing its camera looking down. Right: a flat ellipse, the path of the bottle seen from above, with the rest "
       "point O at its centre. Ten slices from O, shaded in turn, are swept in equal times and have equal areas. Two "
       "hollow marks on the long axis, far from O, are the foci.")


@figure("m1-12-spherical-pendulum", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def spherical_pendulum(pa, pb):
    pa.view(-0.95, 0.95, -0.08, 1.05)
    pa.segment((-0.95, 0), (0.95, 0), color="ink", width=style.AXIS)
    for s in (-1, 1):
        x0, x1 = 0.42 * s, 0.82 * s
        pa.polyline([(x0, 0), (x0, 0.9)], width=style.CURVE)
        pa.polyline([(x0, 0.45), (x1, 0.45), (x1, 0)], width=style.CURVE)
    pa.segment((-0.55, 0.9), (0.55, 0.9), color="ink", width=2.4)
    pa.polygon([(0.03, 0.915), (0.2, 0.915), (0.2, 0.94), (0.03, 0.94)], fill=tint("muted", 0.6), color="ink",
               width=style.CTRL)
    pa.segment((0.06, 0.9), (-0.12, 0.12), color="muted", width=style.CONSTR, dash="dashed")
    pa.segment((0.06, 0.9), (0.24, 0.12), color="muted", width=style.CONSTR, dash="dashed")
    bx = 0.035
    pa.segment((0, 0.9), (bx, 0.9 - L), color="ink", width=style.VECTOR)
    pa.rounded_rect(bx - 0.035, 0.9 - L - 0.17, bx + 0.035, 0.9 - L, 0.015, color="ink", width=style.VECTOR,
                    fill=tint("accent", 0.7))
    pa.segment((0, 0.9), (0, 0.02), color="muted", width=style.CONSTR, dash="dotted")
    pa.label((0.02, 0.9 - L / 2), r"\ell", pos="left")
    pa.text((0.12, 0.94), "phone", pos="above")
    pa.text((-0.62, 0.9), "handle", pos="above")
    pa.text((0.62, 0.45), "chair", pos="above")
    pa.caption = "the set-up"

    pb.view(-12.5, 13.5, -6.2, 6.6)
    for k in range(10):
        pts = np.vstack([[0, 0], arc(k / 10, (k + 1) / 10)])
        pb.region(pts, color="accent", k=0.6 if k % 2 == 0 else 0.85)
    pb.path(arc(0, 1, 241), color="accent", width=style.CURVE, closed=True)
    for k in range(10):
        p = arc(k / 10, k / 10, 1)[0]
        pb.segment((0, 0), p, color="ink", width=style.CONSTR)
    pb.point((0, 0), "O", pos="below", r=2.2)
    for s in (-1, 1):
        pb.point((s * FOC, 0), r=2.2, hollow=True)
    pb.segment((FOC + 0.3, -0.3), (11.6, -2.6), color="muted", width=style.CONSTR)
    pb.label((11.6, -2.6), r"\text{focus}", pos="below", color="mutedtext")
    pb.arc((0, 0), 5.3, 70, 105, color="ink", width=style.CTRL, arrow="->")
    pb.segment((-12, -5.6), (-7, -5.6), width=style.AXIS)
    pb.label((-9.5, -5.6), r"5\ \mathrm{cm}", pos="above")
    pb.caption = "the path from above"
