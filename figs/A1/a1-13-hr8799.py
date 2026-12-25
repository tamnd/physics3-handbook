"""A1, Chapter 13, fig:exo-hr8799. The four planets of HR 8799 seen by JWST (NIRCam with its coronagraph, 4.1 to
4.6 um; the ESA/Webb image weic2504a, balmer2025), from the grey grid of data/A1/hr8799-webb.

The grid (239 x 239, averaged in blocks of 3 x 3 pixels of the image, 0 to 255) is cut to the rows 55 to 154 and
the columns 15 to 189, which hold all of the light, and drawn in eight shades of grey, from dark for the sky to
pale for the brightest planets. The image carries its own labels b, c, d, e and HR 8799, each with a short line;
at the scale of the grid they look broken, so they are painted out here and set again as text. In a box to the
right of each planet every pixel is lowered to the halo of that planet, the median of the grid at the same distance
from its peak on its left side, where no label lies; to the right of the star symbol the box is set to the sky.
The star symbol is kept.

Numbers checked below: outside the cut no grid pixel is brighter than 10 (the sky is near 4), so nothing is lost;
inside it, at least 400 grid pixels are brighter than 100 (the three bright planets, the star symbol and the
labels), and the faint planet b, near the column 29 and the row 94, peaks between 20 and 100. After the painting no
pixel of a box farther than 12 grid pixels from its planet is brighter than 10.
"""

import numpy as np
from phb.figlib import WIDE, figure, style, tint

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
PEAK = {"b": (38, 14), "c": (17, 118), "e": (45, 117), "d": (84, 133)}   # (row, column) of each planet in the cut
EDGE = {"b": 21, "c": 126, "e": 125, "d": 145}     # the column where the halo meets the old label line
BOX = {"b": (31, 47, 21, 51), "c": (10, 25, 126, 175), "e": (40, 53, 125, 175), "d": (76, 94, 142, 175)}
STAR = (58, 74, 113, 175)                            # the old name of the star and its line
for k, (r0, c0) in PEAK.items():
    w = CUT[r0 - 8:r0 + 9, c0 - 8:c0 + 9]
    assert w.max() == CUT[r0, c0], k                 # the peak is where we think
RR, CC = np.mgrid[0:R1 - R0, 0:C1 - C0]
FIX = CUT.astype(float)
for k, (a, b, l, r) in BOX.items():
    rho = np.rint(np.hypot(RR - PEAK[k][0], CC - PEAK[k][1])).astype(int)
    prof = np.full(rho.max() + 1, 4.0)               # the sky is near 4
    for q in range(rho.max() + 1):
        ring = CUT[(rho == q) & (CC < PEAK[k][1])]
        if ring.size:
            prof[q] = np.median(ring)
    FIX[a:b, l:r] = np.minimum(FIX[a:b, l:r], prof[rho[a:b, l:r]])
    far = rho[a:b, l:r] > 12
    assert FIX[a:b, l:r][far].max() <= 10, k
FIX[STAR[0]:STAR[1], STAR[2]:STAR[3]] = np.minimum(FIX[STAR[0]:STAR[1], STAR[2]:STAR[3]], 4.0)
LEV = np.searchsorted(EDGES, FIX, side="right") - 1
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
    tags = [(k, EDGE[k] + 1, PEAK[k][0]) for k in PEAK] + [("HR 8799", STAR[2] + 1, 65)]
    for name, x, row in tags:
        y = h - row - 0.5
        c.path([(x, y), (x + 7, y)], color=tint("ink", 0.7), width=style.CONSTR)
        c.text((x + 7, y), name, pos="right", color="white", size="footnotesize")
