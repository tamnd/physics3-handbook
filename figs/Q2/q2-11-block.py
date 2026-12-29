"""Q2, Chapter 11, fig:ptb-block. The table of the energy for one single level and one shared level, before and after the right states are chosen.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

W, H = 1.75, 1.0
ALT = ("Two tables with four rows and four columns. The rows belong to level 1, twice to level 2, and to level 3. In picture a "
       "the four entries in the middle are red and carry the numbers H prime 11, 12, 21 and 22. In picture b the red entries stand only on the "
       "diagonal, with E plus and E minus, and between them are zeros. All entries outside the middle block and off the diagonal are "
       "pale grey, and the levels E 1 and E 3 stand at the two ends of the diagonal.")
A = {(1, 1): "H'_{11}", (1, 2): "H'_{12}", (2, 1): "H'_{21}", (2, 2): "H'_{22}"}
B = {(1, 1): "E^{(1)}_+", (1, 2): "0", (2, 1): "0", (2, 2): "E^{(1)}_-"}
assert near(len(A), len(B), 0)


@figure("q2-11-block", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def block(a, b):
    for p, cells, name in ((a, A, "any two states"), (b, B, "the right states")):
        for i in range(4):
            for j in range(4):
                x, y = j * W, -i * H
                box = [(x, y), (x + W, y), (x + W, y - H), (x, y - H)]
                mid = (x + W / 2, y - H / 2)
                if (i, j) in cells:
                    if cells[i, j] != "0":
                        p.region(box, color="accent", k=0.75)
                    p.label(mid, cells[i, j], pos="center")
                elif i == j:
                    p.label(mid, "E_1" if i == 0 else "E_3", pos="center")
                else:
                    p.region(box, color="ink", k=0.9)
        for i in range(5):
            p.segment((0, -i * H), (4 * W, -i * H), color="light", width=style.AXIS)
            p.segment((i * W, 0), (i * W, -4 * H), color="light", width=style.AXIS)
        p.path([(W, -H), (3 * W, -H), (3 * W, -3 * H), (W, -3 * H)], color="accent", width=style.VECTOR, closed=True)
        p.path([(0, 0), (4 * W, 0), (4 * W, -4 * H), (0, -4 * H)], color="ink", width=style.AXIS, closed=True)
        p.caption = name
