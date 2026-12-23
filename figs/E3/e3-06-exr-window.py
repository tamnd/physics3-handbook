"""E3, Chapter 6, fig:frs-exr-window. Double glazing seen from the side: two vertical sheets of glass, n = 1.5168,
0.55 units thick, with an air gap of 1.3 units between them; the four surfaces are at x = 0, 0.55, 1.85 and 2.4. The
beam meets the first sheet along the normal in the text; here it is drawn slanted at 20 degrees from the normal, so
that the beams it splits into come apart on the page (13.03 degrees inside the glass by Snell's law, asserted). Every
path is traced by zigzag in _e3_06: the beam that passes all four surfaces (CURVE), the four beams reflected once,
one at each surface, which leave to the left (VECTOR), and two beams reflected twice, which leave to the right with
the beam that passes (CTRL): one reflected at the second surface and again at the first, inside the first sheet, and
one reflected at the third surface and again at the second, across the gap. The beams leave at distinct places
(asserted: neighbouring beams at least 0.2 units apart, measured along the surface they leave).
"""

import numpy as np

from _e3_06 import N_GLASS, W, ray, snell, zigzag
from phb.figlib import figure, style

ALPHA = 20.0
assert round(snell(ALPHA, 1.0, N_GLASS), 2) == 13.03
D, G = 0.55, 1.3
XS = [0.0, D, D + G, 2 * D + G]
NS = [N_GLASS, 1.0, N_GLASS]
XL, XR = -2.2, 4.6
TOP, BOT = 1.0, -2.0

MAIN = zigzag(XS, NS, ALPHA, [0, 3], XR)
ONCE = [zigzag(XS, NS, ALPHA, [0, j, 0], XL) for j in (1, 2, 3)]
TURNS2 = ([0, 1, 0, 3], [0, 2, 1, 3])
TWICE = [zigzag(XS, NS, ALPHA, t, XR) for t in TURNS2]
K2 = [abs(t[1] - t[0]) + abs(t[2] - t[1]) for t in TURNS2]   # the index of the second turn in each path
IN = np.array([XL, (0.0 - XL) * np.tan(np.radians(ALPHA))])

_left = sorted([0.0] + [p[-2][1] for p in ONCE])
_right = sorted([MAIN[-2][1]] + [p[-2][1] for p in TWICE])
assert min(np.diff(_left)) > 0.2 and min(np.diff(_right)) > 0.2
assert min(p[-2][1] for p in ONCE + TWICE + [MAIN]) > BOT + 0.2

ALT = ("Double glazing seen from the side: two vertical sheets of glass with an air gap between them. A beam comes in "
       "from the left, drawn slightly slanted so that the beams it splits into come apart. A thick line passes through "
       "all four surfaces and leaves on the right. At each of the four surfaces part of the light reflects, and four "
       "thinner beams leave to the left, one from each surface. Two still thinner beams were reflected twice, once at "
       "the second surface and again at the first, and once at the third surface and again at the second; they leave "
       "on the right below the beam that passes.")


def _sheet(c, x0, x1):
    c.path([(x0, TOP), (x1, TOP), (x1, BOT), (x0, BOT)], color="ink", width=style.CTRL, closed=True,
           fill="muted!35")
    c.text(((x0 + x1) / 2, BOT), "glass", pos="below", gap=3)


def _beam(c, pts, k, width):
    """The part of the path pts after its k-th point, with an arrow on the last stretch, in the air."""
    if len(pts) - k > 2:
        c.path(pts[k:-1], color="accent", width=width)
    ray(c, pts[-2], pts[-1], color="accent", width=width, at=0.6)


@figure("e3-06-exr-window", size=(W(0.8), 2.75), alt=ALT)
def exr_window(c):
    _sheet(c, XS[0], XS[1])
    _sheet(c, XS[2], XS[3])
    c.text(((XS[1] + XS[2]) / 2, TOP), "air gap", pos="above", gap=3)
    for k, p in zip(K2, TWICE):
        _beam(c, p, k, style.CTRL)                # from the second turn on
    for j, p in zip((1, 2, 3), ONCE):
        _beam(c, p, j, style.VECTOR)              # from the turn at surface j on
    ray(c, IN, MAIN[0], color="accent", width=style.CURVE, at=0.55)
    ray(c, MAIN[0], MAIN[0] + (-2.0, -2.0 * np.tan(np.radians(ALPHA))), color="accent", width=style.VECTOR, at=0.6)
    _beam(c, MAIN, 0, style.CURVE)
