"""F4, Chapter 12, fig:tns-dumbbell. The dumbbell of section 3, drawn to 5 units per metre in the plane of the rod.

The axle is upright with omega = 10 rad/s up it; the rod, 0.40 m long, is at 30 degrees to the axle in the page,
with balls of 0.50 kg at its ends. L = (-0.173, 0, 0.100) kg m^2/s (asserted in _f4_12) is drawn at 3 units per
kg m^2/s, at right angles to the rod and 60 degrees from the axle. The cone that L sweeps as the body turns is a
dotted ellipse (its circle seen from a little above). The bearings are 0.30 m apart on the axle; the forces F on the
axle, 5.8 N, push left at the upper bearing and right at the lower one, so that their torque, 1.73 N m into the
page, turns L.
"""

import math

import numpy as np

from _f4_12 import DANG, DL, DLV, DW

from phb.figlib import WIDE, figure, style, tint

S, KL = 5.0, 3.0
TORQUE = DW * abs(DLV[0])
FB = TORQUE / 0.30
assert round(TORQUE, 2) == 1.73 and round(FB, 1) == 5.8

ALT = ("An upright axle with the spin omega pointing up it. A light rod crosses the axle at its centre, tilted 30 "
       "degrees from the axle, with a ball at each end. The highlighted arrow L starts at the centre and points up "
       "and to the left, at right angles to the rod and 60 degrees from the axle. A dotted ellipse round the axle at "
       "the height of its tip shows the cone it sweeps. Two small blocks on the axle above and below the rod are the "
       "bearings, with arrows F: to the left at the upper one, to the right at the lower one.")


@figure("f4-12-dumbbell", size=(WIDE, 2.6), alt=ALT)
def dumbbell(c):
    t = math.radians(DANG)
    u = np.array([math.sin(t), math.cos(t)])
    half = S * DL / 2
    c.path([(0, -1.45), (0, 1.45)], color="ink", width=style.CURVE)
    c.arrow((0, 1.45), (0, 1.85), color="ink", width=style.VECTOR)
    c.label((0, 1.85), "\\boldsymbol{\\omega}", pos="right", gap=3)
    for y in (0.75, -0.75):
        c.path([(-0.09, y - 0.07), (0.09, y - 0.07), (0.09, y + 0.07), (-0.09, y + 0.07)], color="ink",
               width=style.CTRL, closed=True, fill=tint("ink", 0.7))
    c.arrow((-0.12, 0.75), (-0.75, 0.75), color="ink", width=style.VECTOR)
    c.label((-0.75, 0.75), "\\mathbf{F}", pos="left", gap=2)
    c.arrow((0.12, -0.75), (0.75, -0.75), color="ink", width=style.VECTOR)
    c.label((0.75, -0.75), "\\mathbf{F}", pos="right", gap=2)
    c.path([-half * u, half * u], color="ink", width=style.VECTOR)
    for s in (-1, 1):
        c.circle(s * half * u, 0.13, color="ink", width=style.CTRL, fill=tint("ink", 0.55))
    lv = KL * np.array([DLV[0], DLV[2]])
    rad = abs(lv[0])
    a = np.radians(np.linspace(0, 360, 90))
    c.path(np.stack([rad * np.cos(a), lv[1] + 0.25 * rad * np.sin(a)], axis=1), color="muted", width=style.CTRL,
           dash="dotted", closed=True)
    c.arrow((0, 0), lv, color="accent", width=style.CURVE)
    c.label(lv, "\\mathbf{L}", pos="left", gap=3)
    c.arc((0, 0), 0.45, 90 - DANG, 90, color="ink", width=style.CTRL)
    c.label(0.45 * np.array([math.sin(t / 2), math.cos(t / 2)]), "30^\\circ", pos="above", size="small", gap=2)
    c.arc((0, 0), 0.3, 90, 90 + 60, color="ink", width=style.CTRL)
    c.label(0.3 * np.array([-math.sin(math.radians(30)), math.cos(math.radians(30))]), "60^\\circ", pos=120,
            size="small", gap=2)
