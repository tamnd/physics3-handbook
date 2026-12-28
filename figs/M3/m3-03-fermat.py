"""M3, Chapter 3, fig:act-fermat. Two principles of the same form, in units of the drawing. (a) Light from A = (0, 1.0)
in air to B = (4, -0.9) in water (n = 1.33), along broken paths through the surface y = 0 at x = 0.8, 1.4, 2.6, 3.2
and 3.7 (grey) and the true ray (ink) through the point where the time is stationary, found by bisection; there
sin(theta_1) = 1.33 sin(theta_2), Snell's law. (b) The throw of @ex:act-throw (in metres): the paths z_a with a =
0.4, 0.7, 1.3 and 1.6 and the true path bent by 0.3 sin(2 pi t/T) (grey), and the true path (ink)."""

import math

import numpy as np

import _m3_03 as k
from phb.figlib import FULL, figure, style

NW = 1.33
PA, PB = np.array([0.0, 1.0]), np.array([4.0, -0.9])


def slope(s):
    """The derivative of the time of the broken path through (s, 0), times the speed of light in air."""
    return s / math.hypot(s, PA[1]) - NW * (PB[0] - s) / math.hypot(PB[0] - s, PB[1])


lo, hi = 0.0, 4.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (lo, mid) if slope(mid) > 0 else (mid, hi)
S_TRUE = (lo + hi) / 2
SIN1 = S_TRUE / math.hypot(S_TRUE, PA[1])
SIN2 = (PB[0] - S_TRUE) / math.hypot(PB[0] - S_TRUE, PB[1])
assert abs(SIN1 - NW * SIN2) < 1e-9 and 2.6 < S_TRUE < 3.2
TS = np.linspace(0, k.T, 201)
XS = k.VX * TS
TRUE = np.array([k.z_true(t) for t in TS])
ALT = ("Two panels. (a) A level surface parts air above from shaded water below. From a point A in the air to a point "
       "B in the water run several broken lines in grey, each bending at a different point of the surface, and one "
       "black ray that bends where the time is stationary. (b) Between two hands at the same height run several "
       "grey paths, low and high arcs and a wavy one, and the black arc of the true throw.")


@figure("m3-03-fermat", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def fermat(a, b):
    a.view(-0.3, 4.3, -1.15, 1.25)
    a.region([(-0.3, 0), (4.3, 0), (4.3, -1.15), (-0.3, -1.15)], color="series1")
    a.segment((-0.3, 0), (4.3, 0), color="ink", width=style.CTRL)
    for s in (0.8, 1.4, 2.6, 3.2, 3.7):
        a.path([PA, (s, 0.0), PB], color="muted", width=style.CTRL)
    a.path([PA, (S_TRUE, 0.0), PB], color="ink", width=style.VECTOR)
    a.point(PA, "A", pos="left", color="ink", r=2.0)
    a.point(PB, "B", pos="right", color="ink", r=2.0)
    a.text((3.7, 0.75), "air")
    a.text((0.5, -0.75), "water")
    a.caption = "light: a stationary time"
    b.view(-0.3, 4.3, -0.4, 2.1)
    for zs in (0.4 * TRUE, 0.7 * TRUE, 1.3 * TRUE, 1.6 * TRUE, TRUE + 0.3 * np.sin(2 * math.pi * TS / k.T)):
        b.path(np.stack([XS, zs], axis=1), color="muted", width=style.CTRL)
    b.path(np.stack([XS, TRUE], axis=1), color="ink", width=style.VECTOR)
    for x in (0.0, k.D):
        b.point((x, 0.0), color="ink", r=2.0)
    b.caption = "a ball: a stationary action"
