"""E3, Chapter 12, fig:grt-oblique. The grating equation, not to scale.

(a) A transmission grating: an opaque bar along the y axis with slits at y = -d, 0, d, 2d, the period d = 1. A plane
wave comes in from the lower left at theta_i = 20 degrees to the normal (the x axis) and leaves in the order m at
theta_m = 40 degrees; both angles count positive towards +y, the direction across the lines. Rays to and from the
slits A = (0, 0) and B = (0, d), arrows at 0.55 of each (ray of _e3_02). The foot P = B - d sin(theta_i) u_i of the
perpendicular from A on the incoming ray to B, and the foot Q = A + d sin(theta_m) u_m of the perpendicular from B on
the outgoing ray from A, make the two small right triangles APB and AQB (right angles at P and Q, asserted): their
short sides PB = d sin(theta_i) = 0.342 and AQ = d sin(theta_m) = 0.643 are drawn thick in the accent. The left half
of the normal through A and the right half of the normal through B are dashed, theta_i is marked at A and theta_m
at B, and the period d is marked between the slits at -d and 0.
(b) A reflection grating: a surface along the x axis with grooves 0.25 apart, drawn as a row of small notches. Light
comes in from the upper left at theta_i = 30 degrees and, taking lambda/d = 0.35, leaves on the side it came from in
the orders m = -1, 0, 1 at theta_m = 8.6, 30.0 and 58.2 degrees (grating_angle of _e3_12, asserted). The order 0
is the mirror direction: its angle to the normal equals theta_i, marked on both sides.
"""

import math

import numpy as np

from _e3_02 import mark, ray
from _e3_12 import W, grating_angle
from phb.figlib import figure, style
from phb.figlib import physics as ph

D = 1.0
TI, TM = 20.0, 40.0
UI = np.array([math.cos(math.radians(TI)), math.sin(math.radians(TI))])
UM = np.array([math.cos(math.radians(TM)), math.sin(math.radians(TM))])
A = np.array([0.0, 0.0])
B = np.array([0.0, D])
P = B - D * math.sin(math.radians(TI)) * UI
Q = A + D * math.sin(math.radians(TM)) * UM
assert abs(np.dot(A - P, UI)) < 1e-12 and abs(np.dot(B - Q, UM)) < 1e-12
assert round(np.linalg.norm(B - P), 3) == 0.342 and round(np.linalg.norm(Q - A), 3) == 0.643

TI_B, LD = 30.0, 0.35
ANG = {m: grating_angle(m, LD, 1.0, TI_B) for m in (-1, 0, 1)}
assert [round(ANG[m], 1) for m in (-1, 0, 1)] == [8.6, 30.0, 58.2] and grating_angle(2, LD, 1.0, TI_B) is None
SLITS = (-D, 0.0, D, 2 * D)
GAP = 0.07
LEN = 1.9

ALT = ("Two sketches, not to scale. (a) A transmission grating, an upright bar with slits a distance d apart. A "
       "plane wave comes in from the lower left at the angle theta i to the normal and leaves to the upper right in "
       "the order m at the angle theta m. Two neighbouring rays come in and two go out. Two small right triangles "
       "between the two slits pick out the extra paths: the side d sin theta i on the incoming side, and the side "
       "d sin theta m on the outgoing side. (b) A reflection grating, a grooved surface. Light comes in from the "
       "upper left at theta i, and the orders m = minus 1, 0 and 1 leave upwards on the same side. The order 0 "
       "leaves at the angle theta i on the other side of the normal, the mirror direction.")


def unit(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


@figure("e3-12-oblique", size=(W(1.0), 2.35), panels=2, share=True, ratios=(1.15, 1.0), alt=ALT)
def oblique(a, b):
    # (a) the bar of the grating with its slits
    ends = [-1.55] + [y for s in SLITS for y in (s - GAP, s + GAP)] + [2.55]
    for y0, y1 in zip(ends[::2], ends[1::2]):
        a.polygon([(-0.05, y0), (0.05, y0), (0.05, y1), (-0.05, y1)], fill="ink", color=None)
    a.segment((-1.75, 0.0), (0.0, 0.0), color="ink", width=style.CTRL, dash="dashed")
    for s in (A, B):
        ray(a, s - LEN * UI, s, color="ink", width=style.VECTOR)
        ray(a, s, s + LEN * UM, color="ink", width=style.VECTOR)
    a.segment(A, P, color="ink", width=style.CONSTR)
    a.segment(B, Q, color="ink", width=style.CONSTR)
    a.segment(P, B, color="accent", width=2.0)
    a.segment(A, Q, color="accent", width=2.0)
    a.right_angle(P, A, B)
    a.right_angle(Q, A, B)
    a.label((P + B) / 2, r"d\sin\theta_\mathrm{i}", pos="above left", gap=2)
    a.label((A + Q) / 2, r"d\sin\theta_m", pos="below right", gap=2)
    a.angle(A, A + (-1, 0), A - UI, r"\theta_\mathrm{i}", r=24)
    a.segment(B, B + (1.2, 0.0), color="ink", width=style.CTRL, dash="dashed")
    a.angle(B, B + (1, 0), B + UM, r"\theta_m", r=24)
    ph.dimension(a, (0.0, -D + GAP), (0.0, -GAP), "d", offset=0.3, color="ink")
    # (b) the reflection grating, its normal, the light in and the orders out
    xs = np.arange(-1.5, 1.5 + 1e-9, 0.25)
    prof = [(-1.62, 0.0)]
    for x in xs:
        prof += [(x - 0.06, 0.0), (x - 0.06, -0.06), (x + 0.06, -0.06), (x + 0.06, 0.0)]
    prof += [(1.62, 0.0)]
    b.path(prof + [(1.62, -0.2), (-1.62, -0.2)], color="ink", width=style.CTRL, closed=True, fill="light")
    b.segment((0.0, 0.0), (0.0, 1.45), color="ink", width=style.CTRL, dash="dashed")
    o = np.array([0.0, 0.0])
    src = o + LEN * unit(90.0 + TI_B)
    ray(b, src, o, color="ink", width=style.VECTOR)
    for m in (-1, 0, 1):
        tip = o + (LEN if m != 0 else 1.75) * unit(90.0 - ANG[m])
        ray(b, o, tip, color="accent" if m == 0 else "ink", width=style.VECTOR)
        b.label(tip, rf"m = {m}", pos="above" if m != 1 else "right", gap=2)
    mark(b, o, src, o + (0, 1), r"\theta_\mathrm{i}", r=50)
    mark(b, o, o + (0, 1), o + unit(90.0 - ANG[0]), r"\theta_\mathrm{i}", r=50)
