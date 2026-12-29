"""F6, Chapter 7, fig:hyp-z-of-p. The significance Z against the p-value.

Z = Phi^-1(1 - p) for a one-sided p-value (solid) and Phi^-1(1 - p/2) for a two-sided one (dashed), for p from 1
down to 10^-10 on a log scale. The dots mark 1 to 5 sigma on the one-sided line, and the ring marks the count of 12
on 4.2, p = 0.00137 and Z = 2.99.
"""
import math

from _f6_07 import WINDOW, pval, zval

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert round(zval(1e-10), 2) == 6.36 and round(zval(0.5e-10), 2) == 6.47 and round(zval(0.025), 2) == 1.96

ALT = ("A graph of the significance from 0 to 7 against the p-value on a log scale from 1 on the left to 10 to "
       "the minus 10 on the right. A solid curve rises from 0 at p of one half, steeply at first and then more "
       "slowly, to 6.4 at 10 to the minus 10. A dashed curve, for two-sided values, lies a little above it. Dots "
       "mark 1 to 5 sigma on the solid curve, at 0.16, 0.023, 0.0013, 3 times 10 to the minus 5 and 3 times 10 to "
       "the minus 7. A ring marks 12 events on 4.2 at 0.0014 and 2.99.")


@figure("f6-07-z-of-p", size=(FULL, 2.2), aspect="auto", alt=ALT)
def z_of_p(c):
    f = ph.Frame(c, (0, 10), (0, 7), box=(0, 0, 4.3, 1.8))
    f.axes("p", "Z", "", "", xticks=[0, 2, 4, 6, 8, 10],
           xticklabels=["1", "10^{-2}", "10^{-4}", "10^{-6}", "10^{-8}", "10^{-10}"], yticks=[0, 1, 2, 3, 4, 5, 6, 7],
           grid=False, over=0.1)
    one = [(u, zval(10 ** -u)) for u in [math.log10(2) + i * (10 - math.log10(2)) / 200 for i in range(201)]]
    two = [(u, zval(0.5 * 10 ** -u)) for u in [i * 10 / 200 for i in range(201)]]
    f.curve(([u for u, _ in one], [z for _, z in one]), color="accent", width=style.VECTOR)
    f.curve(([u for u, _ in two], [z for _, z in two]), color="ink", width=style.CTRL, dash="dashed")
    for z in range(1, 6):
        u = -math.log10(pval(z))
        f.point(u, z, r=1.3, color="accent")
        c.label(f(u, z), "%d\\sigma" % z, pos="below right", size="footnotesize")
    u = -math.log10(WINDOW["p"])
    c.circle(f(u, WINDOW["z"]), 0.05, color="ink", width=style.CTRL)
    c.text(f(u, WINDOW["z"]) + (-0.08, 0.05), "12 on 4.2", pos="above left", size="footnotesize")
    c.text(f(6.3, 6.4), "two-sided", pos="left", size="footnotesize")
    c.text(f(8.6, 5.3), "one-sided", pos="below right", size="footnotesize", color="accent")
