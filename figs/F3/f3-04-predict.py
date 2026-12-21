"""F3, Chapter 4, fig:mul-predict. Four bodies of one mass and one radius at the top of one slope: which arrives first?

A wide ramp in an oblique view (the depth runs up and to the right). At the top, on one starting line across the ramp
and one lane apart, stand a ring (a thick outline with an empty centre), a disc (light grey), a thin spherical shell
(a thin outline) and a solid ball (darker grey), all of the same radius, drawn in their planes of rolling;
neighbouring bodies do not overlap (asserted), and their names stand on the left of the top edge. A chequered
finishing line crosses the ramp at the foot. The figure shows no numbers and no times: the reader predicts the order
before reading on.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

ANG = 22.0                                  # the slope as drawn (degrees)
BASE = 7.2                                  # the length of the base of the ramp
DEPTH = np.array([0.62, 0.42])              # one lane deep, in the oblique view
LANES = 4
RB = 0.3                                    # the radius of every body
START = 0.35                                # the starting line, this far down the slope from the top edge
NAMES = ("ring", "disc", "thin spherical shell", "solid ball")
U = np.array([math.cos(math.radians(ANG)), -math.sin(math.radians(ANG))])      # down the slope
N = np.array([math.sin(math.radians(ANG)), math.cos(math.radians(ANG))])       # out of the slope
H = BASE * math.tan(math.radians(ANG))
TOP = np.array([0.0, H])
FOOT = np.array([BASE, 0.0])
assert np.hypot(*DEPTH) > 2 * RB + 0.1      # neighbouring bodies stay apart

ALT = ("A wide ramp seen from the front and a little from above, falling to the right. At the top, on one starting "
       "line across the ramp, stand four round bodies of the same size, one behind the other, named on the left from "
       "front to back: a ring, drawn as a thick circle with an empty centre; a disc, filled light grey; a thin "
       "spherical shell, drawn as a thin circle; and a solid ball, filled darker grey. A chequered finishing line "
       "crosses the ramp at its foot. There are no numbers.")


@figure("f3-04-predict", size=(FULL, 2.4), alt=ALT)
def predict(c):
    back = LANES * DEPTH
    c.polygon([(0, 0), FOOT, TOP], fill=tint("muted", 0.82), width=style.VECTOR)
    c.polygon([TOP, FOOT, FOOT + back, TOP + back], fill=tint("muted", 0.92), width=style.VECTOR)
    c.polygon([FOOT, FOOT + (1.2, 0), FOOT + (1.2, 0) + back, FOOT + back], fill=tint("muted", 0.95),
              color="muted", width=style.CTRL)
    cells, rows, step = 8, 2, 0.11
    for i in range(cells):
        for j in range(rows):
            p = FOOT - (j + 1) * step * U + i * back / cells
            q = p + back / cells
            fill = "ink" if (i + j) % 2 == 0 else "white"
            c.polygon([p, q, q + step * U, p + step * U], fill=fill, color="ink", width=style.CONSTR)
    c.text(FOOT + back + (0.1, 0.22), "finish", pos="right")
    c.segment(TOP + START * U, TOP + START * U + back, color="ink", width=style.CTRL)
    for k in reversed(range(LANES)):
        p = TOP + (START + RB) * U + (k + 0.5) * DEPTH + RB * N
        if k == 0:                          # the ring: a thick rim and an empty centre
            c.circle(p, RB, color="ink", width=2.6, fill="white")
        elif k == 1:                        # the disc
            c.circle(p, RB, color="ink", width=style.VECTOR, fill=tint("ink", 0.85))
        elif k == 2:                        # the thin spherical shell
            c.circle(p, RB, color="ink", width=style.CONSTR, fill="white")
        else:                               # the solid ball
            c.circle(p, RB, color="ink", width=style.VECTOR, fill=tint("ink", 0.55))
        edge = TOP + (p[1] - H) / DEPTH[1] * DEPTH          # the top edge of the ramp at the height of the body
        c.text(edge - (0.12, 0), NAMES[k], pos="left")
