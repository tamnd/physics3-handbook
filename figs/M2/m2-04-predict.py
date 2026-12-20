"""M2, Chapter 4, fig:cpl-predict. The set-up of the prediction: two equal bottles on equal threads hang from one
slack string tied between two chairs. Bottle 1 is pulled aside by about a fifth of its thread, and bottle 2 hangs
at rest."""

import math

import numpy as np

from _m2_04 import bottle, chair, sag
from phb.figlib import WIDE, figure

ALT = ("Two chairs stand back to back, with a slack string between the tops of their backs. Two bottles hang on "
       "equal threads from the string. Bottle 1, on the left, is pulled aside to the left, so its thread is tilted. "
       "Bottle 2 hangs straight down at rest.")


@figure("m2-04-predict", size=(WIDE, 2.2), alt=ALT)
def predict(c):
    c.view(0, 8.5, 0, 4.4)
    floor = 0.3
    c.path([(0.1, floor), (8.4, floor)], color="ink", width=0.6)
    top1 = chair(c, 0.6, floor, h=3.6, w=0.6, facing=1)
    top2 = chair(c, 7.9, floor, h=3.6, w=0.6, facing=-1)
    s = sag(top1, top2, 0.3)
    c.path(s, color="ink", width=0.6)
    c.text((4.25, 3.95), "string", pos="center")
    L = 1.7
    for i, (x, dx) in enumerate(((3.2, -0.55), (5.3, 0.0))):
        y = float(np.interp(x, s[:, 0], s[:, 1]))
        end = (x + dx, y - math.sqrt(L * L - dx * dx))
        c.path([(x, y), end], color="ink", width=0.6)
        bottle(c, end, h=0.6, w=0.28, angle=math.degrees(math.asin(dx / L)))
        c.label((end[0] + 0.3, end[1] - 0.35), str(i + 1), pos="right")
    c.path([(3.2, 2.0), (3.2, 0.95)], color="muted", width=0.4, dash="dotted")
