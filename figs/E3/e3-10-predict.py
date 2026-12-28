"""E3, Chapter 10, fig:dif-predict. A question to answer before reading on, a side view not to scale: a red laser
pointer (a box) at the left sends its beam to two razor blades, drawn edge on, whose edges form a slit 0.10 mm
wide (the slit runs into the page). The light spreads beyond the slit to an upright wall 2.0 m away (a dimension
mark). The wall is drawn a little turned, so that its face shows the pattern of the slit: bands parallel to the
slit, a bright central band with weaker bands above and below it. The shades follow sinc^2(pi a y / (lambda L))
for a = 0.10 mm, lambda = 650 nm, L = 2.0 m: the central band is 2 lambda L / a = 26 mm wide (asserted) and the side
bands are 0.047 and 0.016 of its centre; the stripes are drawn at the levels of the irradiance cut at ISAT = 0.06
of the centre, as in e3-10-opening. Nothing is drawn of the narrower slit that the question asks about.
"""

import math

import numpy as np

from _e3_07 import ray
from _e3_10 import LAM, W, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

A_SLIT, L_WALL = 0.10e-3, 2.0
BAND = 2 * LAM * L_WALL / A_SLIT * 1e3            # mm
assert round(BAND, 1) == 26.0

XP0, XP1 = -3.0, -2.1          # the laser pointer
XB = -1.2                      # the razor blades (their edge line)
GAPH = 0.05                    # half the drawn slit
XW = 2.4                       # the face of the wall
WH = 0.85                      # half the height of the wall
SKEW = (0.5, 0.28)             # the depth direction of the wall face, drawn
YMM = 70.0                     # the drawn height of the wall face stands for -YMM..YMM mm
ISAT = 0.06
LEVELS = [0.05, 0.12, 0.25, 0.45, 0.7, 1.0]
TINTS = [10, 22, 36, 52, 72, 100]

ALT = ("A side view, not to scale. On the left a laser pointer sends a red beam to the right, to two razor blades "
       "whose sharp edges almost meet, leaving a slit 0.10 mm wide. Behind the slit the light spreads out to a wall "
       "2.0 m away. The wall is drawn a little turned so that its face shows: across it runs a bright central band, "
       "with weaker bands above and below.")


def blade(c, sign):
    """A razor blade edge on: a long thin wedge with its sharp edge at the slit, above (sign 1) or below (-1)."""
    y0 = sign * GAPH
    pts = [(XB, y0), (XB - 0.08, y0 + sign * 0.18), (XB - 0.08, y0 + sign * 0.75), (XB + 0.08, y0 + sign * 0.75),
           (XB + 0.08, y0 + sign * 0.18)]
    c.path(pts, color="ink", width=style.CTRL, closed=True, fill="muted!35")


def face(y, d):
    """A point of the wall face: y (drawing units, up) and d (0 at the front edge, 1 at the back)."""
    return np.array([XW + d * SKEW[0], y + d * SKEW[1]])


def irr(ymm):
    return sinc2(math.pi * A_SLIT * np.asarray(ymm, float) * 1e-3 / (LAM * L_WALL))


@figure("e3-10-predict", size=(W(0.8), 1.75), alt=ALT)
def predict(c):
    # the laser pointer and its beam
    c.rounded_rect(XP0, -0.1, XP1, 0.1, 0.04, color="ink", width=style.CTRL, fill="muted!45")
    c.text(((XP0 + XP1) / 2, 0.1), "laser pointer", pos="above", gap=3)
    ray(c, (XP1, 0.0), (XB - 0.02, 0.0), at=0.5)
    # the blades and the slit
    blade(c, 1)
    blade(c, -1)
    c.text((XB, 0.8), "razor blades", pos="above", gap=3)
    c.segment((XB + 0.03, -0.02), (XB + 0.6, -0.5), color="ink", width=style.CONSTR)
    c.text((XB + 0.6, -0.5), "slit 0.10 mm", pos="right", gap=1.5)
    # the light that spreads to the wall
    ys = (-0.55, 0.55)
    c.path([(XB, GAPH * 0.6), face(ys[1], 0.0), face(ys[0], 0.0), (XB, -GAPH * 0.6)], color=None, closed=True,
           fill="accent!12")
    # the wall: its face, a little turned, with the bands
    yy = np.linspace(-YMM, YMM, 701)
    iy = irr(yy)
    k = WH / YMM
    for lev, t in zip(LEVELS, TINTS):
        on = iy > ISAT * lev
        i = 0
        while i < len(on):
            if on[i]:
                j = i
                while j + 1 < len(on) and on[j + 1]:
                    j += 1
                y0, y1 = yy[i] * k, yy[j] * k
                c.path([face(y0, 0.0), face(y0, 1.0), face(y1, 1.0), face(y1, 0.0)], color=None, closed=True,
                       fill=f"accent!{t}")
                i = j + 1
            else:
                i += 1
    c.path([face(-WH, 0), face(-WH, 1), face(WH, 1), face(WH, 0)], color="ink", width=style.CTRL, closed=True)
    c.text(face(WH, 0.5) + (0, 0.14), "wall", pos="above", gap=3)
    # the distance
    ph.dimension(c, (XW, -WH - 0.25), (XB, -WH - 0.25), r"2.0\ \mathrm{m}")
    c.segment((XB, -0.8), (XB, -WH - 0.33), color="muted", width=style.CONSTR)
    c.segment((XW, -WH), (XW, -WH - 0.33), color="muted", width=style.CONSTR)
    c.text((0.6, 0.9), "not to scale", pos="center", gap=0)
