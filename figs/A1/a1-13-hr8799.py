"""A1, Chapter 13, fig:exo-hr8799. The four planets of HR 8799 seen by JWST (NIRCam with its coronagraph, 4.1 to
4.6 um; the ESA/Webb image weic2504a, balmer2025), from the grey grid of data/A1/hr8799-webb.

The grid (239 x 239, averaged in blocks of 3 x 3 pixels of the image, 0 to 255) is cut to the rows 55 to 154 and
the columns 15 to 189, which hold all of the light, and drawn in eight shades of grey, from dark for the sky to
pale for the brightest planets. The labels b, c, d and e, the star symbol and the name are part of the image.

Numbers checked below: outside the cut no grid pixel is brighter than 10 (the sky is near 4), so nothing is lost;
inside it, at least 400 grid pixels are brighter than 100 (the three bright planets, the star symbol and the
labels), and the faint planet b, near the column 29 and the row 94, peaks between 20 and 100.
"""

import numpy as np
from phb.figlib import WIDE, figure, tint

from _a1_07 import fill_levels

import _a1_13 as s

IMG = s.hr8799()
R0, R1, C0, C1 = 55, 155, 15, 190
CUT = IMG[R0:R1, C0:C1]
OUT = IMG.copy()
OUT[R0:R1, C0:C1] = 0
assert OUT.max() <= 10, OUT.max()
assert int((CUT > 100).sum()) >= 400
B = int(IMG[88:100, 23:35].max())
assert 20 < B < 100, B
EDGES = (0, 9, 18, 32, 56, 96, 150, 210)     # grey values: the lower edge of each of the eight levels
LEV = np.searchsorted(EDGES, CUT, side="right") - 1
SHADES = tuple(tint("ink", k) for k in (0.05, 0.2, 0.35, 0.48, 0.6, 0.72, 0.84, 0.95))

ALT = ("An image from the James Webb Space Telescope in shades of grey on a dark sky. A white star symbol near the "
       "middle marks the hidden star, labelled HR 8799. Three bright round blobs lie close to it: c above and to "
       "the right, e a little above the star and to its right, and d below and to the right. A faint fourth blob, b, "
       "lies far to the left.")


@figure("a1-13-hr8799", size=(WIDE, WIDE * (R1 - R0) / (C1 - C0)), alt=ALT)
def hr8799(c):
    w, h = C1 - C0, R1 - R0
    c.view(0, w, 0, h)
    c.polygon([(0, 0), (w, 0), (w, h), (0, h)], fill=SHADES[0], color=None)
    fill_levels(c, LEV, 0, h, 1, 1, SHADES)
