"""M2, Chapter 8, fig:stw-exr-modes-sum (exr:stw-modes-sum). y = 3.0 sin(pi x/L) + 1.0 sin(3 pi x/L) mm at t = 0,
with the marked points (L/6, 2.5 mm) and (L/2, 2.0 mm)."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the shape of a string, from 0 to L, in millimetres. The shape rises steeply to a broad top with two "
       "humps and a dip at the middle, and falls back to zero at L. Two points are marked: 2.5 millimetres at one "
       "sixth of the length, and 2.0 millimetres at the middle.")


def y(x):
    return 3.0 * np.sin(np.pi * x) + 1.0 * np.sin(3 * np.pi * x)


@figure("m2-08-exr-modes-sum", size=(WIDE, 2.2), alt=ALT)
def exr_modes_sum(c):
    xs = np.linspace(0, 1, 401)
    fr = ph.Frame(c, (0, 1), (0, 3.5), box=(0, 0, 5, 2.6))
    fr.axes("x", "y", "", "mm", xticks=[0, 1 / 6, 0.5, 1], xticklabels=["0", "L/6", "L/2", "L"],
            yticks=[0, 1, 2, 2.5, 3])
    fr.curve((xs, y(xs)), color="ink", width=style.CURVE)
    for x, v in ((1 / 6, 2.5), (0.5, 2.0)):
        assert abs(y(x) - v) < 1e-12
        c.path([fr(x, 0), fr(x, v), fr(0, v)], color="mutedtext", width=style.CONSTR, dash="dotted")
        fr.point(x, v, color="accent", r=2.2)
