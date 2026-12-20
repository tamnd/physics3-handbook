"""M1, Chapter 10, fig:opening-ladder-angles. A ruler of 30 cm leans against the side of a box on a sheet of paper, at
five angles to the table: 75, 68, 62 and 55 degrees, where it stays, and 48 degrees, where its foot slides out. The
model of the ladder (a uniform ruler, friction mu_f = 0.35 at the foot and mu_w = 0.30 at the box) gives the least
angle tan(theta) = (1 - mu_w mu_f) / (2 mu_f), 52 degrees. Below the five scenes, a scale of the angle marks the five
angles and shades the band below the limit, where the model says that the ruler slips.
"""

import math

from _m1_10 import GROUND, add, ground, ladder_slip_deg, polar

from phb.figlib import FULL, figure, style, tint

ANGLES = [75, 68, 62, 55, 48]
LIMIT = ladder_slip_deg(0.35, 0.30)
assert round(LIMIT) == 52
STAYS = [a > LIMIT for a in ANGLES]
assert STAYS == [True, True, True, True, False]

L = 1.0        # the ruler, 30 cm, in the units of the drawing
STEP = 1.25    # the distance between two scenes
BOX_W, BOX_H = 0.3, 1.05

ALT = ("Five small scenes in a row. In each, a ruler leans against the left side of a box that stands on a table. The "
       "angles of the ruler to the table are 75, 68, 62, 55 and 48 degrees. The first four rulers stay. The last one, "
       "at 48 degrees, is drawn in colour with an arrow at its foot, which slides out. Below the scenes is a scale of "
       "the angle from 40 to 80 degrees, with a dot at each of the five angles. A shaded band from 40 to 52 degrees "
       "marks the angles at which the model says that the ruler slips.")


@figure("m1-10-opening-ladder-angles", size=(FULL, 2.7), alt=ALT)
def opening(c):
    x_end = (len(ANGLES) - 1) * STEP + 0.2 + BOX_W
    ground(c, -0.95, x_end + 0.1, 0.0, step=0.2, depth=0.12, color=GROUND)
    for i, (a, ok) in enumerate(zip(ANGLES, STAYS)):
        xw = i * STEP + 0.2           # the left face of the box
        c.polygon([(xw, 0), (xw + BOX_W, 0), (xw + BOX_W, BOX_H), (xw, BOX_H)], fill=tint("ink", 0.85), color="ink",
                  width=style.VECTOR)
        top = (xw, L * math.sin(math.radians(a)))
        foot = (xw - L * math.cos(math.radians(a)), 0.0)
        col = "ink" if ok else "accent"
        c.segment(foot, top, color=col, width=2.6)
        c.arc(foot, min(0.28, 0.8 * (xw - foot[0])), 0, a, color=col, width=style.CTRL)   # inside the gap
        if xw - foot[0] > 0.5:    # room between the foot and the box
            c.label(add(foot, polar(0.3, a / 2)), f"{a}^\\circ", pos="right", color=col)
        else:                     # a steep ruler: the label goes on the face of the box, next to the arc
            c.label((xw, 0.14), f"{a}^\\circ", pos="right", color=col)
        c.text(((foot[0] + xw + BOX_W) / 2, -0.12), "stays" if ok else "slips", pos="below",
               color="mutedtext" if ok else "accent")
        if not ok:
            c.arrow(add(foot, (-0.02, 0.1)), add(foot, (-0.24, 0.1)), color="accent", width=style.VECTOR)
    # the scale of the angle
    y0 = -0.75
    a0, a1 = 40, 80
    x0, x1 = -0.6, x_end - 0.2

    def X(a):
        return x0 + (a - a0) / (a1 - a0) * (x1 - x0)

    c.polygon([(X(a0), y0 - 0.1), (X(LIMIT), y0 - 0.1), (X(LIMIT), y0 + 0.1), (X(a0), y0 + 0.1)],
              fill=tint("accent", 0.8), color=tint("accent", 0.8), width=0.1)
    c.segment((X(a0), y0), (X(a1), y0), color="ink", width=style.AXIS)
    for a in range(a0, a1 + 1, 10):
        c.tick((X(a), y0), (0, 1))
        c.label((X(a), y0 - 0.08), f"{a}^\\circ", pos="below", tick=True)
    c.segment((X(LIMIT), y0 - 0.16), (X(LIMIT), y0 + 0.16), color="accent", width=style.VECTOR)
    c.label((X(LIMIT), y0 + 0.14), f"{round(LIMIT)}^\\circ", pos="above", color="accent")
    c.text(((X(a0) + X(LIMIT)) / 2, y0 + 0.12), "slips (model)", pos="above", color="accent")
    for a, ok in zip(ANGLES, STAYS):
        c.point((X(a), y0), color="ink" if ok else "accent", hollow=not ok, r=2.2)
