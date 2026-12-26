"""F5, Chapter 1, fig:gop-ratio. The ratio of the landing error to the step, against the step.

The seven runs of fig:gop-convergence (_f5_01): e/dt = 0.50096, 0.50192, 0.50029, 0.50057, 0.50003, 0.50006 and
0.50008, inside the band of eq:gop-bound from 1/2 to 1/2 + dt/(8T), shaded. The step axis is logarithmic.
"""

import math

import numpy as np
from _f5_01 import ERRS, STEPS, T20

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R = [e / dt for e, dt in zip(ERRS, STEPS)]
assert f"{R[0]:.4f}" == "0.5010" and f"{R[1]:.4f}" == "0.5019" and max(R[4:]) < 0.5001

ALT = ("A graph of the ratio of the error to the step, from 0.499 to 0.506, against the step on a logarithmic scale "
       "from 0.001 to 0.1 s. A shaded band lies between a flat lower edge at 0.5 and an upper edge that rises to the "
       "right, to about 0.506 at 0.1 s. Seven dots lie inside the band: 0.5010 at 0.1 s, 0.5019 at 0.05 s, and then "
       "close to the lower edge for shorter steps.")


@figure("f5-01-ratio", size=(FULL, 2.4), aspect="auto", alt=ALT)
def ratio(c):
    f = ph.Frame(c, (-3, -0.8), (0.4984, 0.5075), box=(0, 0, 3.6, 1.9))
    f.axes("\\Delta t", "e/\\Delta t", "s", "", xticks=[-3, -2, -1], xticklabels=["0.001", "0.01", "0.1"],
           yticks=[0.499, 0.5, 0.501, 0.502, 0.503, 0.504, 0.505, 0.506], grid=False)
    xs = np.linspace(-2.95, -0.98, 81)
    top = [0.5 + 10 ** x / (8 * T20) for x in xs]
    c.region([f(xs[0], 0.5)] + [f(x, y) for x, y in zip(xs, top)] + [f(xs[-1], 0.5)], color="accent", k=0.8)
    c.segment(f(xs[0], 0.5), f(xs[-1], 0.5), color="accent", width=style.CONSTR)
    f.curve((list(xs), top), color="accent", width=style.CONSTR)
    for dt, r in zip(STEPS, R):
        f.point(math.log10(dt), r, r=1.7)
    c.label(f(-1.6, 0.5 + 10 ** -1.6 / (8 * T20)), "\\tfrac12 + \\Delta t/(8T)", pos="above left")
    c.label(f(-2.6, 0.5), "\\tfrac12", pos="below")
