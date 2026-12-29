"""M3, Chapter 7, fig:rgd-predict. The book of ex:rgd-book (24 cm along the spine, 17 cm across the cover, 3.0 cm
through the pages) drawn in space in units of 10 cm, held shut by a rubber band, with its three axes through the
centre and a curved arrow L round each: the same angular momentum is given about each axis in turn."""

import numpy as np

import _m3_07 as k
from phb.figlib import WIDE, figure, style

SIZE = 10 * np.array([k.BA, k.BB, k.BC])
H = SIZE / 2
BAND = 0.55           # the rubber band runs round the book across the spine, at x = BAND
ALT = ("A closed hardback book drawn in space, a rubber band round it. Three arrows run from its centre: 1 along the "
       "spine, 2 across the cover, and 3 up through the pages. Near the tip of each arrow a curved arrow marked L "
       "goes round it, the same on all three.")


@figure("m3-07-predict", size=(WIDE, 2.4), view=(-60, 26), alt=ALT)
def predict(c):
    k.solid(c, SIZE, ks=(0.93, 0.6, 0.78))
    e = 2e-3
    loop = [(BAND, -H[1] - e, -H[2] - e), (BAND, -H[1] - e, H[2] + e), (BAND, H[1] + e, H[2] + e),
            (BAND, H[1] + e, -H[2] - e)]
    for i in range(4):
        c.segment3(loop[i], loop[(i + 1) % 4], color="accent", width=style.VECTOR)
    for e3, ln, name, pos in (((1, 0, 0), 1.75, "1", "right"), ((0, 1, 0), 1.35, "2", "above right"),
                              ((0, 0, 1), 0.95, "3", "above")):
        e3 = np.array(e3, float)
        c.segment3((0, 0, 0), ln * e3, color="ink", width=style.VECTOR, arrow=True)
        c.label(ln * e3, name, pos=pos, gap=2)
        pts = k.ring(c, (ln - 0.28) * e3, e3, 0.16, color="accent")
        c.label(pts[len(pts) // 2], r"L", pos="auto", color="accent", gap=2)
    c.label((-0.55, -H[1], -H[2]), "spine", pos="below", math=False, gap=3)
