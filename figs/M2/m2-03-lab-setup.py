"""M2, Chapter 3, fig:rsn-lab-setup. The wine glass lab (lab:rsn-glass-resonance).

(a) The lowest mode of the rim, seen from above: the rim at rest (dashed circle) bends into an oval and back, r =
R(1 +- 0.12 cos 2 phi), drawn much larger than in life. Four nodes, at 45 degrees from the antinodes, stay still; a
tap or a tone at an antinode drives the mode best. (b) The set-up, side view, roughly to scale in cm: a glass with a
rim 8 cm across and 19 cm tall on a table; phone 1 lies on the table with its speaker 4 cm from the foot and plays
the tone; phone 2 stands on books with its microphone 2 cm from the rim at an antinode; a clear shield stands
between the set-up and the reader.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A view from above of the rim of a glass. A dashed circle is the rim at rest. A solid oval, wide from "
       "left to right, and a dotted oval, wide from top to bottom, are the two extremes of its lowest mode. Four "
       "dots mark the nodes, where the two ovals cross the circle. (b) A side view of the set-up on a table. A "
       "wine glass stands in the middle. Phone 1 lies flat on the table to the right, with its speaker toward the "
       "glass. Phone 2 stands upright on a pile of books to the left, with its microphone close to the rim. A "
       "clear shield stands upright at the far left.")


def bowl(y):
    return 4.0 * math.sqrt(max(0.0, (y - 8.0) / 11.0))


@figure("m2-03-lab-setup", size=(FULL, 2.6), panels=2, share=False, ratios=(1.0, 2.0), alt=ALT)
def lab_setup(a, b):
    a.view(-1.6, 1.6, -1.45, 1.45)
    phi = np.linspace(0, 2 * math.pi, 361)
    a.circle((0, 0), 1.0, color="muted", width=style.CTRL, dash="dashed")
    r1, r2 = 1 + 0.12 * np.cos(2 * phi), 1 - 0.12 * np.cos(2 * phi)
    a.path(np.stack([r1 * np.cos(phi), r1 * np.sin(phi)], axis=1), color="series1", width=style.CURVE)
    a.path(np.stack([r2 * np.cos(phi), r2 * np.sin(phi)], axis=1), color="series2", width=style.CURVE,
           dash="dotted")
    for k in range(4):
        t = math.pi / 4 + k * math.pi / 2
        a.point((math.cos(t), math.sin(t)), r=2.0)
    a.text((math.cos(math.pi / 4) + 0.05, math.sin(math.pi / 4) + 0.05), "node", pos="above right", size="small")
    a.text((1.15, 0), "antinode", pos="right", size="small")
    a.caption = "the mode of the rim"
    b.view(-19, 26, -2.5, 24)
    ph.ground(b, -18, 25, 0.0)
    ys = np.linspace(8.0, 19.0, 60)
    left = [(-bowl(y), y) for y in ys][::-1]
    right = [(bowl(y), y) for y in ys]
    b.path(left + [(-0.4, 8.0), (-0.4, 0.4), (-3.5, 0.0), (3.5, 0.0), (0.4, 0.4), (0.4, 8.0)] + right,
           color="ink", width=ph.PART)
    b.segment((-4.0, 19.0), (4.0, 19.0), color="muted", width=style.CTRL)
    b.rounded_rect(7.5, 0.0, 22.5, 0.8, 0.3, color="ink", width=ph.PART)
    b.text((15.0, 0.8), "phone 1: tone", pos="above", size="small")
    b.path([(-14.0, 0.0), (-7.0, 0.0), (-7.0, 5.0), (-14.0, 5.0)], color="ink", width=style.CTRL, closed=True)
    b.text((-10.5, 2.5), "books", pos="center", size="small")
    b.rounded_rect(-6.8, 5.0, -6.0, 20.0, 0.3, color="ink", width=ph.PART)
    b.text((-6.8, 21.0), "phone 2: microphone", pos="above", size="small")
    b.segment((-17.0, 0.0), (-17.0, 22.0), color="series1", width=2.2)
    b.text((-17.0, 11.0), "shield", pos="right", color="series1", size="small")
    b.caption = "the set-up"
