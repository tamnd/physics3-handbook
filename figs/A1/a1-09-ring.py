"""A1, Chapter 9, fig:die-ring. The Ring Nebula M57 by the JWST, NIRCam (esawebb2023ring), image weic2320b of
data/A1/jwst-images: the grey grid of 16 x 16 blocks (246 x 250), in means of 2 x 2, drawn as a negative in seven
levels, so that the brightest gas is the darkest. North is 140 degrees clockwise from the top, as in the image.

A small circle marks the central star (Gaia DR3 2090486618786534784), the white dwarf, at the place measured on the
image. A bar shows 30 arcseconds, from the scale of the grid fitted to Gaia DR3 stars (0.5211 arcseconds a pixel).
The program checks that the star is in the faint middle of the ring and that the ring, about 88 by 60 arcseconds
(odell2013a), fits in the picture.
"""

import numpy as np

from phb.figlib import figure, style

from _a1_09 import grey, image_info, negative, shrink

NAME = "ring-weic2320b.csv"
INFO = image_info(NAME)
IMG = shrink(grey(NAME), 2)
H, W = IMG.shape
SCALE = 2 * INFO["arcsec_per_px"]
SX, SY = INFO["x"] / 2 + 0.25, -(INFO["y"] / 2 + 0.25)
EDGES = (25, 45, 70, 100, 130, 160, 190)
assert min(W, H) * SCALE > 88 + 20
yy, xx = np.mgrid[0:H, 0:W]
r = np.hypot(xx + 0.5 - SX, -(yy + 0.5) - SY) * SCALE
assert IMG[r < 10].mean() < IMG[(r > 25) & (r < 40)].mean()      # the middle is fainter than the ring

ALT = ("A picture of the Ring Nebula, drawn as a negative so that bright gas is dark. A thick dark oval ring, "
       "fringed with many small knots, surrounds a paler middle with a small circle marking the white dwarf at its "
       "centre, named at the right. Faint loops reach beyond the ring. A bar below the picture shows 30 "
       "arcseconds, about a quarter of the width of the picture.")


@figure("a1-09-ring", size=(4.25, 3.6), alt=ALT)
def ring(c):
    c.view(-1, W + 30, -H - 12, 1)
    negative(c, IMG, EDGES)
    c.circle((SX, SY), 2.2, color="accent", width=style.CURVE)
    c.path([(SX + 2.2, SY), (W + 2, SY)], color="accent", width=style.CTRL)
    c.text((W + 2, SY), "white dwarf", pos="right", gap=1)
    bar = 30 / SCALE
    y = -H - 4
    c.path([(5, y), (5 + bar, y)], color="ink", width=style.CURVE)
    c.text((5 + bar / 2, y), "30 arcseconds", pos="above", gap=2)
