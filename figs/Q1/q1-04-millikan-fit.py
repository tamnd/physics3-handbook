"""Q1, Chapter 4, fig:pho-millikan-fit. The stopping readings P_s of Millikan's sodium (1916) against the frequency
of the six lines of mercury, with the least-squares line of slope h/e (top), and the residuals with the band of one
standard error of the fitted line, which uses the covariance of the intercept and the slope (bottom)."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04b import FIT, NU, PS, band  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two panels, one above the other, with the same horizontal axis, the frequency from 5 to 12.5 times 10 to "
       "the 14 hertz. Top: the stopping reading P s in volts, from minus 2.5 to 1, with six dots that rise to "
       "the right on a straight line, labelled slope 4.171 times 10 to the minus 15 volt second. The line "
       "crosses zero near 10.4 times 10 to the 14 hertz. Bottom: the residuals in volts, from minus 0.08 to "
       "0.08, six dots scattered about a horizontal zero line, all within 0.05 of it. A shaded band about the "
       "zero line widens towards both ends; the dots at 7.4 and 8.2 lie outside it.")

A, B, RES = FIT[0], FIT[1], FIT[6]
XT = [5, 6, 7, 8, 9, 10, 11, 12]


@figure("q1-04-millikan-fit", size=(FULL, 3.3), alt=ALT)
def millikan_fit(c):
    g = ph.Frame(c, (5, 12.5), (-2.5, 1), box=(0, 1.75, 5.4, 3.75))
    g.axes("", r"P_\mathrm{s}", "", "V", xticks=XT, xticklabels=[""] * len(XT), yticks=[-2, -1, 0, 1], over=0.15)
    c.segment(g(5, 0), g(12.5, 0), color="muted", width=style.CONSTR)
    g.curve(lambda x: A + B * x, 5, 12.5, color="accent", n=2)
    for x, y in zip(NU, PS, strict=True):
        g.point(x, y, color="ink", r=2.0)
    c.text(g(8.6, A + B * 8.6), r"slope $4.171 \times 10^{-15}$ V s", pos="above left")
    r = ph.Frame(c, (5, 12.5), (-0.08, 0.08), box=(0, 0, 5.4, 1.3))
    r.axes(r"\nu", "r", r"10^{14}\ Hz", "V", xticks=XT, yticks=[-0.08, -0.04, 0, 0.04, 0.08], over=0.15)
    xs = [5 + 0.075 * k for k in range(101)]
    c.region([r(x, band(x)) for x in xs] + [r(x, -band(x)) for x in reversed(xs)], color="accent")
    c.segment(r(5, 0), r(12.5, 0), color="ink", width=style.CTRL)
    for x, y in zip(NU, RES, strict=True):
        r.point(x, y, color="ink", r=2.0)
