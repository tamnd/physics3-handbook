"""F5, Chapter 2, fig:flt-cosine. The relative error of 1 - cos x computed two ways.

For x = 10^-9 to 1, at ten points a decade, 1 - cos x as written (OneMinusCos of examples/F5/floats) and as
2 sin²(x/2) (OneMinusCosHalf), against the series of 1 - cos x summed in decimal arithmetic to 45 digits
(one_minus_cos_exact of _f5_02). Filled dots: as written; hollow dots: 2 sin²(x/2). The dashed line is the estimate
eps_m/(2x²) of the error of the form as written; below x = 1.05e-8 the computed cos x is 1 and the error is 100 percent.
"""

import math

from _f5_02 import COS_HALF, COS_NAIVE, COS_X, EPS

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert max(abs(e) for e in COS_HALF) < 2 * EPS and min(abs(e) for e in COS_HALF) > 0
assert COS_NAIVE[COS_X.index(1e-8)] == -1
LX = [math.log10(x) for x in COS_X]

ALT = ("A graph with logarithmic scales of the size of the relative error, from 10 to the -17 to 1, against x, from "
       "10 to the -9 to 1. A dashed line labelled epsilon over 2 x squared falls from 1 at about x = 10 to the -8 "
       "to about 10 to the -16 at x = 1. Filled dots, labelled as written, sit at 1 for x up to 10 to the -8 "
       "and then fall below the dashed line, scattered, to about 10 to the -16 at x = 1. Hollow dots, labelled 2 sine "
       "squared of x over 2, stay between 10 to the -17 and 10 to the -15 at every x.")


@figure("f5-02-cosine", size=(FULL, 2.5), aspect="auto", alt=ALT)
def cosine(c):
    f = ph.Frame(c, (-9.3, 0.3), (-17.5, 0.5), box=(0, 0, 3.8, 2.0))
    f.axes("x", "|\\text{relative error}|", "", "", xticks=[-9, -7, -5, -3, -1, 0],
           xticklabels=["10^{-9}", "10^{-7}", "10^{-5}", "10^{-3}", "10^{-1}", "1"],
           yticks=[-16, -12, -8, -4, 0], yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"],
           grid=False, xat=-17.5)
    e2 = math.log10(EPS / 2)
    c.segment(f(e2 / 2, 0), f(0, e2), color="ink", width=style.CONSTR, dash="dashed")
    c.label(f(-4.6, e2 + 9.2), "\\epsilon_\\mathrm{m}/2x^2", pos="above right")
    for x, a, b in list(zip(LX, COS_NAIVE, COS_HALF))[::2]:
        f.point(x, math.log10(abs(a)), r=1.6)
        f.point(x, math.log10(abs(b)), r=1.6, hollow=True)
    c.text(f(-7.6, 0.05), "as written", pos="right")
    c.label(f(-6.0, -14.6), "2\\sin^2(x/2)", pos="right")
