"""S14, Chapter 9, fig:wgt-exr-drop-tower (exr:wgt-drop-tower, made up). A drop tower at a fair, drawn to scale in
height: the seat falls freely from rest for 2.50 s (30.66 m, TOWER_DF of _s14_09c), then the brakes stop it in 1.50 s
(18.39 m, TOWER_DB), a little above the ground. The seat is drawn at the top; dashed outlines show it where the brakes start
and where it stops. Two brackets on the right mark the two parts of the ride with their times. One canvas in inches.
"""

from _s14_09c import TOWER_DB, TOWER_DF, TOWER_TB, TOWER_TF

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.05                      # inches of the drawing for each metre
Y0 = 0.15                     # the height of the seat when it stops
SW, SH = 0.26, 0.16           # the size of the seat
TW = 0.16                     # the width of the tower
Y1 = Y0 + K * TOWER_DB        # the seat where the brakes start
Y2 = Y1 + K * TOWER_DF        # the seat at the top
XB = TW / 2 + 0.22            # the x of the brackets

assert (TOWER_TF, TOWER_TB) == (2.5, 1.5) and 2.5 < Y2 + SH < 2.9

ALT = ("A tall tower stands on hatched ground. A seat hangs on the side of the tower at its top. Dashed outlines show "
       "the seat lower down, where the brakes start, and near the ground, where it stops. A bracket on the right "
       "spans the upper part, from the top to the first dashed seat, marked free fall, 2.50 s. A shorter bracket below "
       "it spans the lower part, down to the second dashed seat, marked braking, 1.50 s.")


def seat(c, y, dash="solid"):
    """The seat with its base at the height y, on the left side of the tower."""
    x1 = -TW / 2
    c.path([(x1 - SW, y), (x1, y), (x1, y + SH), (x1 - SW, y + SH)], color="ink", width=style.CTRL, closed=True,
           fill=None if dash != "solid" else "muted!35", dash=dash)


def bracket(c, y0, y1, words):
    """A bracket from y0 to y1 at XB with its words on the right."""
    c.path([(XB - 0.05, y0), (XB, y0), (XB, y1), (XB - 0.05, y1)], color="ink", width=style.CTRL)
    c.text((XB, (y0 + y1) / 2), words, pos="right", gap=4)


@figure("s14-09-exr-drop-tower", size=(2.6, 3.1), alt=ALT)
def drop_tower(c):
    ph.ground(c, -0.7, 0.4, 0.0)
    top = Y2 + SH + 0.15
    c.path([(-TW / 2, 0.0), (TW / 2, 0.0), (TW / 2, top), (-TW / 2, top)], color="ink", width=style.CTRL, closed=True,
           fill="muted!15")
    seat(c, Y2)
    seat(c, Y1, dash="dashed")
    seat(c, Y0, dash="dashed")
    bracket(c, Y2, Y1, "free fall, 2.50 s")
    bracket(c, Y1, Y0, "braking, 1.50 s")
