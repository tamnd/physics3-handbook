"""M1, Chapter 9, fig:predict-wheel. A spinning bicycle wheel hangs from a string tied to one end of its level axle;
a hand holds the other end. The question of the chapter opening; Section 9.4 answers it."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("A hook at the top holds a vertical string. The string is tied to the left end of a level axle. A bicycle "
       "wheel turns fast on the axle, seen almost edge on, with a curved arrow for its spin. A hand holds the right "
       "end of the axle. A question mark sits beside the hand.")


def ellipse(cx, cy, rx, ry, a0=0, a1=360, n=90):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


@figure("m1-09-predict-wheel", size=(WIDE, 2.4), alt=ALT)
def wheel(c):
    # the hook and the ceiling
    c.segment((-0.6, 3.2), (0.6, 3.2), color="ink", width=style.AXIS)
    for k in range(6):
        x = -0.55 + 0.22 * k
        c.segment((x, 3.2), (x + 0.12, 3.32), color="muted", width=style.CONSTR)
    c.segment((0, 3.2), (0, 1.5), color="ink", width=style.CTRL)
    c.text((-0.04, 2.5), "string", pos="left")
    # the axle, behind and in front of the wheel
    cx, cy, R = 1.0, 1.5, 1.05
    c.segment((0, 1.5), (cx, 1.5), color="ink", width=3.0)
    c.path(ellipse(cx, cy, 0.30 * R, R), color="ink", width=2.4, closed=True)
    c.path(ellipse(cx, cy, 0.27 * R, 0.92 * R), color="muted", width=style.CTRL, closed=True)
    for k in range(10):
        a = 2 * math.pi * k / 10
        c.segment((cx, cy), (cx + 0.27 * R * math.cos(a), cy + 0.92 * R * math.sin(a)), color="muted",
                  width=style.CONSTR)
    c.circle((cx, cy), 0.09, color="ink", width=style.CTRL, fill=tint("muted", 0.4))
    c.segment((cx, 1.5), (2.6, 1.5), color="ink", width=3.0)
    c.point((0, 1.5), r=2.2)
    # the spin
    c.path(ellipse(cx, cy, 0.45 * R, 1.22 * R, 60, 300), color="accent", width=style.VECTOR, arrow="->")
    c.label((cx - 0.55, cy + 1.15), r"\omega", pos="left", color="accent")
    # the hand
    c.rounded_rect(2.45, 1.28, 2.85, 1.72, 0.12, color="ink", width=style.VECTOR, fill=tint("accent", 0.8))
    c.path([(2.85, 1.45), (3.5, 1.05)], color="ink", width=4.0)
    c.text((2.65, 1.72), "hand", pos="above")
    c.label((3.25, 1.95), "?", pos="center", math=False, size="large")
