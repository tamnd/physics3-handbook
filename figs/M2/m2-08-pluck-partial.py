"""M2, Chapter 8, fig:stw-pluck-partial. The partial sums S_N of the series of a pluck at d = L/5 (h = 1), with all
the modes up to N = 1, 3, 9, 27 (accent), on the pluck (grey dashed)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import pluck, pluck_b, series

ALT = ("Four small graphs of a string plucked at one fifth of its length. In each, the pluck is a dashed triangle "
       "with its corner near the left end, and a solid curve is the sum of the first modes. With one mode the curve "
       "is a single arch with its top at the middle. With three it leans toward the corner. With nine it follows "
       "the triangle closely, and with 27 the corner is almost sharp.")


@figure("m2-08-pluck-partial", size=(FULL, 2.9), panels=4, cols=2, alt=ALT)
def pluck_partial(*cs):
    xs = np.linspace(0, 1, 801)
    shape = pluck(xs, 0.2)
    err = []
    for c, n in zip(cs, (1, 3, 9, 27)):
        fr = ph.Frame(c, (0, 1), (-0.2, 1.15), box=(0, 0, 4, 1.6))
        fr.axes("x", "y", xticks=[0, 0.2, 1], xticklabels=["0", "L/5", "L"], yticks=[0, 1], yticklabels=["0", "h"],
                xat=0)
        fr.curve((xs, shape), color="muted", width=style.VECTOR, dash="dashed")
        s = series(xs, pluck_b(np.arange(1, n + 1), 0.2))
        fr.curve((xs, s), color="accent", width=style.CURVE)
        err.append(np.max(np.abs(s - shape)))
        c.caption = f"$N = {n}$"
    assert all(e1 > e2 for e1, e2 in zip(err, err[1:]))
