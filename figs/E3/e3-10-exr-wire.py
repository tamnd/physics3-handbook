"""E3, Chapter 10, fig:dif-exr-wire (exercise). A fishing line D = 0.160 mm thick across a red laser beam,
LAM = 650 nm, and a wall L = 3.00 m behind it, computed. By Babinet's principle the line makes the single-slit
pattern of width D away from the beam itself: I(y) = sinc^2(pi D y / (lambda L)). Its dark gaps lie at
y = m lambda L / D, 12.19 mm apart, the fourth at +-48.75 mm (asserted). The exercise asks for D from the distance
between the two fourth gaps, so the figure prints neither that distance (97.5 mm), nor D, nor the spacing of the
gaps; the axis in mm only lets the reader see where the gaps are. The far field holds: (D/2)^2/lambda = 9.8 mm,
far less than L.

The band is drawn as in fig:dif-opening (a): y from -70 to 70 mm across, a band as tall as the beam, a Gaussian
exp(-2 z^2 / w^2) with w = 0.75 mm, the shade I(y) G(z) / ISAT cut at 1, drawn as filled contours at LEVELS in
tints of the accent (the contour of the level s is z = w sqrt(ln(I(y) / (ISAT s)) / 2)). ISAT = 0.02, lower than in
fig:dif-opening, so that the spots out to the fifth gap show. The vertical scale is stretched. The direct beam in the
middle is a white spot labelled "beam". Two small arrows from above the frame point down at the gaps of order 4,
each labelled 4.
"""

import math

import numpy as np

from _e3_10 import LAM, W, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

D_LINE, L_WALL = 0.160e-3, 3.00
GAP = LAM * L_WALL / D_LINE * 1e3                 # mm
assert round(GAP, 2) == 12.19 and round(4 * GAP, 2) == 48.75
assert (D_LINE / 2) ** 2 / LAM * 1e3 < 10.0
YR = 70.0
assert 5 * GAP < YR < 6 * GAP
W_BEAM = 0.75                                     # mm, the 1/e^2 radius of the beam
ISAT = 0.02
LEVELS = [0.04, 0.1, 0.2, 0.35, 0.55, 0.8, 1.0]
TINTS = [10, 20, 32, 46, 62, 80, 100]
ZR = 3.0                                          # mm, half the height of the band
BOX = (0.0, 0.0, 3.2, 0.5)
XT = [-60, -40, -20, 0, 20, 40, 60]


def irr(y):
    return sinc2(math.pi * np.asarray(y, float) / GAP)


def intervals(mask):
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


ALT = ("The spots on a wall behind a fishing line: a thin red band across the picture, with a horizontal axis, the "
       "distance y from the middle of the wall, from minus 60 to 60 millimetres. The band is broken into spots by "
       "evenly spaced dark gaps. The middle is a wide saturated spot with a small white spot at its centre, the "
       "direct beam, labelled beam; on each side the spots grow fainter. Two small arrows above the band point "
       "down at the fourth gap on each side, both labelled 4.")


@figure("e3-10-exr-wire", size=(W(0.75), 1.05), alt=ALT)
def exr_wire(c):
    f = ph.Frame(c, (-YR, YR), (-ZR, ZR), box=BOX)
    c.path([f(-YR, -ZR), f(YR, -ZR) + (0.22, 0)], color="ink", width=style.AXIS, arrow="->")
    for x in XT:
        c.tick(f(x, -ZR), (0, 1))
        c.label(f(x, -ZR), str(x), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(YR, -ZR) + (0.22, 0), ph.quantity("y", "mm"), pos="right", gap=3)
    ys = np.linspace(-YR, YR, 1401)
    iy = irr(ys)
    for lev, k in zip(LEVELS, TINTS):
        for i, j in intervals(iy > ISAT * lev * 1.0001):
            yy = ys[i:j + 1]
            zz = np.minimum(W_BEAM * np.sqrt(np.log(iy[i:j + 1] / (ISAT * lev)) / 2), ZR)
            c.path(np.vstack([f.pts(yy, zz), f.pts(yy[::-1], -zz[::-1])]), color=None, closed=True,
                   fill=f"accent!{k}")
    c.path([f(-YR, -ZR), f(YR, -ZR), f(YR, ZR), f(-YR, ZR)], color="muted", width=style.CONSTR, closed=True)
    t = np.linspace(0, 2 * math.pi, 49)
    c.path(f.pts(W_BEAM * np.cos(t), W_BEAM * np.sin(t)), color="ink", width=style.CONSTR, closed=True,
           fill="white")
    c.segment(f(0.5, W_BEAM), f(8.0, ZR + 1.6), color="ink", width=style.CONSTR)
    c.text(f(8.0, ZR + 1.6), "beam", pos="right", gap=1.5)
    for s in (-1, 1):
        y4 = s * 4 * GAP
        c.arrow(f(y4, ZR + 2.6), f(y4, 1.6), color="ink", width=style.VECTOR)
        c.label(f(y4, ZR + 2.6), "4", pos="above", gap=1.5)
