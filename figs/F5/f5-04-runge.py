"""F5, Chapter 4, fig:drv-runge. Polynomials and splines through Runge's function 1/(1 + 25x^2) on [-1, 1].

(a) runge of _f5_04s in ink, the polynomial (lagrange) through 11 equally spaced nodes dashed, with the nodes as hollow
dots, and the polynomial through 11 Chebyshev nodes in accent, with the nodes as accent dots. (b) worst of _f5_04s, the
largest error on 2001 points, against the number of nodes from 5 to 21: hollow ink dots for the polynomial on equal
nodes, accent dots for the polynomial on Chebyshev nodes and ink dots for the natural spline on equal nodes, as in
ExampleLagrange of examples/F5/spline.
"""

import math

from _f5_04s import chebyshev, equal, lagrange, natural, runge, worst

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XE, XC = equal(-1, 1, 11), chebyshev(-1, 1, 11)
YE, YC = [runge(v) for v in XE], [runge(v) for v in XC]
NS = list(range(5, 22, 2))


def errors(n):
    xe, xc = equal(-1, 1, n), chebyshev(-1, 1, n)
    ye, yc = [runge(v) for v in xe], [runge(v) for v in xc]
    return (worst(runge, lambda x: lagrange(xe, ye, x)), worst(runge, lambda x: lagrange(xc, yc, x)),
            worst(runge, natural(xe, ye)[0]))


ERR = [errors(n) for n in NS]
assert f"{ERR[-1][0]:.2e}" == "5.98e+01" and f"{ERR[-1][1]:.2e}" == "1.53e-02"

ALT = ("Two graphs. Left: y from about -0.3 to 2 against x from -1 to 1. A black bell-shaped curve rises from near 0 "
       "at both ends to 1 at x = 0. A dashed curve passes through eleven equally spaced hollow dots on the bell. It "
       "follows the bell in the middle but swings near the ends, up to about 2 near x = -0.94 and x = 0.94. It is "
       "labelled equal. An accent curve passes through eleven accent dots that crowd towards the ends. It lies close "
       "to the bell everywhere and is labelled Chebyshev. Right: the largest error on a logarithmic scale, from 10 to "
       "the -3 to 100, against the number of nodes, from 5 to 21. Hollow dots, labelled equal, rise from about 0.4 to "
       "about 60. Accent dots, labelled Chebyshev, fall from about 0.4 to about 0.015. Black dots, labelled spline, "
       "fall from about 0.3 to about 0.003.")


@figure("f5-04-runge", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def rungefig(a, b):
    g = ph.Frame(a, (-1.08, 1.08), (-0.4, 2.15), box=(0, 0, 2.3, 1.7))
    g.axes("x", "y", "", "", xticks=[-1, 0, 1], yticks=[0, 1, 2], grid=False)
    g.curve(lambda x: lagrange(XE, YE, x), -1, 1, color="ink", width=style.CTRL, dash="dashed", n=400)
    g.curve(lambda x: lagrange(XC, YC, x), -1, 1, color="accent", n=400)
    g.curve(runge, -1, 1, color="ink", n=400)
    for x, y in zip(XE, YE):
        g.point(x, y, r=1.8, hollow=True)
    for x, y in zip(XC, YC):
        g.point(x, y, r=1.5, color="accent")
    a.text(g(-0.86, 1.8), "equal", pos="right")
    a.text(g(0.3, 0.75), "Chebyshev", pos="right", color="accent")
    a.caption = "the polynomials"
    h = ph.Frame(b, (4, 22), (-3.2, 2.3), box=(0, 0, 2.3, 1.7))
    h.axes("n", "|\\text{error}|", "", "", xticks=[5, 9, 13, 17, 21], yticks=[-3, -2, -1, 0, 1, 2],
           yticklabels=["10^{-3}", "10^{-2}", "10^{-1}", "1", "10", "10^{2}"], grid=False, xat=-3.2, yat=4)
    for n, (ee, ec, es) in zip(NS, ERR):
        h.point(n, math.log10(ee), r=1.8, hollow=True)
        h.point(n, math.log10(ec), r=1.8, color="accent")
        h.point(n, math.log10(es), r=1.8)
    b.text(h(13, 1.5), "equal", pos="left")
    b.text(h(NS[-1], math.log10(ERR[-1][1])), "Chebyshev", pos="above", color="accent")
    b.text(h(NS[2], math.log10(ERR[2][2])), "spline", pos="below")
    b.caption = "the largest error"
