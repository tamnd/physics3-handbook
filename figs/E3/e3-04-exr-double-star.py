"""E3, Chapter 4, fig:opi-exr-double-star (exr:opi-double-star). Two equal stars 2.5'' apart seen through round
openings of 50 mm and 70 mm at 550 nm, in arcseconds. The Rayleigh limits 1.22 lambda/D are 2.77'' and 1.98''
(asserted, not shown: they are the answer), so the pair lies 0.90 and 1.26 Rayleigh limits apart.

Top: the images, the sum of two Airy patterns [2 J1(x)/x]^2 (_e3_04b.airy), darker for more light. The grey of a
cell follows the light, in 12 steps (the sum is cut at 1); the cells of one row with
the same step are joined into one rectangle. Bottom: the light along the line through the stars, the single
patterns dashed and their sum solid. At 50 mm the sum still dips a little in the middle (asserted), at 70 mm deeply.
"""

import math

import numpy as np

from _e3_04 import W
from _e3_04b import AIRY_X1, LAM, airy
from phb.figlib import figure, style
from phb.figlib import physics as ph

SEP = 2.5                                   # arcsec
ARCSEC = math.radians(1 / 3600)
APERTURES = [(50e-3, -3.9), (70e-3, 3.9)]   # m, and the centre of the column
THETA_R = {d: 1.22 * LAM / d / ARCSEC for d, _ in APERTURES}
assert round(THETA_R[50e-3], 2) == 2.77 and round(THETA_R[70e-3], 2) == 1.98
assert round(SEP / THETA_R[50e-3], 2) == 0.90 and round(SEP / THETA_R[70e-3], 2) == 1.26

HX, HY = 3.2, 1.5          # the half width and half height of an image, arcsec
CELL = 0.05                # arcsec
STEPS = 12
LAP = 0.004               # arcsec, the overlap of the cells, so that no seams show
Y_PROF = -4.3              # the base line of the profiles
K_PROF = 1.6               # drawing units per unit of light (one star at its centre)
assert abs(round(2 * HX / CELL) - 2 * HX / CELL) < 1e-9 and abs(round(2 * HY / CELL) - 2 * HY / CELL) < 1e-9


def light(d, x, y=0.0):
    """The two patterns at (x, y) arcsec from the middle of the pair, through an opening d: each 1 at its centre."""
    k = AIRY_X1 / THETA_R[d]
    one = airy(k * np.hypot(np.asarray(x) + SEP / 2, y))
    two = airy(k * np.hypot(np.asarray(x) - SEP / 2, y))
    return one, two


for _d in THETA_R:
    _xs = np.linspace(-SEP / 2, SEP / 2, 2001)
    _s = sum(light(_d, _xs))
    _mid, _top = float(_s[1000]), float(_s.max())
    assert _mid < _top and _mid == float(_s.min())
    if _d == 50e-3:
        assert 0.85 < _mid / _top < 0.95          # a slight dip
    else:
        assert _mid / _top < 0.5                  # a deep dip

ALT = ("Two columns, for round openings of 50 and 70 millimetres, at 550 nanometres. At the top, the images of two "
       "equal stars 2.5 arcseconds apart, darker where there is more light. Through 50 millimetres the two blurred "
       "discs run together into one long patch, a little paler in the middle. Through 70 millimetres they are two "
       "discs with a pale gap between them, each with a faint ring. At the bottom, the light along the line through "
       "the stars: each star alone as a dashed curve and the sum as a solid curve. At 50 millimetres the sum has two "
       "peaks with only a slight dip between them; at 70 millimetres it falls to less than half between the peaks.")


@figure("e3-04-exr-double-star", size=(W(1.0), 2.6), alt=ALT)
def double_star(c):
    nx, ny = round(2 * HX / CELL), round(2 * HY / CELL)
    xc = -HX + CELL * (np.arange(nx) + 0.5)
    for d, x0 in APERTURES:
        # the image
        for j in range(ny):
            y = -HY + CELL * (j + 0.5)
            one, two = light(d, xc, y)
            step = np.floor(np.clip(one + two, 0.0, 1.0) * STEPS + 0.5).astype(int)
            i = 0
            while i < nx:
                k = i
                while k + 1 < nx and step[k + 1] == step[i]:
                    k += 1
                if step[i] > 0:
                    p = min(100, round(100 * step[i] / STEPS))
                    xa, xb = x0 - HX + CELL * i, x0 - HX + CELL * (k + 1)
                    lo, hi = y - CELL / 2 - LAP, y + CELL / 2 + LAP
                    xa, xb = xa - LAP, xb + LAP
                    c.path([(xa, lo), (xb, lo), (xb, hi), (xa, hi)],
                           color=None, closed=True, fill=f"ink!{p}", layer=1)
                i = k + 1
        c.polygon([(x0 - HX, -HY), (x0 + HX, -HY), (x0 + HX, HY), (x0 - HX, HY)], color="ink", width=style.CTRL)
        c.label((x0, HY + 0.1), rf"D = {round(d * 1e3)}\ \mathrm{{mm}}", pos="above")
        # the profiles
        xs = np.linspace(-HX, HX, 641)
        one, two = light(d, xs)
        for part in (one, two):
            c.path(np.stack([x0 + xs, Y_PROF + K_PROF * part], axis=1), color="ink", width=style.VECTOR,
                   dash="dashed")
        c.path(np.stack([x0 + xs, Y_PROF + K_PROF * (one + two)], axis=1), color="accent", width=style.CURVE)
        c.segment((x0 - HX, Y_PROF), (x0 + HX, Y_PROF), color="ink", width=style.CTRL)
        # the stars 2.5'' apart
        yd = Y_PROF - 0.35
        for s in (-1, 1):
            c.segment((x0 + s * SEP / 2, Y_PROF), (x0 + s * SEP / 2, yd - 0.12), color="muted", width=style.CONSTR,
                      dash="dotted")
        ph.dimension(c, (x0 - SEP / 2, yd), (x0 + SEP / 2, yd), "2.5''", offset=-1e-9, ext=False)
