"""F6, Chapter 7, fig:hyp-gauss-errors. The two errors and the power of a test on a Gaussian measurement.

(a) The densities of a measurement x of width 1 when the true mean is 0 (grey) and 3 (accent), with the cut of the
test at the level 0.05, z = 1.645: alpha is the tail of the grey curve above the cut, beta the tail of the coloured
curve below it, 0.088. (b) The power 1 - Phi(z_alpha - mu) against the true mean mu, for the levels 0.05, 3 sigma
and 5 sigma. Each curve passes 0.5 where mu equals its cut.
"""
from _f6_07 import gauss, pval, zval

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ZA = zval(0.05)
assert round(ZA, 3) == 1.645 and round(1 - pval(ZA - 3), 3) == 0.088 and round(pval(3 - 5), 4) == 0.9772

ALT = ("Two graphs. (a) Two bell curves of the same width, one centred at 0 and one at 3, with a dashed cut at "
       "1.645. The tail of the left curve right of the cut is shaded as alpha; the tail of the right curve left of "
       "the cut is shaded as beta. (b) Three S-shaped curves of the power against the true mean from 0 to 8, for "
       "the levels 0.05, 3 sigma and 5 sigma; they cross one half at 1.6, 3 and 5.")


@figure("f6-07-gauss-errors", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def gauss_errors(a, b):
    f = ph.Frame(a, (-3.5, 6.5), (0, 0.45), box=(0, 0, 2.3, 1.7))
    f.axes("x", "\\text{density}", "", "", xticks=[-2, 0, 2, 4, 6], yticks=[0, 0.2, 0.4], grid=False, over=0.1)
    up = [ZA + i * (6.5 - ZA) / 60 for i in range(61)]
    down = [-3.5 + i * (ZA + 3.5) / 60 for i in range(61)]
    a.region([f(ZA, 0)] + [f(x, gauss(x)) for x in up] + [f(6.5, 0)], color="muted", k=0.45)
    a.region([f(-3.5, 0)] + [f(x, gauss(x, 3)) for x in down] + [f(ZA, 0)], color="accent", k=0.4)
    f.curve(gauss, -3.5, 6.5, color="muted", width=style.VECTOR)
    f.curve(lambda x: gauss(x, 3), -3.5, 6.5, color="accent", width=style.VECTOR)
    a.segment(f(ZA, 0), f(ZA, 0.44), color="ink", width=style.CTRL, dash="dashed")
    a.label(f(2.1, 0.03), "\\alpha", pos="right", size="footnotesize")
    a.label(f(1.3, 0.03), "\\beta", pos="left", size="footnotesize", color="accent")
    a.caption = "$\\mu = 0$ and $\\mu = 3$"
    g = ph.Frame(b, (0, 8), (0, 1), box=(0, 0, 2.3, 1.7))
    g.axes("\\mu", "1 - \\beta", "", "", xticks=[0, 2, 4, 6, 8], yticks=[0, 0.5, 1], grid=False, over=0.1)
    for z, color, name in ((ZA, "muted", "0.05"), (3, "accent", "3\\sigma"), (5, "ink", "5\\sigma")):
        g.curve(lambda mu, z=z: pval(z - mu), 0, 8, color=color, width=style.VECTOR)
        b.label(g(z, 0.5), name, pos="right", size="footnotesize", color=color)
    b.caption = "the power against $\\mu$"
