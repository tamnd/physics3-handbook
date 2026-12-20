"""E1, Chapter 10, fig:far-exr-rotating-rod. A metal rod of length L turns at the angular speed omega about one end O,
in a uniform field into the page; its other end slides on a circular rail (Problem far-rotating-rod). Not to scale.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph
from _e1_10 import b_grid

L = 1.6                        # the length of the rod, the radius of the rail
TH = 40.0                      # the angle of the rod in the drawing, degrees
ARC = (-15.0, 105.0)           # the part of the rail that is drawn
TIP = np.array([L * math.cos(math.radians(TH)), L * math.sin(math.radians(TH))])
assert math.isclose(float(np.hypot(*TIP)), L)          # the far end of the rod is on the rail

ALT = ("A view from above. A metal rod turns counterclockwise about its end O, at the centre of a circular rail. Its "
       "other end touches the rail at the distance L from O. A curved arrow omega shows the turn, and crosses for a "
       "uniform field into the page fill the space round it.")


def _near_segment(p, a, b, d):
    p, a, b = (np.asarray(v, float) for v in (p, a, b))
    t = np.clip(np.dot(p - a, b - a) / np.dot(b - a, b - a), 0, 1)
    return np.hypot(*(p - a - t * (b - a))) < d


def _skip(x, y):
    r = math.hypot(x, y)
    ang = math.degrees(math.atan2(y, x))
    on_rail = abs(r - L) < 0.17 and ARC[0] - 8 < ang < ARC[1] + 8
    on_rod = _near_segment((x, y), (0, 0), TIP, 0.17)
    near_o = r < 0.3
    on_omega = abs(r - 0.62) < 0.17 and 48 < ang < 100
    on_label = math.hypot(x - 0.72 * TIP[0] + 0.2, y - 0.72 * TIP[1] - 0.15) < 0.2
    return on_rail or on_rod or near_o or on_omega or on_label


@figure("e1-10-exr-rotating-rod", size=(HALF, 2.3), alt=ALT)
def rotating_rod(c):
    b_grid(c, -0.3, 1.9, -0.6, 1.9, 0.44, sign=-1, r=0.07, skip=_skip)
    c.arc((0, 0), L, *ARC, color="muted", width=2.2)
    c.segment((0, 0), TIP, color="ink", width=2.0)
    c.point((0, 0), r=2.2)
    c.label((0, 0), "O", pos="below left", gap=3)
    c.point(TIP, r=1.8)
    c.label(0.5 * TIP, "L", pos=TH + 90, gap=3)
    c.arc((0, 0), 0.62, 55, 95, color="ink", width=style.VECTOR, arrow="->")
    c.label((0.62 * math.cos(math.radians(75)), 0.62 * math.sin(math.radians(75))), r"\omega", pos="above", gap=3)
    c.label((1.9, 1.9), r"\mathbf{B}", pos="right", color="accent", gap=6)
