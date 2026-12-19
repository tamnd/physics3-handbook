"""M1, Chapter 13, fig:marble-turntable-setup. The set-up of lab:rotating-marble, from the side, not to scale: a
turntable on a table, phone A taped to it screen down and filming up; a clear sheet on two piles of books over the
turntable, which does not turn; a marble on the sheet; phone B on a stand above, filming down. The dashed lines show
what each camera sees."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import ball, box, ground

ALT = ("A side view of the set-up. A turntable stands on a table, and a curved arrow shows that it turns. Phone A "
       "lies on the turntable, screen down, and looks up. Two piles of books stand on either side of the turntable, "
       "and a clear sheet lies on them, over the turntable, without touching it. A marble rolls on the sheet toward "
       "a cross over the axis of the turntable, shown as a dashed vertical line. High above, phone B hangs from the "
       "arm of a stand and looks down. Dashed lines show the views of the two cameras, phone A up through the "
       "sheet and phone B down onto it.")

SHEET = 2.4


def books(c, x0, x1, n=6, h=0.4):
    for i in range(n):
        d = 0.08 * (-1) ** i
        box(c, x0 + d, i * h, x1 + d, (i + 1) * h, color="ink", width=style.CTRL,
            fill=tint("muted", 0.82 - 0.06 * (i % 2)))


@figure("m1-13-marble-turntable-setup", size=(FULL, 2.9), alt=ALT)
def setup(c):
    ground(c, -6.4, 7.2)
    # The turntable: a bearing and a plate.
    box(c, -0.9, 0.0, 0.9, 0.35, width=style.CTRL, fill=tint("muted", 0.6))
    box(c, -2.9, 0.35, 2.9, 0.65, width=style.VECTOR, fill=tint("muted", 0.75))
    th = [math.radians(190 + 160 * i / 40) for i in range(41)]
    c.path([(1.6 * math.cos(t), 0.17 + 0.16 * math.sin(t)) for t in th], color="ink", width=style.CTRL, arrow="->")
    c.label((1.6, 0.17), "\\Omega", pos="right", gap=3)
    c.segment((-2.2, 0.45), (-2.2, -0.45), color="muted", width=style.CONSTR)
    c.text((-2.2, -0.45), "turntable", pos="below", gap=2)
    # Phone A, screen down, camera up.
    box(c, -0.75, 0.65, 0.75, 0.85, width=style.CTRL, fill=tint("ink", 0.35))
    c.point((0.0, 0.85), color="accent", r=1.8)
    # The books and the sheet.
    books(c, -6.0, -3.6)
    books(c, 3.6, 6.0)
    c.text((-4.8, -0.2), "books", pos="below", gap=2)
    box(c, -6.2, SHEET, 6.2, SHEET + 0.14, width=style.CTRL, fill=tint("accent", 0.85))
    c.text((-6.2, SHEET + 0.07), "clear sheet", pos="left", gap=4)
    # The axis, the cross and the marble.
    c.path([(0.0, -0.35), (0.0, 6.4)], color="muted", width=style.CTRL, dash="dash dot")
    c.text((0.0, -0.35), "axis", pos="below", gap=2)
    c.label((0.0, SHEET + 0.14), "\\times", pos="center")
    m = (-3.0, SHEET + 0.14 + 0.28)
    ball(c, m, 0.28)
    c.arrow((m[0] + 0.4, m[1] + 0.05), (m[0] + 1.4, m[1] + 0.05), color="ink", width=style.CTRL)
    c.text(m, "marble", pos="above", gap=8)
    # Phone B on its stand.
    c.path([(6.9, 0.0), (6.9, 6.75), (0.9, 6.75)], color="ink", width=style.CURVE)
    box(c, -0.75, 6.4, 0.75, 6.6, width=style.CTRL, fill=tint("ink", 0.35))
    c.segment((0.6, 6.6), (0.9, 6.75), color="ink", width=style.CTRL)
    c.point((0.0, 6.4), color="accent", r=1.8)
    c.text((6.9, 4.0), "stand", pos="left", gap=4)
    # The views of the two cameras.
    for s in (-1, 1):
        c.path([(0.0, 6.4), (s * 2.0, SHEET + 0.14)], color="accent", width=style.CTRL, dash="dashed")
        c.path([(0.0, 0.85), (s * 1.4, SHEET)], color="accent", width=style.CTRL, dash="dashed")
    c.text((0.75, 6.5), "phone B", pos="right", gap=4)
    c.segment((-0.5, 0.85), (-1.25, 1.75), color="muted", width=style.CONSTR)
    c.text((-1.25, 1.75), "phone A", pos="left", gap=2)
