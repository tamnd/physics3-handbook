"""A1, Chapter 10, fig:mwy-herschel. William Herschel's section of the Galaxy, Fig. 4 of Plate VIII of "On the
Construction of the Heavens" (herschel1785), from the public-domain scan of the paper on the Internet Archive (item
paper-doi-10_1098_rstl_1785_0012, leaf 57, the plate unfolded), data/A1/herschel-section.

Herschel drew the section as a field of small stars, with larger stars at the borders where his gauges put the edge
of the layer, and a larger star near the middle for the Sun. The figure draws the outline of that field
(section-mask.csv: the ink of the scan in blocks of 10 x 10 pixels, smoothed over 7 x 7 blocks and cut at the gap
between paper and dots) as a grey shape, in the orientation of the plate, and the place of the Sun's star
(section.csv) as a dot in the accent colour. The split on the left is the dark rift of Cygnus to Sagittarius.

The program checks that the Sun lies inside the outline, at 0.4 to 0.7 of the length from the left end, and that on
the column 150 cells from the left end there are two arms with a gap between them, the split. There is no scale bar:
Herschel's scale is 1/80 inch for the distance of Sirius (p. 254 of the paper), and the scan is said to be at 600
pixels an inch, which would make the section about 885 distances of Sirius long (section.csv), but the size of the scan
has not been checked against the printed plate.
"""

import os

import numpy as np

from phb.figlib import figure, style, tint

from _a1_10 import DATA, rows

HERE = os.path.join(DATA, "herschel-section", "extract")
INFO = {r["quantity"]: r["value"] for r in rows(os.path.join(HERE, "section.csv"))}
W, H = int(INFO["grid_w"]), int(INFO["grid_h"])
MASK = np.zeros((H, W), dtype=bool)
RUNS = [(int(r["row"]), int(r["first_col"]), int(r["last_col"])) for r in rows(os.path.join(HERE, "section-mask.csv"))]
for j, a, b in RUNS:
    MASK[j, a: b + 1] = True
SX, SY = float(INFO["sun_x_grid"]), float(INFO["sun_y_grid"])
LEFT, RIGHT = int(INFO["left_col"]), int(INFO["right_col"])
assert MASK[int(SY), int(SX)]
assert 0.4 < (SX - LEFT) / (RIGHT + 1 - LEFT) < 0.7
COL = LEFT + 150
inside = np.nonzero(MASK[:, COL])[0]
gaps = [(inside[k], inside[k + 1]) for k in range(len(inside) - 1) if inside[k + 1] - inside[k] > 1]
assert len(gaps) == 1, gaps
GAP_Y = (gaps[0][0] + 1 + gaps[0][1]) / 2                 # the middle of the split on that column
TOP = int(np.nonzero(MASK[:, int(SX)])[0][0])            # the top of the outline above the Sun

ALT = ("Herschel's cross-section of the Milky Way, a long, ragged grey shape about four times as long as it is thick, "
       "with jagged edges. The right part is a single thick mass that thins to a point at the right end. On the left, "
       "the shape splits into two long arms with a narrow white gap between them, marked as the split. A dot a "
       "little right of the middle of the shape marks the Sun.")


@figure("a1-10-herschel", size=(4.25, 1.55), alt=ALT)
def herschel(c):
    c.view(-2, W + 2, -H - 2, 26)
    for j, a, b in RUNS:
        c.polygon([(a, -j - 1.3), (b + 1.3, -j - 1.3), (b + 1.3, -j), (a, -j)], fill=tint("ink", 0.72), color=None)
    c.point((SX, -SY), color="accent", r=2.2)
    c.segment((SX, -SY + 4), (SX, -TOP + 14), color="accent", width=style.CTRL)
    c.text((SX, -TOP + 14), "Sun", pos="above", gap=1, color="accent")
    c.segment((COL - 30, -GAP_Y), (COL - 95, -GAP_Y + 30), color="ink", width=style.CTRL)
    c.text((COL - 95, -GAP_Y + 30), "split", pos="left", gap=1)
