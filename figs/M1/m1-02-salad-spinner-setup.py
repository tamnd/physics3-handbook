"""M1, Chapter 2, fig:salad-spinner-setup.

The set-up of lab:salad-spinner, not to scale. (a) From above: the basket, its axis, and the phone standing on one long
edge with its back against the wall of the basket, packed in with cloth; the sensor is a dot inside the phone, at the
distance r from the axis; omega is the turn of the basket. (b) From the side: the bowl, the basket inside it, the lid
and its handle, and the phone upright in the basket.
"""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

RB = 2.0                     # the radius of the basket in the drawing
CH = 1.5                     # half the length of the phone (a chord of the basket)
D = math.sqrt(RB * RB - CH * CH)
T = 0.22                     # the thickness of the phone

ALT = ("Not to scale. Left, from above: a circular basket with a dot at its axis and a curved arrow omega. A phone "
       "stands on its edge against the top part of the wall, as a thin rectangle along a chord, with cloth packed "
       "round it. A dot inside the phone marks the sensor, and an arrow r goes from the axis to it. Right, from the "
       "side: a bowl with a closed lid and a handle on top; inside, the basket holds the phone upright.")


@figure("m1-02-salad-spinner-setup", size=(FULL, 2.5), panels=2, ratios=(1, 1.2), alt=ALT)
def setup(a, b):
    o = np.array([0.0, 0.0])
    a.circle(o, RB + 0.2, color="muted", width=0.6)
    a.circle(o, RB, color="ink", width=0.8)
    a.point(o, None, r=1.4)
    # cloth: a light region between the wall of the basket and the phone, and in front of the phone
    arc = [(RB * math.cos(t), RB * math.sin(t)) for t in np.radians(np.linspace(25, 155, 30))]
    y0 = D - T - 0.25
    a.region([*arc, (-CH - 0.2, y0), (CH + 0.2, y0)], color="muted", k=0.85)
    a.polygon([(-CH, D), (CH, D), (CH, D - T), (-CH, D - T)], color="ink", width=0.8, fill="white")
    s = np.array([0.45, D - T / 2])
    a.point(s, None, color="accent", r=2.0)
    a.arrow(o, s, color="accent", width=1.0, label="r", at=0.55, pos="right")
    a.arc(o, 0.55, 200, 320, color="ink", width=0.6, arrow="->")
    a.label((0, -0.55), r"\omega", pos="below")
    a.label((-CH, D + 0.1), r"\text{phone}", pos="above left")
    a.label((0, D - T - 0.25), r"\text{cloth}", pos="below", color="muted")
    a.caption = "from above"
    # (b) from the side
    ph.ground(b, -2.6, 2.6, 0.0)
    b.path([(-2.3, 2.0), (-2.1, 0.0), (2.1, 0.0), (2.3, 2.0)], color="ink", width=0.8)
    b.path([(-2.0, 1.9), (-1.85, 0.15), (1.85, 0.15), (2.0, 1.9)], color="muted", width=0.6, dash="dashed")
    b.polygon([(-2.45, 2.0), (2.45, 2.0), (2.45, 2.2), (-2.45, 2.2)], color="ink", width=0.8)
    b.polygon([(-0.12, 2.2), (0.12, 2.2), (0.12, 2.8), (-0.12, 2.8)], color="ink", width=0.6)
    b.segment((0.0, 2.8), (0.7, 2.8), color="ink", width=1.0)
    b.segment((0.7, 2.8), (0.7, 3.2), color="ink", width=1.0)
    b.segment((0.0, 0.15), (0.0, 2.0), color="muted", width=0.4, dash="dash dot")
    b.polygon([(-1.4, 0.15), (1.4, 0.15), (1.4, 0.95), (-1.4, 0.95)], color="ink", width=0.8, fill="white")
    b.label((1.4, 0.55), r"\text{phone}", pos="right")
    b.label((2.45, 2.1), r"\text{lid}", pos="right")
    b.label((0.7, 3.2), r"\text{handle}", pos="right")
    b.label((-1.9, 1.2), r"\text{basket}", pos="right", color="muted")
    b.caption = "from the side"
