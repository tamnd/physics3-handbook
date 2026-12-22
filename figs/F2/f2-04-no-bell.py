"""F2, Chapter 4, fig:dis-no-bell. Two sums that do not become a bell, simulated with 100 000 sums each (seed 20261228).

(a) Ten rectangular errors of half-width 1 plus one of half-width 10. The variance of the sum is 10/3 + 100/3 = 110/3,
of which the wide error carries 100/110 = 0.91. The histogram (bins 0.5 wide, as a density) has a flat top, beside
the dashed Gaussian of the same standard deviation sqrt(110/3) = 6.06. (b) The means of 1, 10 and 100 Cauchy
readings of half-width 1, as densities in bins 0.25 wide from -5 to 5: the mean of n Cauchy readings has the same
Cauchy distribution, so the three histograms coincide within their scatter. The asserts check both statements.
"""

import math

import numpy as np

from _f2_04 import gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M = 100_000
_RNG = np.random.default_rng(20261228)
SUM = _RNG.uniform(-1, 1, (M, 10)).sum(axis=1) + _RNG.uniform(-10, 10, M)
SD = math.sqrt(110 / 3)
assert round(100 / 110, 2) == 0.91 and round(SD, 2) == 6.06 and abs(SUM.std() / SD - 1) < 0.01
E_A = np.arange(-16, 16.01, 0.5)
D_A = np.histogram(SUM, bins=E_A)[0] / (M * 0.5)
assert abs(D_A[(E_A[:-1] > -6) & (E_A[:-1] < 6)].mean() - 0.05) < 0.002

CAUCHY = {n: _RNG.standard_cauchy((M, n)).mean(axis=1) for n in (1, 10, 100)}
E_B = np.arange(-5, 5.01, 0.25)
D_B = {n: np.histogram(v, bins=E_B)[0] / (M * 0.25) for n, v in CAUCHY.items()}
for _n in (1, 10, 100):
    assert abs(np.mean(np.abs(CAUCHY[_n]) < 1) - 0.5) < 0.006
    assert float(np.max(np.abs(D_B[_n] - D_B[1]))) < 0.02

ALT = ("Simulated data, in two panels of densities. (a) A histogram of the sum from -16 to 16 with a flat top near "
       "0.05 between about -9 and 9 and steep sides, beside a dashed bell curve of the same spread that is higher "
       "in the middle and has longer tails. (b) Three step outlines of histograms from -5 to 5, for means of 1, 10 "
       "and 100 readings, that lie on top of each other: a sharp peak of about 0.3 at 0 and slowly falling sides.")


@figure("f2-04-no-bell", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def no_bell(a, b):
    f = ph.Frame(a, (-17, 17), (0, 0.075), box=(0, 0, 2.3, 1.8))
    f.axes("x", "", "", "", xticks=(-15, -10, -5, 0, 5, 10, 15), yticks=(0, 0.02, 0.04, 0.06), grid=False,
           over=0.1)
    pts = [f(E_A[0], 0)]
    for j, h in enumerate(D_A):
        pts += [f(E_A[j], float(h)), f(E_A[j + 1], float(h))]
    pts.append(f(E_A[-1], 0))
    a.region(pts, color="series1", k=0.75)
    a.path(pts, color="series1", width=style.CTRL)
    f.curve(lambda x: gauss(x, 0, SD), -17, 17, color="ink", width=style.CTRL, dash="dashed")
    a.caption = "one wide error"
    g = ph.Frame(b, (-5.3, 5.3), (0, 0.36), box=(0, 0, 2.3, 1.8))
    g.axes(r"\bar{x}", "", "", "", xticks=(-4, -2, 0, 2, 4), yticks=(0, 0.1, 0.2, 0.3), grid=False, over=0.1)
    for n, col, dash in ((1, "series1", "solid"), (10, "series2", "dashed"), (100, "series3", "dotted")):
        pts = [g(E_B[0], 0)]
        for j, h in enumerate(D_B[n]):
            pts += [g(E_B[j], float(h)), g(E_B[j + 1], float(h))]
        pts.append(g(E_B[-1], 0))
        b.path(pts, color=col, width=style.CTRL, dash=dash)
    b.label(g(2.2, 0.16), "n = 1,\\ 10,\\ 100", pos="right")
    b.caption = "Cauchy means"
