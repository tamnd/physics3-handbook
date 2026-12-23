"""A1, Chapter 10, fig:mwy-opening. The Milky Way over the staircase of an Auxiliary Telescope of the VLT at Paranal,
a photograph by F. Millour (ESO Picture of the Week potw2509a, 3 March 2025, eso2025stairs), image
opening-potw2509a.csv of data/A1/milky-way-images: the grey grid of 24 x 24 blocks (250 x 163), drawn as a negative in
four levels, so that the brightest sky is the darkest and the black staircase stays white. A person stands with arms
out on the platform at the top of the staircase. The line at the upper right is a laser guide star of the VLT.

The picture is a photograph through a wide lens, with no scale on the sky, so there is no scale bar. The program
checks the size of the grid, and that the brightest block of 10 x 10 pixels of the sky above the platform lies in the
band, near the bulge toward the centre of the Galaxy.
"""

import os

import numpy as np

from phb.figlib import figure

from _a1_09 import negative
from _a1_10 import DATA, rows

IMAGES = os.path.join(DATA, "milky-way-images", "extract")
NAME = "opening-potw2509a.csv"
EDGES = (40, 56, 78, 110)


def grid(name: str) -> np.ndarray:
    """The grey grid `name` of data/A1/milky-way-images as an array of 0 to 255, row 0 at the top."""
    info = next(r for r in rows(os.path.join(IMAGES, "images.csv")) if r["file"] == name)
    img = np.zeros((int(info["grid_h"]), int(info["grid_w"])), dtype=float)
    with open(os.path.join(IMAGES, name), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("row"):
                continue
            r, c0, h = line.strip().split(",")
            v = list(bytes.fromhex(h))
            img[int(r), int(c0): int(c0) + len(v)] = v
    return img


IMG = grid(NAME)
H, W = IMG.shape
assert (W, H) == (250, 163)
SKY = IMG[:60]                                   # the sky above the platform
blocks = SKY[:60 // 10 * 10, :W // 10 * 10].reshape(6, 10, 25, 10).mean(axis=(1, 3))
J, I = np.unravel_index(np.argmax(blocks), blocks.shape)
assert 1 <= J <= 4 and 9 <= I <= 15, (J, I)    # rows 10 to 50, columns 90 to 160: the bulge in the band

ALT = ("A photograph of the night sky drawn as a negative, so that bright sky is dark. A broad grey band of the Milky "
       "Way crosses the picture from the lower left to the upper right, darkest above the middle, with darker lanes "
       "and patches along it. In front of it, in the lower half, a tall steel staircase, left white, rises to a "
       "platform, and on the platform "
       "a small figure stands with arms out. A straight dark line at the upper right is the beam of a laser.")


@figure("a1-10-opening", size=(4.25, 4.25 * 163 / 250), alt=ALT)
def opening(c):
    c.view(0, W + 0.3, -H - 0.3, 0)
    negative(c, IMG, EDGES)
