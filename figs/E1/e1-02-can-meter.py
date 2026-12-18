"""E1, Chapter 2, fig:efl-can-meter. The soda-can field meter of lab:efl-can-meter, side view, lengths in
centimetres: an empty can stands on an upside-down plastic cup, which insulates it from the table. A strip of kitchen
foil is taped by its top end to the side of the can away from the balloon. A rubbed balloon of radius 10 cm, hung on
a thread, sits at the distance r from the axis of the can, with its centre at the height of the middle of the can.
The field of the balloon pushes charge to the far side of the can, the leaf gets charge of the same sign, and it
lifts to the angle theta from the vertical."""

import math

import numpy as np

from phb.figlib import FULL, figure

ALT = ("A side view. On the right, an empty soda can stands on an upside-down plastic cup on a table. A strip of foil "
       "hangs from the top of the right side of the can and stands out at the angle theta from the vertical. On the "
       "left, a rubbed balloon with minus signs on its surface hangs on a thread, with its centre at the height of the "
       "middle of the can. A double arrow above them marks the distance r from the centre of the balloon to the axis "
       "of the can.")

TH = math.radians(20)


@figure("e1-02-can-meter", size=(FULL, 2.1), alt=ALT)
def can(c):
    c.view(-33, 16, -2.5, 32)
    c.segment((-33, 0), (16, 0), color="ink", width=0.8)
    c.polygon([(-4.2, 0), (4.2, 0), (2.8, 9), (-2.8, 9)], color="ink", width=0.8, fill="white")
    c.text((0, 4.5), "cup", pos="center", gap=0)
    c.rounded_rect(-3.3, 9, 3.3, 21, 0.6, color="ink", width=0.8, fill="white")
    c.text((0, 15), "can", pos="center", gap=0)
    hinge = np.array([3.3, 20.3])
    end = hinge + 4.5 * np.array([math.sin(TH), -math.cos(TH)])
    c.segment(hinge, end, color="accent", width=1.8)
    c.helper(hinge, hinge + (0, -5.2))
    c.angle(hinge, hinge + (0, -5), end, label=r"\theta", r=20)
    c.text(end, "foil leaf", pos="right", gap=4)
    b = np.array([-20.0, 15.0])
    c.circle(b, 10, color="ink", width=0.8, fill="white")
    c.segment(b + (0, 10), (-20, 32), color="muted", width=0.5)
    for k in range(14):
        t = 2 * math.pi * k / 14 + 0.2
        c.label(b + 8.6 * np.array([math.cos(t), math.sin(t)]), "-", pos="center", gap=0)
    c.text(b, "balloon", pos="center", gap=0)
    c.point(b + (0, -2.2), r=1.4)
    c.helper(b + (0, -2.2), (0, 12.8))
    c.helper((0, 21), (0, 27.5))
    c.helper(b + (0, 10.2), (-20, 27.5))
    c.arrow((-20, 27), (0, 27), both=True, label=r"r", pos="above", at=0.5)
