"""F6, Chapter 1, fig:prb-tail. The Poisson distribution of mean 4.2 with its tail from 12 in the accent.

The probabilities P(k | 4.2) for k from 0 to 15 on a logarithmic axis. The bars from 12 on add up to 0.00137, the
probability of 12 or more counts when 4.2 are expected.
"""
import math

from _f6_01 import B, logbar, logticks, poisson, tail

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

P12 = tail(12, B)
assert round(P12, 5) == 0.00137 and round(poisson(12, B), 5) == 0.00094
assert round(poisson(4, B), 3) == 0.194 and poisson(15, B) > 1e-5 > poisson(16, B)

ALT = ("A bar chart of probability on a logarithmic axis, from 0.00001 to 1, against the count k, from 0 to 15. The "
       "bars rise to a top of about 0.19 at k = 4 and fall steadily after it. The bars from k = 12 to 15, near "
       "0.001 and below, are in a different colour, and a label reads 12 or more, 0.00137. A dashed vertical line "
       "marks the mean 4.2.")


@figure("f6-01-tail", size=(FULL, 2.3), aspect="auto", alt=ALT)
def tailfig(c):
    f = ph.Frame(c, (-0.8, 15.8), (-5, 0), box=(0, 0, 5.0, 1.8))
    f.axes("k", "P(k \\mid 4.2)", "", "", xticks=[0, 3, 6, 9, 12, 15], yticks=[], grid=False, over=0.1)
    logticks(c, f, (1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1), "y")
    for k in range(16):
        logbar(c, f, k - 0.36, k + 0.36, poisson(k, B), -5, color="accent" if k >= 12 else "ink",
               k=0.55 if k >= 12 else 0.8)
    c.segment(f(B, -5), f(B, 0), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(B, 0), "b = 4.2", pos="right", size="footnotesize")
    c.text(f(13.5, math.log10(poisson(12, B))) + (0, 0.25), "12 or more: 0.00137", pos="above", color="accent")
