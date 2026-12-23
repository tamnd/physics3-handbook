"""A1, Chapter 11, fig:hub-opening. Webb's First Deep Field: the galaxy cluster SMACS 0723 by the JWST, NIRCam
(esawebb2022smacs), image weic2209a of data/A1/jwst-smacs0723. Left: the whole picture, the grey grid of 16 x 16
blocks (245 x 250) in means of 2 x 2, drawn as a negative in seven levels, so that the brightest light is the
darkest. Right: the box of 200 x 200 pixels of the JPEG around galaxy 4590, in means of 2 x 2. A circle marks the
galaxy, at its place on the grid (Carnall et al. 2023, carnall2023, z = 8.498).

North is 325 degrees clockwise from the top of the grid and east 235 degrees, as the compass shows. The bars show
30 arcseconds on the left and one arcsecond on the right, from the scales of the grids (0.5554 and 0.0694 arcseconds
a pixel). The program checks the width of 2.3 arcminutes that the caption gives, that the galaxy is the bright spot
in the middle of the zoom, and that the circle on the left falls inside the box of the zoom.
"""

import math

import numpy as np

from phb.figlib import figure, style

from _a1_11 import negative, shrink, smacs, smacs_info

FULL, ZOOM = "smacs0723-weic2209a.csv", "smacs0723-weic2209a-zoom.csv"
FI, ZI = smacs_info(FULL), smacs_info(ZOOM)
IMG = shrink(smacs(FULL), 2)
Z = smacs(ZOOM)
H, W = IMG.shape
SCALE = 2 * FI["arcsec_per_px"]                     # arcseconds a pixel of IMG
GX, GY = FI["x"] / 2 + 0.25, -(FI["y"] / 2 + 0.25)  # galaxy 4590 on the left, in the units of the drawing
X0, STEP = W + 22, 1.0                              # the zoom: its left edge and the size of one of its pixels
ZX, ZY = X0 + (ZI["x"] + 0.5) * STEP, -(ZI["y"] + 0.5) * STEP
assert round(W * SCALE / 60, 1) == 2.3 and round(FI["target_z"], 3) == 8.498
assert Z[int(ZI["y"]) - 1: int(ZI["y"]) + 2, int(ZI["x"]) - 1: int(ZI["x"]) + 2].max() > 110
assert np.median(Z) < 30
# the crop of the zoom (814 2032 1014 2232 in the JPEG) holds the galaxy at x = 56.68 x 16 = 907 and y = 2124
crop = [float(v) for v in ZI["crop_box"].split()]
assert crop[0] < FI["x"] * 16 < crop[2] and crop[1] < FI["y"] * 16 < crop[3]
BOX = [(crop[0] / 32, -crop[1] / 32), (crop[2] / 32, -crop[3] / 32)]
EDGES = (30, 40, 55, 75, 100, 140, 190)
ZEDGES = (34, 42, 55, 70, 90, 110, 130)

ALT = ("Two pictures side by side, drawn as negatives, so that bright light is dark. On the left, a square field "
       "of sky is dotted with hundreds of small dark smudges, the galaxies, and a few dark stars with spikes. A "
       "cluster of large smudges sits in the middle, with thin dark arcs around it. A small box near the left "
       "edge, at mid-height, marks a patch of sky. Dashed lines join it to the right picture, an enlargement of "
       "the patch, where a circle in the middle holds a small dark blob, galaxy 4590. A compass on the left "
       "shows north towards the upper left. Bars show 30 arcseconds on the left and one arcsecond on the right.")


@figure("a1-11-opening", size=(5.3, 3.0), aspect="auto", alt=ALT)
def opening(c):
    c.view(-1, X0 + 100 * STEP + 2, -H - 14, 2)
    negative(c, IMG, EDGES)
    negative(c, Z, ZEDGES, x0=X0, step=STEP)
    (bx0, by0), (bx1, by1) = BOX
    c.polygon([(bx0, by0), (bx1, by0), (bx1, by1), (bx0, by1)], color="accent", width=style.CTRL)
    c.polygon([(X0, 0), (X0 + 100 * STEP, 0), (X0 + 100 * STEP, -100 * STEP), (X0, -100 * STEP)],
              color="accent", width=style.CTRL)
    c.path([(bx1, by0), (X0, 0)], color="accent", width=style.CTRL, dash="dashed")
    c.path([(bx1, by1), (X0, -100 * STEP)], color="accent", width=style.CTRL, dash="dashed")
    c.circle((ZX, ZY), 9.0, color="accent", width=style.CURVE)
    c.text((ZX, ZY - 9.0), "galaxy 4590", pos="below", gap=2)
    # bars of 30 arcseconds and one arcsecond
    y = -H - 6
    bar = 30 / SCALE
    c.path([(4, y), (4 + bar, y)], color="ink", width=style.CURVE)
    c.text((4 + bar / 2, y), "30 arcseconds", pos="below", gap=2)
    zbar = 1 / ZI["arcsec_per_px"] * STEP
    c.path([(X0 + 4, y), (X0 + 4 + zbar, y)], color="ink", width=style.CURVE)
    c.text((X0 + 4 + zbar / 2, y), "1 arcsecond", pos="below", gap=2)
    # the compass: north and east as angles clockwise from the top of the grid
    o = np.array([W - 14.0, -H + 16.0])
    for ang, name in ((FI["north_deg"], "N"), (FI["east_deg"], "E")):
        v = np.array([math.sin(math.radians(ang)), math.cos(math.radians(ang))]) * 10
        c.arrow(o, o + v, color="ink", width=style.CTRL)
        c.text(o + 1.25 * v, name, pos="center", size="footnotesize")
