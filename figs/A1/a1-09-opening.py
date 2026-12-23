"""A1, Chapter 9, fig:die-opening. The Crab Nebula by the JWST, NIRCam and MIRI (esawebb2023crab), image weic2326a
of data/A1/jwst-images: the grey grid of 16 x 16 blocks (250 x 217), in means of 2 x 2, drawn as a negative in seven
levels, so that the brightest gas is the darkest. North is up (2.2 degrees from the top of the grid).

A circle marks the Crab pulsar (Gaia DR3 3403818172572314624), at the place measured on the image. A bar shows one
arcminute, from the scale of the grid fitted to Gaia DR3 stars (1.3127 arcseconds a pixel). The program checks the
5.5 arcminutes of the width that the caption gives, and that the pulsar sits in the bright middle of the nebula.
"""

import numpy as np

from phb.figlib import figure, style

from _a1_09 import grey, image_info, negative, shrink

NAME = "crab-weic2326a.csv"
INFO = image_info(NAME)
IMG = shrink(grey(NAME), 2)
H, W = IMG.shape
SCALE = 2 * INFO["arcsec_per_px"]               # arcseconds a pixel of IMG
PX, PY = INFO["x"] / 2 + 0.25, -(INFO["y"] / 2 + 0.25)   # the pulsar, in the units of the drawing
EDGES = (40, 75, 105, 135, 165, 195, 225)
assert round(W * SCALE / 60, 1) == 5.5          # the width of the picture, arcminutes
assert abs(INFO["north_deg"]) < 3
near = IMG[int(-PY) - 4: int(-PY) + 5, int(PX) - 4: int(PX) + 5]
assert near.mean() > np.percentile(IMG, 85)

ALT = ("A picture of the Crab Nebula, drawn as a negative so that bright gas is dark. An oval cloud, wider than "
       "tall, is filled with a tangle of dark threads, densest around the edge. Near the middle, a small circle "
       "marks the pulsar, named at the right. A bar below the picture shows one arcminute, about a fifth of the "
       "width of the picture.")


@figure("a1-09-opening", size=(4.25, 3.6), alt=ALT)
def opening(c):
    c.view(-1, W + 24, -H - 12, 1)
    negative(c, IMG, EDGES)
    c.circle((PX, PY), 5.0, color="accent", width=style.CURVE)
    c.path([(PX + 5.0, PY), (W + 2, PY)], color="accent", width=style.CTRL)
    c.text((W + 2, PY), "pulsar", pos="right", gap=1)
    bar = 60 / SCALE
    y = -H - 4
    c.path([(5, y), (5 + bar, y)], color="ink", width=style.CURVE)
    c.text((5 + bar / 2, y), "1 arcminute", pos="above", gap=2)
