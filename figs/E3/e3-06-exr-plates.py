"""E3, Chapter 6, fig:frs-exr-plates. A stack of four plates of glass, n = 1.5168, seen from the side: each plate 0.4
units thick, with air gaps of 0.7 units, so the eight surfaces are at x = 0, 0.4, 1.1, 1.5, 2.2, 2.6, 3.3 and 3.7.
The beam meets the stack along the normal in the text; here it is drawn slanted at 20 degrees from the normal, so
that the beams it splits into come apart on the page (13.03 degrees inside the glass, asserted). Every path is traced
by zigzag in _e3_06: the beam that passes all eight surfaces to the sensor (CURVE), the eight beams reflected once,
one at each surface, which leave to the left (VECTOR), and three beams reflected twice, which go on to the sensor
beside the beam that passes (CTRL): reflected at the second surface and again at the first, at the third and again at
the second, and at the fifth and again at the second. All the beams leave at distinct places and land on the sensor
(asserted: neighbouring beams at least 0.15 units apart, measured along the surface they leave).
"""

import numpy as np

from _e3_06 import N_GLASS, W, ray, snell, zigzag
from phb.figlib import figure, style

ALPHA = 20.0
assert round(snell(ALPHA, 1.0, N_GLASS), 2) == 13.03
D, G = 0.4, 0.7
XS = [k * (D + G) + e for k in range(4) for e in (0.0, D)]
NS = [N_GLASS if i % 2 == 0 else 1.0 for i in range(7)]
XL, XR = -2.0, 5.0
TOP, BOT = 0.9, -2.6
SY0, SY1 = -1.35, -3.1                            # the ends of the sensor

MAIN = zigzag(XS, NS, ALPHA, [0, 7], XR)
ONCE = [zigzag(XS, NS, ALPHA, [0, j, 0], XL) for j in range(1, 8)]
TURNS2 = ([0, 1, 0, 7], [0, 2, 1, 7], [0, 4, 1, 7])
TWICE = [zigzag(XS, NS, ALPHA, t, XR) for t in TURNS2]
K2 = [abs(t[1] - t[0]) + abs(t[2] - t[1]) for t in TURNS2]   # the index of the second turn in each path
IN = np.array([XL, (0.0 - XL) * np.tan(np.radians(ALPHA))])

assert np.allclose(XS, [0.0, 0.4, 1.1, 1.5, 2.2, 2.6, 3.3, 3.7])
_left = sorted([0.0] + [p[-2][1] for p in ONCE])
_right = sorted([MAIN[-2][1]] + [p[-2][1] for p in TWICE])
assert min(np.diff(_left)) > 0.15 and min(np.diff(_right)) > 0.15
assert min(p[-2][1] for p in TWICE + [MAIN]) > BOT + 0.2
assert all(SY1 + 0.15 < p[-1][1] < SY0 - 0.15 for p in TWICE + [MAIN])

ALT = ("A stack of four glass plates seen from the side, with air between them, and a sensor on the right. A beam comes "
       "in from the left, drawn slightly slanted so that the beams it splits into come apart. A thick line passes "
       "through all eight surfaces to the sensor. Eight thinner beams leave to the left, one reflected at each "
       "surface. Three still thinner beams were reflected twice, first at a surface further in and then back toward "
       "the sensor at a surface nearer the light; they reach the sensor below the beam that passes.")


def _beam(c, pts, k, width):
    """The part of the path pts after its k-th point, with an arrow on the last stretch, in the air."""
    if len(pts) - k > 2:
        c.path(pts[k:-1], color="accent", width=width)
    ray(c, pts[-2], pts[-1], color="accent", width=width, at=0.6)


@figure("e3-06-exr-plates", size=(W(0.8), 2.3), alt=ALT)
def exr_plates(c):
    for x0, x1 in zip(XS[0::2], XS[1::2]):
        c.path([(x0, TOP), (x1, TOP), (x1, BOT), (x0, BOT)], color="ink", width=style.CTRL, closed=True,
               fill="muted!35")
    c.text(((XS[0] + XS[-1]) / 2, BOT), "glass plates", pos="below", gap=3)
    c.polygon([(XR, SY0), (XR + 0.16, SY0), (XR + 0.16, SY1), (XR, SY1)], fill="ink", color="ink",
              width=style.CTRL)
    c.text((XR + 0.08, SY1), "sensor", pos="below", gap=3)
    for k, p in zip(K2, TWICE):
        _beam(c, p, k, style.CTRL)                # from the second turn on
    for j, p in zip(range(1, 8), ONCE):
        _beam(c, p, j, style.VECTOR)              # from the turn at surface j on
    ray(c, IN, MAIN[0], color="accent", width=style.CURVE, at=0.55)
    ray(c, MAIN[0], MAIN[0] + (XL, XL * np.tan(np.radians(ALPHA))), color="accent", width=style.VECTOR, at=0.6)
    _beam(c, MAIN, 0, style.CURVE)
