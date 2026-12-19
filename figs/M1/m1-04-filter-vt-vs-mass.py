"""M1, Chapter 4, fig:filter-vt-vs-mass. The result of lab:coffee-filters: the terminal speed against the mass.

A simulated run, not a measurement (the record of _m1_04_lab.py). Left: the mean terminal speed of each stack of 1 to
5 filters, on logarithmic axes, with the standard error of the mean of its five drops as an error bar. The error
bars are about 1 percent, smaller than the dots on this scale. The solid line is the weighted fit of ln v_t against
ln m, slope 0.495 +- 0.009 (chi-square 2.1 for 3 degrees of freedom). The dashed line has slope 1, the linear-drag
prediction, through the point of one filter. Right: the residuals, the percent by which each mean differs from the
fitted line, with the same error bars drawn to a scale that shows them. All five lie within about 1.5 sigma of zero.
"""

import math

from _m1_04 import Frame
from _m1_04_lab import DSLOPE, ICPT, MASS, SLOPE, VT, DVT

from phb.figlib import FULL, figure, style

L10 = math.log(10)
MG = [1000 * m for m in MASS]                                   # g
B10 = (SLOPE * math.log(1e-3) + ICPT) / L10                     # log10 of the fitted v_t at 1 g


def fit(mg):
    return 10 ** (B10 + SLOPE * math.log10(mg))


RES = [100 * (v / fit(m) - 1) for m, v in zip(MG, VT)]
DRES = [100 * e / v for v, e in zip(VT, DVT)]
assert abs(SLOPE - 0.495) < 0.001 and abs(DSLOPE - 0.009) < 0.001
assert abs(fit(1) - 1.098) < 0.001
assert max(abs(r) / d for r, d in zip(RES, DRES)) < 1.1 and max(DRES) < 1.5, (RES, DRES)

ALT = ("Left: a graph on logarithmic axes of the terminal speed in metres per second, from 0.9 to 3, against the mass "
       "of the stack in grams, from 1 to 5. Five dots, for 1 to 5 filters, lie on a straight solid line of slope "
       "0.495 plus or minus 0.009. Their error bars, about 1 percent, are smaller than the dots. A dashed line of "
       "slope 1, the prediction of linear drag, starts at the dot of one filter and rises far above the other dots. "
       "Right: the residuals, the percent by which each speed differs from the solid line, from minus 1 to plus 1.4 "
       "percent, each with an error bar of about 1 percent; all five error bars reach zero or come within 0.1 "
       "percent of it. A note says that the run is simulated.")

Y0, Y1 = math.log10(0.9), math.log10(3.2)
X0, X1 = math.log10(0.85), math.log10(6.0)


@figure("m1-04-filter-vt-vs-mass", size=(FULL, 2.6), panels=2, ratios=(1.35, 1.0), share=False, alt=ALT)
def vt_mass(a, b):
    f = Frame(a, (X0, X1), (Y0, Y1), (0, 0, 7.2, 4.8))
    f.axes(xlabel="m\\,(\\mathrm{g})", ylabel="v_t\\,(\\mathrm{m/s})", xticks=[math.log10(k) for k in (1, 2, 3, 4, 5)],
           xticklabels=["1", "2", "3", "4", "5"], yticks=[math.log10(v) for v in (1.0, 1.5, 2.0, 2.5, 3.0)],
           yticklabels=["1.0", "1.5", "2.0", "2.5", "3.0"])
    a.curve(f.fn(lambda x: B10 + SLOPE * x, X0, X1), color="series1", width=style.CURVE)
    x3 = math.log10(3.2 / VT[0])
    a.curve(f.fn(lambda x: math.log10(VT[0]) + x, 0, x3), color="muted", width=style.CURVE, dash="dashed")
    for m, v, e in zip(MG, VT, DVT):
        f.errbar(math.log10(m), math.log10(v), sy=e / v / L10)
        f.point(math.log10(m), math.log10(v), r=1.8)
    a.label(f(math.log10(4.2), B10 + SLOPE * math.log10(4.2) - 0.02), "\\text{slope } 0.495 \\pm 0.009",
            pos="below right", size="small", color="series1")
    a.text(f(x3 + 0.015, Y1 - 0.025), "slope 1, linear drag", pos="right", size="small", color="mutedtext")
    a.text(f(X1, Y0 + 0.01), "simulated run", pos="above left", size="small", color="mutedtext")

    g = Frame(b, (0.4, 5.6), (-3, 3), (0, 0, 4.8, 4.8))
    g.axes(xlabel="n", ylabel="\\text{residual}\\,(\\%)", xticks=[1, 2, 3, 4, 5], yticks=[-3, -2, -1, 0, 1, 2, 3],
           yticklabels=["-3", "-2", "-1", "0", "1", "2", "3"], xat=-3)
    b.segment(g(0.4, 0), g(5.6, 0), color="series1", width=style.CURVE)
    for n, (r, d) in enumerate(zip(RES, DRES), start=1):
        g.errbar(n, r, sy=d)
        g.point(n, r, r=1.8)
