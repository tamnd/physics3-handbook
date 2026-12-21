"""F3, Chapter 6, fig:dvc-right-hand. The rule of the right hand for the direction of the curl.

A small square loop in a horizontal plane, with the flow along it counterclockwise as seen from above (arrows on its
sides). The hand is drawn as a sketch, as in fig:vec-right-hand of Chapter 1: three curved strokes, the fingers, curl
round the axis of the loop in the direction of the flow, and the thumb is the arrow of the curl along the axis, up.
"""

import math

import numpy as np

from phb.figlib import figure, style

H = 0.55                                    # the half side of the loop
assert np.cross((1, 0, 0), (0, 1, 0))[2] > 0    # counterclockwise from above gives a curl that points up

ALT = ("A small square loop lying flat, with arrows along its four sides going round it counterclockwise as seen "
       "from above. Three curved strokes, the fingers of a right hand, curl round the middle of the loop in the same "
       "direction as the arrows. A coloured arrow, the thumb, points straight up from the middle of the loop and is "
       "marked as the curl of v.")


def stroke(c, r, z, a0, a1, arrow=""):
    t = np.radians(np.linspace(a0, a1, 50))
    c.path([(r * math.cos(s), r * math.sin(s), z) for s in t], color="ink", width=style.VECTOR, arrow=arrow)


@figure("f3-06-right-hand", size=(3.6, 2.4), view=(35, 22), alt=ALT)
def hand(c):
    P = [np.array(p, float) for p in ((-H, -H, 0), (H, -H, 0), (H, H, 0), (-H, H, 0))]
    c.polygon3(P, fill="ink", k=0.9, opacity=0.7, edge="ink")
    for i in range(4):
        p, q = P[i], P[(i + 1) % 4]
        c.segment3(p + 0.3 * (q - p), p + 0.62 * (q - p), color="accent", width=style.CURVE, arrow=True)
    for k, z in enumerate((0.14, 0.28, 0.42)):
        stroke(c, 0.3 - 0.025 * k, z, -60, 200, arrow="->" if k == 2 else "")
    c.arrow3((0, 0, 0), (0, 0, 1.35), color="accent", width=style.CURVE)
    c.label((0, 0, 1.35), "\\nabla\\times\\mathbf{v}", pos="right", color="accent")
    c.text((-0.5, 0.4, 0.28), "fingers", pos="left", color="mutedtext")
    c.text((0, 0, 0.95), "thumb", pos="left", color="mutedtext")
