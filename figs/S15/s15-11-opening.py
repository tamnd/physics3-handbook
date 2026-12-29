"""S15, Chapter 11, fig:moi-opening (the opening and the Predict). A board leans on a pile of books, drawn in an
oblique view with four lanes. At the top of the board, one body sits in each lane, seen end on: a full can of drink
(front lane), an empty can, a solid ball and a ring (back lane). The drawing gives all four one radius. Each name
sits to the left of its body, beyond the top edge of the board.
"""

import math

import numpy as np
from _s15_11a import empty_can, full_can, ring, solid_ball

from phb.figlib import figure, style
from phb.figlib.tikz import tint

SLOPE = 15.0                                  # degrees, in the drawing only
LENGTH = 3.3                                  # along the board
R = 0.24                                      # radius of each body
DEPTH = np.array([0.44, 0.30])                # one lane, drawn oblique
LANES = 4
S = np.array([math.cos(math.radians(SLOPE)), -math.sin(math.radians(SLOPE))])   # down the board
N = np.array([math.sin(math.radians(SLOPE)), math.cos(math.radians(SLOPE))])    # out of the board
TOP = np.array([0.0, LENGTH * math.sin(math.radians(SLOPE))])                    # the front top corner
BOTTOM = TOP + LENGTH * S                                                         # the front bottom corner, on the ground
THICK = 0.07
BODIES = (("full can", full_can), ("empty can", empty_can), ("solid ball", solid_ball), ("ring", ring))

ALT = ("A board leans on a pile of three books on the left and rests on the ground on the right, drawn at a slant "
       "so that its top surface shows four lanes, from the front to the back. At the top end of the board, one "
       "round body sits in each lane, seen end on. From the front lane to the back lane they are labelled full can, "
       "empty can, solid ball and ring. The full can is filled with colour, the empty can is white with a tab on its "
       "end, the solid ball is grey, and the ring is a grey band with an empty middle.")


def P(v):
    return tuple(float(t) for t in v)


@figure("s15-11-opening", size=(4.75, 2.0), alt=ALT)
def opening(c):
    back = LANES * DEPTH
    c.segment((-1.45, 0.0), (BOTTOM[0] + back[0] + 0.25, 0.0), color="ink", width=style.VECTOR)
    # the books under the top end, in the front plane
    hb = (TOP[1] - THICK) / 3
    for k, (x0, w) in enumerate(((-0.55, 1.0), (-0.48, 0.92), (-0.58, 0.98))):
        c.rounded_rect(x0, k * hb, x0 + w, (k + 1) * hb, 0.02, color="ink", width=style.VECTOR, fill="light")
    # the board: the top surface, the front edge face, and the lines between the lanes
    c.polygon([P(TOP), P(BOTTOM), P(BOTTOM + back), P(TOP + back)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.82))
    c.polygon([P(TOP), P(BOTTOM), P(BOTTOM - (0, THICK)), P(TOP - (0, THICK))], color="ink", width=style.VECTOR,
              fill="light")
    for k in range(1, LANES):
        c.path([P(TOP + k * DEPTH), P(BOTTOM + k * DEPTH)], color="muted", width=style.CONSTR, dash="dashed")
    # the bodies, from the back lane to the front, and their names
    for k in reversed(range(LANES)):
        name, draw = BODIES[k]
        centre = TOP + 0.5 * S + R * N + (k + 0.5) * DEPTH
        draw(c, P(centre), R)
        c.text(P(TOP + (k + 0.5) * DEPTH + (-0.06, R)), name, pos="left")
