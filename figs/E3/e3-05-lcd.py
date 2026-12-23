"""E3, Chapter 5, fig:pol-lcd. One pixel of a twisted nematic display, drawn in space (View of _e3_05, Z up the page,
the layers in planes Z = const), with the light from the back going up: unpolarized light (a star of double arrows),
the lower polarizer (axis along X, a disc with short lines, disc3), the liquid crystal layer between two glass plates,
and the upper polarizer, crossed (axis along Y).
(a) No voltage: the rods (the molecules) lie in the plane of the layer and turn from 0 at the bottom to 90 degrees at
the top in five steps; the polarization, the double arrows at the centre, follows them, so the light leaves along Y
and passes the upper polarizer: bright.
(b) With a voltage across the layer (a battery between the glass plates): the rods stand along the field (along Z),
the polarization stays along X, and the crossed upper polarizer stops the light: dark (cos^2 90 = 0, asserted).
The figure is drawn from the bottom up, which is back to front for an eye above the layers.
"""

import math

import numpy as np

from _e3_05 import W, View, disc3, stroke
from phb.figlib import figure, style
from phb.figlib import physics as ph

VIEW = View((0.6, -0.6, 0.25), (0, 0, 1))        # a low eye on the diagonal: X and Y show alike, the layers apart
assert VIEW.depth((0, 0, 1)) > 0                     # the eye is above the layers
EX, EY, EZ = np.eye(3)
R = 1.3                                              # the radius of the polarizers, the half side of the cell
Z_LO, Z_G0, Z_G1, Z_UP = -0.4, 0.9, 3.5, 4.8
HEIGHTS = np.linspace(1.66, 2.74, 5)
TWIST = np.linspace(0.0, 90.0, 5)
assert TWIST[-1] - TWIST[0] == 90.0
assert abs(math.cos(math.radians(90.0)) ** 2) < 1e-12
COLS = (-0.95, 0.95)
HALF_ROD, HALF_E = 0.2, 0.34
HALF_STAND = 0.08                                    # the half length on the page of a rod that stands up
assert COLS[1] - HALF_ROD - HALF_E >= 0.2            # the rods stay clear of the arrows of E at the centre

ALT = ("Two panels, each one pixel of a display drawn at a slant, with the light coming up the page from below. At the "
       "bottom a star of double arrows is the unpolarized light from the back. It passes a round lower polarizer "
       "with its axis along one side of the cell, then a layer of liquid crystal between two glass plates, then a "
       "round upper polarizer with its axis at a right angle to the first. (a) No voltage: the rods of the liquid "
       "crystal lie flat and turn by 90 degrees from the bottom of the layer to the top; the double arrows of the "
       "field at the centre turn with them, and the light passes the upper polarizer: bright. (b) With a voltage "
       "from a battery across the layer: the rods stand up, the field keeps its first direction, and the upper "
       "polarizer stops the light: dark.")


def _dir(phi):
    a = math.radians(phi)
    return math.cos(a) * EX + math.sin(a) * EY


def _plate(c, z, color="muted"):
    corners = [(-R, -R, z), (R, -R, z), (R, R, z), (-R, R, z)]
    c.path(VIEW.P(np.array(corners)), color=color, width=style.CTRL, closed=True, fill="muted!8", opacity=0.35)


# on the page the rods stay clear of the edges of the glass plates, and the polarizers clear of the plates
_up = VIEW.P(np.array([(0, 0, 1.0)]))[0] - VIEW.P(np.array([(0, 0, 0.0)]))[0]
_sq = VIEW.P(np.array([(x, y, 0) for x in (-R, R) for y in (-R, R)]))
_dk = VIEW.P(np.array([(R * math.cos(t), R * math.sin(t), 0) for t in np.linspace(0, 2 * math.pi, 73)]))
assert abs(_up[0]) < 1e-9 and (Z_G0 - Z_LO) * _up[1] - _sq[:, 1].max() - _dk[:, 1].max() > 0.3
assert (Z_UP - Z_G1) * _up[1] - _sq[:, 1].max() - _dk[:, 1].max() > 0.3
# a rod at height z and the far edge of the lower plate (or the near edge of the upper one) at the same place across
# the page are _sq.max apart in height on the page less (z - Z_G0) (or (Z_G1 - z)) times _up
assert (HEIGHTS[0] - Z_G0) * _up[1] - _sq[:, 1].max() > 0.2 and (Z_G1 - HEIGHTS[-1]) * _up[1] - _sq[:, 1].max() > 0.2
# the corners of the cell are at the beam and at the far left and right, clear of the rods (at COLS) on the page
_cx = np.sort(np.abs(_sq[:, 0]))
# and on the page the rods (at any twist) stay clear of the arrows of E at the centre
_sx = [abs(VIEW.P(np.array([_dir(f)]))[0][0]) for f in np.linspace(0, 90, 91)]
assert VIEW.P(np.array([(COLS[1], 0, 0)]))[0][0] - (HALF_ROD + HALF_E) * max(_sx) > 0.12
assert COLS[1] + HALF_ROD < R - 0.1                  # and inside the cell
assert _cx[0] < 1e-9 and _cx[2] > 1.4 and abs(VIEW.P(np.array([(COLS[1], 0, 0)]))[0][0]) + HALF_ROD < _cx[2] - 0.5


def _between(z0, z1):
    """The height half way on the page between the top of the disc or plate at z0 and the bottom of the one at z1."""
    lo = z0 * _up[1] + (_dk if z0 in (Z_LO, Z_UP) else _sq)[:, 1].max()
    hi = z1 * _up[1] - (_dk if z1 in (Z_LO, Z_UP) else _sq)[:, 1].max()
    assert hi - lo > 0.25
    return 0.5 * (lo + hi) / _up[1]


def _pixel(c, on):
    P = VIEW.P
    top = Z_UP + (1.25 if not on else 0.0)
    # the light from the back, and the unpolarized light
    c.segment(P((0, 0, -1.55)), P((0, 0, Z_LO)), color="muted", width=style.CONSTR)
    for ang in (0, 45, 90, 135):
        stroke(c, P((0, 0, -1.1)), P(0.4 * _dir(ang)))
    disc3(c, VIEW, (0, 0, Z_LO), EX, EY, R, 0.0, fill="muted!12")
    c.segment(P((0, 0, Z_LO)), P((0, 0, Z_G0)), color="muted", width=style.CONSTR)
    stroke(c, P((0, 0, _between(Z_LO, Z_G0))), P(HALF_E * _dir(0)), width=style.CURVE)
    # the cell: the two glass plates (drawn first, so that the rods show through the upper one), the edges, the
    # rods and the field in the layer
    _plate(c, Z_G0)
    _plate(c, Z_G1)
    for (x, y) in ((-R, -R), (R, -R), (R, R), (-R, R)):
        c.segment(P((x, y, Z_G0)), P((x, y, Z_G1)), color="muted", width=style.CONSTR)
    c.segment(P((0, 0, Z_G0)), P((0, 0, Z_G1)), color="muted", width=style.CONSTR)
    for z, phi in zip(HEIGHTS, TWIST, strict=True):
        for x in COLS:
            p = np.array([x, 0.0, z])
            d = HALF_STAND * EZ if on else HALF_ROD * _dir(phi)
            c.segment(P(p - d), P(p + d), color="ink", width=2.4)
        stroke(c, P((0, 0, z)), P(HALF_E * _dir(0.0 if on else phi)), width=style.CURVE)
    c.segment(P((0, 0, Z_G1)), P((0, 0, Z_UP)), color="muted", width=style.CONSTR)
    stroke(c, P((0, 0, _between(Z_G1, Z_UP))), P(HALF_E * _dir(0.0 if on else 90.0)), width=style.CURVE)
    disc3(c, VIEW, (0, 0, Z_UP), EX, EY, R, 90.0, fill="muted!12")
    if not on:
        c.arrow(P((0, 0, Z_UP)), P((0, 0, top)), color="muted", width=style.CONSTR)
        stroke(c, P((0, 0, Z_UP + 0.7)), P(HALF_E * _dir(90.0)), width=style.CURVE)
        c.text(P((0, 0, top)), "bright", pos="above", gap=2.5)
    else:
        c.text(P((0, 0, Z_UP + 1.25)), "dark", pos="above", gap=2.5)
        # the battery across the layer, wired to the two glass plates at their corner farthest to the right
        a0, a1 = P((R, R, Z_G0)), P((R, R, Z_G1))
        assert abs(a0[0] - _sq[:, 0].max()) < 1e-9
        xb = a0[0] + 0.45
        m0, m1 = np.array([xb, a0[1]]), np.array([xb, a1[1]])
        mid = 0.5 * (m0 + m1)
        ph.wire(c, [a0, m0, mid - (0, 0.22)])
        ph.wire(c, [a1, m1, mid + (0, 0.22)])
        ph.battery(c, mid - (0, 0.22), mid + (0, 0.22), label="V", signs=False, side=-1)
    return P


@figure("e3-05-lcd", size=(W(1.0), 3.6), panels=2, ratios=(1.25, 1.0), alt=ALT)
def lcd(a, b):
    P = _pixel(a, on=False)
    left = _sq[:, 0].min()                           # the left corner of the cell, left of the polarizers too
    assert left < -1.05 * R
    for z, words in ((Z_LO, "polarizer"), (0.5 * (Z_G0 + Z_G1), "liquid crystal"), (Z_UP, "polarizer")):
        a.text(P((0, 0, z)) + (left - 0.08, 0), words, pos="left", gap=3.0)
    a.text(P((0, 0, -1.55)), "light", pos="below", gap=2.5)
    a.caption = "no voltage"
    _pixel(b, on=True)
    b.caption = "with a voltage"
