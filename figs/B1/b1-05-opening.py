"""B1, Chapter 5, fig:bik-opening, the opening. The tracks of a bicycle that rode from left to right over wet ground,
from the model of the two tracks in _b1_05.py: the back contact runs along a smooth curve y(x), a sum of two sines
for the small corrections of the rider, and the front contact is the wheelbase w = 1.0 m ahead along the tangent.
The asserts check that the front track swings farther to the side than the back track and crosses it."""

import math

import numpy as np

from phb.figlib import FULL, figure

from _b1_05 import W, tracks

A1, L1, A2, L2, P2 = 0.16, 4.2, 0.06, 2.3, 1.0
K1, K2 = 2 * math.pi / L1, 2 * math.pi / L2


def y(x):
    return A1 * np.sin(K1 * x) + A2 * np.sin(K2 * x + P2)


def dy(x):
    return A1 * K1 * np.cos(K1 * x) + A2 * K2 * np.cos(K2 * x + P2)


XS = np.linspace(-1.0, 11.0, 1201)
BACK, FRONT = tracks(XS, y, dy, W)
IN_B = BACK[(BACK[:, 0] >= 0) & (BACK[:, 0] <= 10.5)]
IN_F = FRONT[(FRONT[:, 0] >= 0) & (FRONT[:, 0] <= 10.5)]
assert np.abs(IN_F[:, 1]).max() > 1.4 * np.abs(IN_B[:, 1]).max()
GAP = np.interp(IN_F[:, 0], BACK[:, 0], BACK[:, 1]) - IN_F[:, 1]
assert (np.diff(np.sign(GAP)) != 0).sum() >= 4

ALT = ("Two tracks on the ground seen from above, running from left to right across the figure. The track labelled "
       "back wheel is a smooth, gently winding solid curve. The track labelled front wheel is dashed; it swings "
       "farther to each side and crosses the back track again and again. An arrow at the right points to the "
       "right.")


@figure("b1-05-opening", size=(FULL, 1.5), alt=ALT)
def opening(c):
    c.view(0, 11.2, -0.9, 0.9)
    c.path(IN_B, color="ink", width=1.2)
    c.path(IN_F, color="accent", width=1.2, dash="dashed")
    c.arrow((10.65, 0), (11.15, 0), color="ink")
    j = int(np.argmax(np.where((IN_F[:, 0] > 2) & (IN_F[:, 0] < 8), GAP, -9)))     # the front track far below
    i = int(np.argmin(np.abs(IN_B[:, 0] - 6.9)))                                    # both tracks low here
    c.text(IN_B[i] + (0.0, 0.15), "back wheel", pos="above")
    c.text(IN_F[j], "front wheel", pos="below", color="accent")
