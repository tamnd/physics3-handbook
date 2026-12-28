"""E3, Chapter 12, fig:grt-exr-wedge (exercise exr:grt-wedge). A wedge-shaped slit and the D lines in the photo,
not to scale.

Left: the slit between two razor blades (grey), seen face on. The left edge is vertical; the right edge is slanted,
so that the gap is 0.08 mm wide at the top and 0.14 mm at the bottom (dimensions above and below; the gap is drawn
at 10 units per millimetre, 0.8 and 1.4 units, with blades 0.7 units wide, much wider than to scale).

Right: the D lines in the photo, a black field with two bright yellow vertical bands, D2 on the left (at the smaller
pixel) and D1 on the right, computed row by row for a DVD lit square on behind a collimator of 333 mm, as in the
exercise (calc12c.py):
- the image of the slit is 740 w / 333 nm wide (the track spacing over the focal length of the collimator), at 0.146
  nm per pixel: 0.178 nm = 1.22 px at the top (w = 0.08 mm) and 0.311 nm = 2.13 px at the bottom (w = 0.14 mm); w
  changes linearly down the slit (asserted);
- the D lines lie 0.597/0.146 = 4.09 px apart (asserted); the image of the slit equals that distance at
  w = 0.597 x 333/740 = 0.269 mm (asserted), so at 0.14 mm the lines are wider but still split;
- the centre of the slit moves by half the change of its width, 0.03 mm, or 0.03 x 740/333 = 0.067 nm = 0.46 px,
  towards D1 from the top to the bottom (asserted);
- each line is a rectangle of the width of the slit image, of height 1 (the light per unit width of the slit is the
  same, so a wider slit gives more light), convolved with the pupil, [sin(pi x/z)/(pi x/z)]^2 with its first zero at
  z = 0.112/0.146 = 0.77 px, and with one pixel, a rectangle 1 px wide, each of area 1 (the lab kernel of _e3_12, in
  pixels, with s replaced by the slit image); D2 has the weight 2 and D1 the weight 1.
The brightness, scaled to the brightest point of the whole picture, sets the share of the colour of 589.3 nm
(wl_lin of _e3_12b, display power 0.8), on black. Asserted: at the top the dip between the lines is deeper than at the
bottom, and the bottom band is wider (its width at half height) than the top band. 24 rows, columns of 0.05 px,
brightness rounded to 1/32 so that equal neighbours merge into one rectangle; each rectangle reaches 0.0125 units
(about 0.5 pt at the 40 pt per unit of the drawing) over its right and lower neighbours, which are drawn after it,
so that no fine dark seam shows between them in a PDF. The labels top and bottom stand at the
right of the photo. The pixel axis is stretched, not to scale. Labels: top, bottom, D2, D1, 0.08 mm, 0.14 mm; no
nanometres.
"""

import math

import numpy as np

from _e3_07 import hexcol
from _e3_12 import LAB_K, sinc2
from _e3_12b import W, wl_lin
from phb.figlib import figure, physics as ph, style

D, FC, STEP = 740.0, 333.0, 0.146          # nm, mm, nm per pixel
W_TOP, W_BOT = 0.08, 0.14                  # mm
SEP = 0.597 / STEP
Z = LAB_K[1] / STEP


def image_px(w):
    return D * w / FC / STEP


assert round(D * W_TOP / FC, 3) == 0.178 and round(image_px(W_TOP), 2) == 1.22
assert round(D * W_BOT / FC, 3) == 0.311 and round(image_px(W_BOT), 2) == 2.13
assert round(SEP, 2) == 4.09 and round(0.597 * FC / D, 3) == 0.269 and round(Z, 2) == 0.77
SHIFT = (W_BOT - W_TOP) / 2 * D / FC / STEP
assert round((W_BOT - W_TOP) / 2 * D / FC, 3) == 0.067 and round(SHIFT, 2) == 0.46

H = 0.05                                   # the fine grid (px)
XS = np.arange(-4.0, 9.0 + H / 2, H)       # the columns drawn
NR = 24


def row(w):
    """The light of one row (weights 2 and 1) for the slit width w (mm), on XS, unscaled."""
    xf = np.arange(-6.0, 6.0 + H / 2, H)
    pup = sinc2(np.pi * xf / Z)
    pup /= pup.sum()
    pix = (np.abs(xf) <= 0.5).astype(float)
    pix /= pix.sum()
    k = np.convolve(pup, pix, mode="same")
    c0 = SHIFT * (w - W_TOP) / (W_BOT - W_TOP)
    s = image_px(w)
    slit = ((np.abs(XS - c0) <= s / 2).astype(float) * 2 + (np.abs(XS - c0 - SEP) <= s / 2).astype(float))
    return np.convolve(slit, k, mode="same")


WS = np.linspace(W_TOP, W_BOT, NR)
ROWS = np.array([row(w) for w in WS])
TOP = ROWS.max()
ROWS = ROWS / TOP


def dip(y):
    i2, i1 = np.argmin(np.abs(XS - XS[np.argmax(y)])), np.argmin(np.abs(XS - SEP))
    lo, hi = sorted((i2, i1))
    return y[lo:hi + 1].min() / y[i1:].max()


def fwhm(y):
    """The width at half height of the brightest band (px)."""
    i = int(np.argmax(y))
    a = i
    while a > 0 and y[a] > y[i] / 2:
        a -= 1
    b = i
    while b < len(y) - 1 and y[b] > y[i] / 2:
        b += 1
    return (b - a) * H


assert dip(ROWS[0]) < dip(ROWS[-1]) and fwhm(ROWS[-1]) > fwhm(ROWS[0])
NA = wl_lin(589.29)

# the drawing: the slit at the left, the photo at the right
HT = 2.4                                    # the height of both
XL = 0.7                                    # the vertical edge of the slit
G_TOP, G_BOT = 10 * W_TOP, 10 * W_BOT        # the gap as drawn (0.8 and 1.4 at 10 units per mm)
BL = 0.7                                    # the width of a blade as drawn
PX0, PX1 = 3.4, 6.6                         # the photo
KX = (PX1 - PX0) / (XS[-1] - XS[0])
assert XL + G_BOT + BL < PX0 - 0.2          # the blades clear of the photo
OV = 0.0125                                 # the overlap of a cell on its right and lower neighbours (0.5 pt)

ALT = ("Two sketches side by side, not to scale. Left: a slit between two grey razor blades, seen face on. The left "
       "edge is upright, the right edge slants, so the gap is 0.08 millimetres wide at the top and 0.14 millimetres "
       "at the bottom. Right: the D lines in the photo, two bright yellow upright bands on black, D2 on the left "
       "brighter than D1 on the right. At the top the bands are narrow and well apart; towards the bottom they "
       "widen and come closer to merging, and the pair moves a little to the right.")


def colour(b):
    return hexcol(tuple(float(min(1.0, b * v)) ** 0.8 for v in NA))


@figure("e3-12-exr-wedge", size=(W(0.8), 2.3), alt=ALT)
def exr_wedge(c):
    # ------------------------------------------------------------------ the slit
    c.polygon([(XL - BL, 0.0), (XL, 0.0), (XL, HT), (XL - BL, HT)], fill="muted!45", color="ink", width=style.CTRL)
    c.polygon([(XL + G_BOT, 0.0), (XL + G_BOT + BL, 0.0), (XL + G_TOP + BL, HT), (XL + G_TOP, HT)],
              fill="muted!45", color="ink", width=style.CTRL)
    ph.dimension(c, (XL, HT), (XL + G_TOP, HT), None, offset=0.22, color="ink")
    c.text((XL + G_TOP / 2, HT + 0.22), "0.08 mm", pos="above", gap=2)
    ph.dimension(c, (XL, 0.0), (XL + G_BOT, 0.0), None, offset=-0.22, color="ink")
    c.text((XL + G_BOT / 2, -0.22), "0.14 mm", pos="below", gap=2)
    # ------------------------------------------------------------------ the photo
    c.polygon([(PX0, 0.0), (PX1, 0.0), (PX1, HT), (PX0, HT)], fill="#000000", color="ink", width=style.CTRL)
    dy = HT / NR
    for r, y in enumerate(ROWS):
        y1 = HT - r * dy
        y0 = y1 - dy
        q = np.round(y * 32) / 32
        start = 0
        for i in range(1, len(XS) + 1):
            if i == len(XS) or q[i] != q[start]:
                if q[start] > 0:
                    xa = PX0 + (XS[start] - H / 2 - XS[0]) * KX
                    xb = PX0 + (XS[i - 1] + H / 2 - XS[0]) * KX
                    xa, xb = max(xa, PX0), min(xb + OV, PX1)
                    ya = max(y0 - OV, 0.0)
                    c.polygon([(xa, ya), (xb, ya), (xb, y1), (xa, y1)], fill=colour(q[start]), color=None)
                start = i
    c.polygon([(PX0, 0.0), (PX1, 0.0), (PX1, HT), (PX0, HT)], color="ink", width=style.CTRL)
    c.text((PX0 + (0.0 - XS[0]) * KX, HT), "D2", pos="above", gap=3)
    c.text((PX0 + (SEP - XS[0]) * KX, HT), "D1", pos="above", gap=3)
    c.text((PX1, HT - 0.15), "top", pos="right", gap=3)
    c.text((PX1, 0.15), "bottom", pos="right", gap=3)
