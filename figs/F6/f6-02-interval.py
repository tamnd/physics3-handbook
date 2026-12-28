"""F6, Chapter 2, fig:lik-interval. Intervals where ln L has fallen by 1/2.

(a) 12 counts: ln L(mu) minus its top, and the parabola with the same curvature, -(mu - 12)^2/24. The fall by 1/2
gives 8.86 to 15.81 on the curve and 12 -+ 3.46 on the parabola. (b) The 47 events of the Z peak, ln L(M) minus its
top under a Breit-Wigner line of width 2.4955 GeV (dashed) and under the same line smeared by a detector resolution
of 1.5 GeV (solid), each with the area 1 from 80 to 100 GeV. The dotted line is the mass of the Z, 91.1876 GeV. The
numbers are those of TestInterval in examples/F6/likelihood and TestCMS in examples/F6/higgs4l.
"""
import math

from _f6_02 import interval, logpoisson, maximum, zlogl

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MZ = 91.1876                                 # GeV [navas2024]
A12, B12 = interval(lambda mu: logpoisson(12, mu), 12, 0.1, 0, 100)
assert round(A12, 3) == 8.861 and round(B12, 3) == 15.805

FITS = {}
for sd in (0.0, 1.5):
    m, top = maximum(lambda M: zlogl(M, sd), 86, 95, 0.02)
    FITS[sd] = (m, top)
assert round(FITS[0.0][0], 3) == 90.483 and round(FITS[1.5][0], 3) == 90.629
assert round(zlogl(MZ, 0.0) - FITS[0.0][1], 2) == -1.50 and round(zlogl(MZ, 1.5) - FITS[1.5][1], 2) == -0.70

ALT = ("Two graphs of the log-likelihood minus its top. (a) Against the mean mu from 4 to 24: a solid curve that "
       "rises to 0 at 12 and falls more slowly on the right than on the left, and a dashed parabola that matches it "
       "at the top. A horizontal line at minus one half crosses the curve at 8.9 and 15.8 and the parabola at 8.5 "
       "and 15.5. (b) Against the peak position M from 89 to 92.5 GeV: a dashed curve with its top at 90.48 GeV "
       "and a wider solid curve with its top at 90.63 GeV. A dotted vertical line at 91.19 GeV meets the dashed "
       "curve at minus 1.5 and the solid curve at minus 0.7, below the line at minus one half.")


@figure("f6-02-interval", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def intervals(a, b):
    f = ph.Frame(a, (4, 24), (-3, 0.4), box=(0, 0, 2.3, 1.7))
    f.axes("\\mu", "", "", "", xticks=[4, 8, 12, 16, 20, 24], yticks=[-3, -2, -1, 0], grid=False, over=0.1)
    a.segment(f(4, -0.5), f(24, -0.5), color="light", width=style.GRID)
    f.curve(lambda mu: -(mu - 12) ** 2 / 24, 4, 12 + 72**0.5, color="ink", dash="dashed")
    xs = [5.3 + 18.7 * i / 200 for i in range(201)]
    pts = [(x, logpoisson(12, x) - logpoisson(12, 12)) for x in xs]
    pts = [(x, y) for x, y in pts if y >= -3]
    f.curve(([x for x, _ in pts], [y for _, y in pts]), color="accent")
    for x in (A12, B12):
        a.segment(f(x, -3), f(x, -0.5), color="accent", width=style.CTRL, dash="dotted")
    a.caption = "12 counts"
    g = ph.Frame(b, (89, 92.5), (-3, 0.4), box=(0, 0, 2.3, 1.7))
    g.axes("M", "", "GeV", "", xticks=[89, 90, 91, 92], yticks=[-3, -2, -1, 0], grid=False, over=0.1)
    b.segment(g(89, -0.5), g(92.5, -0.5), color="light", width=style.GRID)
    b.segment(g(MZ, -3), g(MZ, 0.4), color="ink", width=style.CTRL, dash="dotted")
    for sd, col, dash in ((0.0, "ink", "dashed"), (1.5, "accent", "solid")):
        m, top = FITS[sd]
        xs = [89 + 3.5 * i / 140 for i in range(141)]
        pts = [(x, zlogl(x, sd) - top) for x in xs]
        pts = [(x, y) for x, y in pts if y >= -3]
        g.curve(([x for x, _ in pts], [y for _, y in pts]), color=col, dash=dash)
    b.caption = "the Z peak"
