"""S15, Chapter 10, fig:rot-lab-setup (lab:rot-gyroscope), not to scale. A phone lies face up, taped at the centre
of a lazy Susan on a table. (a) The side view: the z axis of the phone points up along the axis of the turn, and
a curved arrow round it shows the positive sense of omega_z: counterclockwise seen from above, so the near side
moves to the right. (b) The view from above: the x axis of the phone to the right, the y axis up its long side,
the z axis out of the page (a white circle with a dot), a counterclockwise arrow for positive omega_z, and the
tape mark on the rim.
"""

import math

from _s15_10a import axis_mark, turn_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two drawings of a phone taped at the centre of a lazy Susan. (a) The side view: the lazy Susan stands on a "
       "hatched table, a thin top disc on a small bearing and a base. The phone lies flat on the top disc. An arrow "
       "from the phone points straight up, marked z. A curved arrow goes round this axis, with its near side moving "
       "to the right, marked plus omega z. (b) The view from above: a large circle with the phone at its centre. An "
       "arrow to the right is marked x, and an arrow up the long side of the phone is marked y. A white circle with "
       "a dot at the centre is marked z. A curved arrow outside the circle turns counterclockwise, marked plus omega "
       "z, and a short thick mark on the rim is marked tape mark.")


def side(c):
    c.view(-1.0, 1.15, -0.2, 1.05)
    ph.ground(c, -0.95, 0.95, 0.0)
    c.path([(-0.5, 0.0), (0.5, 0.0), (0.5, 0.08), (-0.5, 0.08)], color="ink", width=style.CTRL, closed=True,
           fill="muted!35")
    c.path([(-0.22, 0.08), (0.22, 0.08), (0.22, 0.15), (-0.22, 0.15)], color="ink", width=style.CTRL, closed=True,
           fill="light")
    c.path([(-0.75, 0.15), (0.75, 0.15), (0.75, 0.25), (-0.75, 0.25)], color="ink", width=style.CTRL, closed=True,
           fill="muted!35")
    c.path([(-0.24, 0.25), (0.24, 0.25), (0.24, 0.31), (-0.24, 0.31)], color="ink", width=style.CTRL, closed=True,
           fill="ink")
    c.text((0.3, 0.38), "phone", pos="right")
    c.text((0.78, 0.12), "lazy Susan", pos="right")
    c.path([(0.0, 0.31), (0.0, 1.0)], color="ink", width=style.AXIS, arrow="->")
    c.label((0.0, 1.0), "z", pos="left")
    cx, cy, rx, ry = 0.0, 0.7, 0.32, 0.09
    pts = [(cx + rx * math.cos(math.radians(p)), cy + ry * math.sin(math.radians(p))) for p in range(160, 381, 5)]
    c.path(pts, color="accent", width=style.VECTOR, arrow="->")
    c.label(pts[-1], r"+\omega_z", pos="right")


def above(c):
    c.view(-1.2, 1.2, -1.25, 1.05)
    c.circle((0.0, 0.0), 0.78, color="ink", width=style.CTRL, fill="muted!35")
    a = math.radians(-60.0)
    c.path([(0.68 * math.cos(a), 0.68 * math.sin(a)), (0.88 * math.cos(a), 0.88 * math.sin(a))], color="ink",
           width=3.0)
    c.text((0.9 * math.cos(a) + 0.08, 0.9 * math.sin(a) - 0.06), "tape mark", pos="below")
    c.rounded_rect(-0.17, -0.32, 0.17, 0.32, 0.04, color="ink", width=style.CTRL, fill="light")
    c.path([(0.0, 0.0), (0.55, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.label((0.55, 0.0), "x", pos="right")
    c.path([(0.0, 0.0), (0.0, 0.55)], color="ink", width=style.AXIS, arrow="->")
    c.label((0.0, 0.55), "y", pos="above")
    axis_mark(c, (0.0, 0.0), 0.05)
    c.label((0.04, -0.04), "z", pos="below right")
    turn_arrow(c, (0.0, 0.0), 0.92, 100.0, 170.0, color="accent")
    c.label((0.92 * math.cos(math.radians(120)), 0.92 * math.sin(math.radians(120))), r"+\omega_z", pos="above")


@figure("s15-10-lab-setup", size=(4.6, 2.0), panels=2, alt=ALT)
def lab_setup(a, b):
    a.caption = "side view"
    side(a)
    b.caption = "from above"
    above(b)
