"""F6, Chapter 7, fig:hyp-p-area. The p-value as a tail, and the significance that has the same tail.

(a) The Poisson probabilities of n on the background 4.2, on a log scale from 10^-6 to 1; the bars of 12 and more
(accent) add up to the p-value 0.00137. (b) The normal density of width 1; the shaded tail beyond Z = 2.99 has the
same area 0.00137. The dashed line marks (12 - 4.2)/sqrt(4.2) = 3.81, where the Gaussian estimate of Chapter 1
puts the count.
"""
import math

from _f6_07 import WINDOW, B, N, gauss, hbar, poisson, tail, zval

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

P = tail(N, B)
ZN = zval(P)
assert round(P, 5) == 0.00137 and round(ZN, 2) == 2.99 and WINDOW["z_gauss"] == 3.806
assert round(poisson(N, B) / P, 2) == 0.69

ALT = ("Two graphs. (a) Bars of the probability of a count from 0 to 20 on a log scale from one in a million to 1. "
       "They peak at 4 near 0.2 and fall steadily. The bars from 12 up are coloured; the first is near 0.001 and "
       "each next one is lower. (b) A bell curve of the standard normal density from minus 4 to 5. The thin tail "
       "beyond 2.99 is shaded. A dashed line stands further right, at 3.81.")


@figure("f6-07-p-area", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def p_area(a, b):
    f = ph.Frame(a, (-0.6, 20.6), (-6, 0), box=(0, 0, 2.3, 1.7))
    f.axes("n", "P(n)", "", "", xticks=[0, 4, 8, 12, 16, 20], yticks=[-6, -4, -2, 0],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False, over=0.1)
    for k in range(21):
        y = math.log10(poisson(k, B))
        if y > -6:
            hbar(a, f, k - 0.4, k + 0.4, y, color="accent" if k >= N else "muted", k=0.7 if k >= N else 0.6,
                 base=-6)
    a.text(f(12.5, -1.6), "sum: 0.00137", pos="right", size="footnotesize", color="accent")
    a.caption = "12 or more on 4.2"
    g = ph.Frame(b, (-4, 5), (0, 0.42), box=(0, 0, 2.3, 1.7))
    g.axes("z", "\\phi(z)", "", "", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.2, 0.4], grid=False, over=0.1)
    xs = [ZN + i * (5 - ZN) / 60 for i in range(61)]
    b.region([g(ZN, 0)] + [g(x, gauss(x)) for x in xs] + [g(5, 0)], color="accent", k=0.3)
    g.curve(gauss, -4, 5, color="ink", width=style.VECTOR)
    b.segment(g(ZN, 0), g(ZN, 0.2), color="accent", width=style.CTRL)
    b.label(g(ZN, 0.2), "Z = 2.99", pos="above", size="footnotesize", color="accent")
    b.segment(g(WINDOW["z_gauss"], 0), g(WINDOW["z_gauss"], 0.1), color="ink", width=style.CTRL, dash="dashed")
    b.label(g(WINDOW["z_gauss"], 0.1), "3.81", pos="above right", size="footnotesize")
    b.caption = "the same tail of a Gaussian"
