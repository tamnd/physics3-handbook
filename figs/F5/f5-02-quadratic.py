"""F5, Chapter 2, fig:flt-quadratic. The relative error of the small root of x² - B x + 1 computed two ways.

For B = 10 to 10^10, at ten points a decade: the small root by the formula of school, (B - sqrt(B² - 4))/2
(RootsSchool of examples/F5/floats), and as 1/q with q = (B + sqrt(B² - 4))/2 (Roots), against 2/(B + sqrt(B² - 4))
in decimal arithmetic to 50 digits. Filled dots: the school formula; hollow dots: Roots, where its error is not zero.
The dashed line is the estimate eps_m B²/4; from about B = 1.35e8 on the computed root is 0 and the error is 100 percent.
"""

import math

from _f5_02 import EPS, QUAD_B, QUAD_SCHOOL, QUAD_STABLE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert max(abs(e) for e in QUAD_STABLE) < EPS and QUAD_SCHOOL[QUAD_B.index(1e9)] == -1
assert f"{QUAD_SCHOOL[QUAD_B.index(1e8)]:.3f}" == "-0.255"
LB = [math.log10(b) for b in QUAD_B]

ALT = ("A graph with logarithmic scales of the size of the relative error of the small root, from 10 to the -17 to "
       "1, against B, from 10 to 10 to the 10. A dashed line labelled epsilon B squared over 4 rises from about "
       "10 to the -14 at B = 10 to 1 near B = 10 to the 8. Filled dots, labelled school formula, rise with it, "
       "scattered below it, and stay at 1 from about B = 10 to the 8 on. Hollow dots, labelled from the product, "
       "stay between 10 to the -17 and 10 to the -16 at every B.")


@figure("f5-02-quadratic", size=(FULL, 2.5), aspect="auto", alt=ALT)
def quadratic(c):
    f = ph.Frame(c, (0.7, 10.3), (-17.5, 0.5), box=(0, 0, 3.8, 2.0))
    f.axes("B", "|\\text{relative error}|", "", "", xticks=[1, 2, 4, 6, 8, 10],
           xticklabels=["10", "10^2", "10^4", "10^6", "10^8", "10^{10}"],
           yticks=[-16, -12, -8, -4, 0], yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"],
           grid=False, xat=-17.5)
    u1 = (-math.log10(EPS / 4)) / 2
    c.segment(f(1, math.log10(EPS / 4) + 2), f(u1, 0), color="ink", width=style.CONSTR, dash="dashed")
    c.label(f(4.3, math.log10(EPS / 4) + 8.6), "\\epsilon_\\mathrm{m} B^2/4", pos="above left")
    for u, a, b in list(zip(LB, QUAD_SCHOOL, QUAD_STABLE))[::2]:
        f.point(u, math.log10(abs(a)), r=1.6)
        if b != 0:
            f.point(u, math.log10(abs(b)), r=1.6, hollow=True)
    c.text(f(9.3, -1.6), "school formula", pos="below")
    c.text(f(6.5, -13.2), "from the product", pos="below")
