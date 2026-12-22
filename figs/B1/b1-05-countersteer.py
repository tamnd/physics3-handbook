"""B1, Chapter 5, fig:bik-countersteer, Section 2 (countersteering). A turn to the left at 20 km/h from the model of
eq:bik-steer-lean with the rider's rule of _b1_05.py, which brings the lean to 17.5 degrees, the lean of a turn of
10 m (ex:bik-lean-20). Four frames: (a) before the turn; (b) 0.1 s, the rider steers to the right and the lean has
just started to the left; (c) 0.6 s, the rider steers to the left; (d) 2.5 s, near the steady turn. Top: the bicycle
from above at the heading of the model, with the steer angle drawn three times larger; the dashed line is the first
direction of travel. Bottom: the bicycle from behind at the lean of the model. The curved arrows show the way the
lean moves, and the straight arrow the way the contacts move to the side. The asserts check the signs that the
caption states."""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

from _b1_05 import countersteer, rear, rot, top

T, PHI, DPHI, PSI, X, Y, DELTA = countersteer(3.0)


def at(t: float):
    i = int(round(t / 0.001))
    return math.degrees(PHI[i]), math.degrees(DPHI[i]), math.degrees(PSI[i]), math.degrees(DELTA[i])


FR = [(0.0, 0.0, 0.0, 0.0), at(0.1), at(0.6), at(2.5)]
assert DELTA[0] < 0 and abs(math.degrees(DELTA[0]) + 3.9) < 0.05     # the first steer is to the right
b, c_, d = FR[1], FR[2], FR[3]
assert b[3] < 0 and b[2] < 0 and b[1] > 0 and 0 < b[0] < 1             # (b) steer right, heading right, lean starts
assert c_[3] > 0 and c_[1] > 0 and c_[0] > 5                            # (c) steer left, the lean grows
assert abs(d[0] - 17.5) < 0.5 and d[3] > 0 and d[2] > 45                # (d) near the steady turn
SCALE = 3.0                                                             # the steer angles are drawn 3 times larger
YT = 2.3

ALT = ("Four frames side by side, labelled a to d. In each, the top shows a bicycle from above with a dashed "
       "vertical line, the first direction of travel, and the bottom shows the bicycle and its rider from behind. "
       "In a, the bicycle points straight up the dashed line and stands upright. In b, the front wheel is turned "
       "to the right, the bicycle is still nearly upright, a curved arrow above the rider points to the left and "
       "an arrow on the ground points to the right. In c, the front wheel is turned to the left and the bicycle "
       "leans a little to the left, with a curved arrow pointing to the left. In d, the bicycle from above points "
       "up and to the left, about half way to a right angle with the dashed line, with the front wheel turned to "
       "the left, and from behind it leans to the left by about 17 degrees.")


@figure("b1-05-countersteer", size=(FULL, 3.0), panels=4, alt=ALT)
def countersteer_fig(*cs):
    caps = ("straight", "after 0.1 s", "after 0.6 s", "after 2.5 s")
    for k, (cv, (phi, dphi, psi, delta), cap) in enumerate(zip(cs, FR, caps)):
        cv.caption = cap
        cv.segment((0, YT - 0.5), (0, YT + 1.6), color="muted", width=0.6, dash="dashed")
        u = rot((0, 1), psi)
        top(cv, (-0.5 * u[0], YT + 0.5 - 0.5 * u[1]), psi, SCALE * delta)
        ph.ground(cv, -0.8, 0.6, 0.0)
        rear(cv, (0, 0), phi)
        if dphi > 1.0:
            cv.arc((0, 0), 1.8, 98 + phi, 110 + phi, color="ink", width=0.9, arrow="->")
        if k == 1:
            cv.arrow((-0.15, -0.3), (0.3, -0.3), color="ink")
        cv.view(-1.0, 0.75, -0.45, YT + 1.7)
    assert np.all(np.diff(T) > 0)
