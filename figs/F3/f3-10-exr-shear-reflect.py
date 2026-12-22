"""F3, Chapter 10, fig:mtx-exr-shear-reflect. The unit square under a shear, a mirror and a map that flattens it.

(a) The shear with the columns (1, 0) and (1, 1), det 1. (b) The mirror in y = x, with the columns (0, 1) and (1, 0),
det -1. (c) The columns (1, 0.5) and (1, 0.5), det 0: the square goes onto the segment from (0, 0) to (2, 1)
(asserted). The determinants are left for the reader, so they are not written in the figure.
"""

import numpy as np

from phb.figlib import FULL, figure, style

from _f3_10 import col_square

MAPS = [np.array([[1, 1], [0, 1]]), np.array([[0, 1], [1, 0]]), np.array([[1, 1], [0.5, 0.5]])]
assert np.allclose([np.linalg.det(m) for m in MAPS], (1, -1, 0))

ALT = ("Three panels on a light grid, each with the grey unit square. (a) A shear: the accent image is a "
       "parallelogram with the base from the origin to 1, 0 and the top from 1, 1 to 2, 1. (b) A mirror: the "
       "image is the same square, but the arrow A e1 points up the y axis and A e2 along the x axis, and a dashed "
       "line y equals x is drawn. (c) Both arrows A e1 and A e2 go to the point 1, 0.5, and the image is a thick "
       "accent segment from the origin to the point 2, 1.")


def grey(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", k=0.85, edge="muted", width=style.CTRL)


@figure("f3-10-exr-shear-reflect", size=(FULL, 1.6), panels=3, alt=ALT)
def shear_reflect(a, b, c):
    a.grid(-0.5, 2.5, -0.5, 1.5)
    grey(a)
    col_square(a, MAPS[0])
    a.caption = "a shear"
    b.grid(-0.5, 1.5, -0.5, 1.5)
    b.path([(-0.4, -0.4), (1.4, 1.4)], color="muted", width=style.CTRL, dash="dashed")
    grey(b)
    col_square(b, MAPS[1])
    b.caption = "a mirror"
    c.grid(-0.5, 2.5, -0.5, 1.5)
    grey(c)
    c.path([(0, 0), (2, 1)], color="accent", width=style.CURVE + 1.6)
    c.arrow((0, 0), MAPS[2][:, 0], label=r"\mathsf{A}\mathbf{e}_1,\ \mathsf{A}\mathbf{e}_2", pos="below right")
    c.caption = "a map that flattens"
