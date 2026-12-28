"""E3, Chapter 10, fig:dif-opening. A hair a = 70 um thick across the beam of a red laser pointer, LAM = 650 nm, and
a wall L = 2.0 m behind it, computed. By Babinet's principle the field of the hair is the field of the beam minus
the field of a slit of the same width a; away from the bright middle, where the beam itself does not reach, the
hair makes the single-slit pattern of width a: I(y) = sinc^2(pi a y / (lambda L)), in units of the centre of that
slit pattern. The dark gaps (zeros) lie at y = m lambda L / a = m x 18.57 mm, 18.6 mm apart (asserted). The far
field holds: b^2/lambda = 1.9 mm, a thousand times less than L.

(a) The spots on the wall, face on: y from -60 to 60 mm across (the axis is shared with (b)), and a band as tall
    as the beam up and down, a Gaussian exp(-2 z^2 / w^2) with w = 0.75 mm (1.5 mm across at 1/e^2). The shade is
    the irradiance I(y) G(z) divided by ISAT = 0.05 and cut at 1 (saturated, as a camera would show it), drawn as
    filled contours at the levels LEVELS in tints of the accent; the contour of the level s at y is
    z = w sqrt(ln(I(y) / (ISAT s)) / 2). The vertical scale is stretched (no vertical axis is drawn). The bright
    middle is the beam itself, a spot 1.5 mm across: it is drawn white (cut off) and labelled "beam".
(b) The irradiance along the band against y (mm), -60 to 60, with the vertical axis cut at 0.06 so that the side
    spots show; their tops are 0.047, 0.016 and 0.008 of the centre (asserted). The middle runs off the top of the
    frame ("off scale", written under the top between the two cut ends). A dimension mark between the second and
    the third gap (37.1 and 55.7 mm), labelled 18.6 mm on its right, clear of the curve.
"""

import math

import numpy as np

from _e3_10 import LAM, W, side_maxima, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

A_HAIR, L_WALL = 70e-6, 2.0
GAP = LAM * L_WALL / A_HAIR * 1e3                 # mm
assert round(GAP, 1) == 18.6 and round(GAP, 2) == 18.57
assert (A_HAIR / 2) ** 2 / LAM * 1e3 < 2.0 and L_WALL / ((A_HAIR / 2) ** 2 / LAM) > 1000
TOPS = [round(sinc2(math.pi * x), 3) for x in side_maxima(3)]
assert TOPS == [0.047, 0.016, 0.008]

YR, YCUT = 60.0, 0.06
W_BEAM = 0.75                                     # mm, the 1/e^2 radius of the beam
ISAT = 0.05
LEVELS = [0.04, 0.1, 0.2, 0.35, 0.55, 0.8, 1.0]
TINTS = [10, 20, 32, 46, 62, 80, 100]
ZR = 3.0                                          # mm, half the height of the band in (a)
BOXA = (0.0, 0.0, 4.2, 0.55)
BOXB = (0.0, 0.0, 4.2, 0.85)
XT = [-60, -40, -20, 0, 20, 40, 60]


def irr(y):
    return sinc2(math.pi * np.asarray(y, float) / GAP)


ALT = ("Two panels, one above the other, with one horizontal axis, the distance y from the middle of the wall, from "
       "minus 60 to 60 millimetres. (a) The spots on the wall: a thin red band across the picture, broken into "
       "spots by dark gaps. The middle is a wide saturated spot with a small white spot at its centre, labelled "
       "beam; on each side the spots grow fainter. (b) The irradiance along the band against y, with the vertical "
       "axis cut low so that the weak spots show: the middle runs off the top, marked off scale, and on each side "
       "there are humps of 0.047, 0.016 and 0.008 of the centre, with zeros between them. A mark between two "
       "neighbouring zeros reads 18.6 mm.")


def intervals(y, mask):
    """The runs of True in mask, as (start, end) index pairs."""
    out, i = [], 0
    while i < len(mask):
        if mask[i]:
            j = i
            while j + 1 < len(mask) and mask[j + 1]:
                j += 1
            out.append((i, j))
            i = j + 1
        else:
            i += 1
    return out


@figure("e3-10-opening", size=(W(1.0), 3.4), panels=2, cols=1, share=True, alt=ALT)
def opening(a, b):
    # ------------------------------------------------------------------------------------- (a) the wall
    f = ph.Frame(a, (-YR, YR), (-ZR, ZR), box=BOXA)
    # the same horizontal axis as (b), so that the two panels line up
    a.path([f(-YR, -ZR), f(YR, -ZR) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for x in XT:
        a.tick(f(x, -ZR), (0, 1))
        a.label(f(x, -ZR), str(x), pos="below", size="footnotesize", gap=2.6, tick=True)
    a.label(f(YR, -ZR) + (0.25, 0), ph.quantity("y", "mm"), pos="right", gap=3)
    ys = np.linspace(-YR, YR, 601)
    iy = irr(ys)
    for lev, k in zip(LEVELS, TINTS):
        mask = iy > ISAT * lev * 1.0001
        for i, j in intervals(ys, mask):
            yy = ys[i:j + 1]
            zz = W_BEAM * np.sqrt(np.log(iy[i:j + 1] / (ISAT * lev)) / 2)
            zz = np.minimum(zz, ZR)
            top = f.pts(yy, zz)
            bot = f.pts(yy[::-1], -zz[::-1])
            a.path(np.vstack([top, bot]), color=None, closed=True, fill=f"accent!{k}")
    a.path([f(-YR, -ZR), f(YR, -ZR), f(YR, ZR), f(-YR, ZR)], color="muted", width=style.CONSTR, closed=True)
    t = np.linspace(0, 2 * math.pi, 49)
    a.path(f.pts(W_BEAM * np.cos(t), W_BEAM * np.sin(t)), color="ink", width=style.CONSTR, closed=True,
           fill="white")
    a.segment(f(0.4, W_BEAM), f(7.0, ZR + 1.3), color="ink", width=style.CONSTR)
    a.text(f(7.0, ZR + 1.3), "beam", pos="right", gap=1.5)
    # ------------------------------------------------------------------------------------- (b) the irradiance
    g = ph.Frame(b, (-YR, YR), (0, YCUT), box=BOXB)
    g.axes("y", "I", "mm", xticks=XT, yticks=[], grid=False, over=(0.25, 0.12))
    ys = np.linspace(-YR, YR, 2401)
    iy = irr(ys)
    for i, j in intervals(ys, iy <= YCUT):
        g.curve((ys[i:j + 1], iy[i:j + 1]), color="accent", width=style.CURVE)
    b.text(g(0, YCUT), "off scale", pos="below", gap=2)
    for m in (2, 3):
        b.segment(g(m * GAP, 0), g(m * GAP, 0.031), color="muted", width=style.CONSTR, dash="dotted")
    b.path([g(2 * GAP, 0.028), g(3 * GAP, 0.028)], color="muted", width=style.CONSTR, arrow="<->")
    b.label(g(3 * GAP, 0.028), r"18.6\ \mathrm{mm}", pos="right", gap=2)
