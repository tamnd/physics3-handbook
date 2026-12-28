"""S15, Chapter 8, fig:cmo-opening (the opening). A diver leaves a board, pikes, tucks and enters the water head
first. Each pose is drawn so that its centre of mass (from the segment masses of _s15_08a.pose) lies on one
parabola, the path of a thrown ball (no air drag). The poses are a sketch, not a measured dive.
"""

from _s15_08a import ENTRY, PIKE, TAKEOFF, TUCK, board, body, path_y, pose, water

import numpy as np

from phb.figlib import figure
from phb.figlib import style

H = 1.25                       # the height of the diver
TIP = 0.95                     # the end of the board
TOP_Y = 0.7                    # the top of the board
XT, YT = 1.95, 2.1            # the top of the parabola
X_PIKE, X_ENTRY = 1.38, 3.5

ALT = ("A diver on a parabola over water. On the left she stands on the end of a diving board with her arms up. "
       "Then she bends at the hips with straight legs, then she is folded into a tuck at the top of the curve, and "
       "near the water she is straight and head down, with her arms over her head. Each pose has the sign of a "
       "centre of mass, a circle in four quarters, and all the signs lie on one dashed curve. The first sign is "
       "marked centre of mass.")


@figure("s15-08-opening", size=(5.0, 2.5), alt=ALT)
def opening(c):
    j, g = pose(H, *TAKEOFF)
    x0 = TIP - 0.18
    y0 = TOP_Y + (g - j["foot"])[1]
    board(c, -0.15, TIP, TOP_Y)
    xs = np.linspace(x0, XT + np.sqrt(YT / ((YT - y0) / (XT - x0) ** 2)), 120)
    water(c, 0.05, xs[-1] + 0.4)
    c.curve([(x, path_y(x, x0, y0, XT, YT)) for x in xs], color="accent", width=style.VECTOR, dash="dashed")
    for x, p in ((x0, TAKEOFF), (X_PIKE, PIKE), (XT, TUCK), (X_ENTRY, ENTRY)):
        body(c, (x, path_y(x, x0, y0, XT, YT)), H, *p)
    c.segment((x0 - 0.06, y0 + 0.03), (x0 - 0.4, y0 + 0.3), color="ink", width=style.CONSTR)
    c.text((x0 - 0.42, y0 + 0.3), "centre of mass", pos="left")
