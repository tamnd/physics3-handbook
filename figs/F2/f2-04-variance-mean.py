"""F2, Chapter 4, fig:dis-variance-mean. Simulated counting runs (seed 20261227): for twelve rates with means from 0.5
to 200 counts per interval, spaced evenly on a logarithmic scale, 100 Poisson counts each. The experimental variance
of the 100 counts is plotted against their mean on logarithmic axes, with the line on which they are equal. The
relative scatter of a variance of 100 Poisson counts is about sqrt(2/99) = 0.14 at large means; the asserts check that
number and that every dot lies within three such scatters of the line.
"""

import math

import numpy as np

from _f2_04 import logticks

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

MEANS = np.geomspace(0.5, 200, 12)
_RNG = np.random.default_rng(20261227)
RUNS = [_RNG.poisson(m, 100) for m in MEANS]
XS = np.array([r.mean() for r in RUNS])
VS = np.array([r.var(ddof=1) for r in RUNS])
assert round(math.sqrt(2 / 99), 2) == 0.14
assert all(abs(v / x - 1) < 3 * math.sqrt(2 / 99 + 1 / x) for x, v in zip(XS, VS))
assert 0.3 < XS.min() and XS.max() < 250 and 0.2 < VS.min() and VS.max() < 400

ALT = ("Simulated data. A plot on logarithmic axes of variance against mean, both from 0.1 to 1000, with a straight "
       "line through the points where they are equal. Twelve dots, with means from about 0.5 to 200, lie close to "
       "the line, a little above or below it.")


@figure("f2-04-variance-mean", size=(WIDE, 2.4), alt=ALT)
def variance_mean(c):
    f = ph.Frame(c, (-1, 3), (-1, 3), box=(0, 0, 2.2, 2.2))
    f.axes(r"\bar{k}", "s^2", "", "", xticks=[], yticks=[], grid=False, over=0.12)
    logticks(c, f, (0.1, 1, 10, 100, 1000), "x")
    logticks(c, f, (0.1, 1, 10, 100, 1000), "y")
    f.curve(lambda x: x, -1, 3, color="muted", width=style.CTRL)
    c.label(f(2.5, 2.5), r"s^2 = \bar{k}", pos="above left", gap=3, color="muted")
    for x, v in zip(XS, VS):
        c.point(f(math.log10(x), math.log10(v)), color="accent")
