"""S15, Chapter 10, fig:rot-door (sec:rot-angle, the arc s = r theta). The door of Chapter 9, 0.80 m wide, seen
from above, with its hinge (the axis, end on) at the origin: closed along the wall to the right (in grey), and opened
counterclockwise through a quarter turn, pi/2 rad, so that it points up. The middle (0.40 m from the hinge) and the
handle (0.75 m) move along arcs of 0.63 m and 1.18 m (_s15_10a.DOOR_*); the arc of the handle is in the accent.
"""

import math

from _s15_10a import DOOR_R, DOOR_S, DOOR_TH, DOOR_W, axis_mark, unit

from phb.figlib import figure, style

T = 0.045                  # the thickness of the door
W = 0.1                    # the thickness of the wall

ALT = ("A door seen from above, with its hinge at the lower left marked by a small circle with a dot. Pieces of "
       "wall run to the left of the hinge and to the right of the doorway. The closed door is drawn in grey along "
       "the wall; the open door points straight up from the hinge. Two arcs with arrows, centred on the hinge, run "
       "counterclockwise from the closed door to the open one: an inner arc from the middle of the door, marked "
       "0.63 m, and an outer arc in colour from the handle, marked 1.18 m. On the open door, the two points are "
       "marked middle and handle. The angle at the hinge between the closed and the open door is marked pi/2.")


def bar(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


@figure("s15-10-door", size=(2.85, 2.5), alt=ALT)
def door(c):
    bar(c, -0.32, -W / 2, -0.03, W / 2, fill="light", color="ink", width=style.VECTOR)
    bar(c, DOOR_W + 0.03, -W / 2, DOOR_W + 0.3, W / 2, fill="light", color="ink", width=style.VECTOR)
    bar(c, 0.0, -T / 2, DOOR_W, T / 2, fill="white", color="muted", width=style.VECTOR, dash="dashed")
    bar(c, -T / 2, 0.0, T / 2, DOOR_W, fill="white", color="ink", width=style.VECTOR)
    deg = math.degrees(DOOR_TH)
    for r, s, col in zip(DOOR_R, DOOR_S, ("ink", "accent")):
        c.arc((0.0, 0.0), r, 4.0, deg - 4.0, arrow="->", color=col, width=style.VECTOR)
        c.point((r, 0.0), r=1.6)
        c.point((0.0, r), r=1.6)
    c.label(tuple(DOOR_R[1] * unit(45)), rf"{DOOR_S[1]:.2f}\ \mathrm{{m}}", pos=45, color="accent", gap=3)
    c.label(tuple(0.575 * unit(45)), rf"{DOOR_S[0]:.2f}\ \mathrm{{m}}", pos="center")
    c.text((-T / 2, DOOR_R[0]), "middle", pos="left")
    c.text((-T / 2, DOOR_R[1]), "handle", pos="left")
    c.angle((0.0, 0.0), (1.0, 0.0), (0.0, 1.0), label=r"\pi/2", r=16)
    axis_mark(c, (0.0, 0.0), 0.03)
