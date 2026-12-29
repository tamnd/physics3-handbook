"""F6, Chapter 7, fig:hyp-counts. The distribution of the count in the window under each hypothesis.

The Poisson probabilities of the count n in the window from 121 to 130 GeV, for the background only, b = 4.2
(grey), and for the background and a signal of 8 events, b + s = 12.2 (accent), for n from 0 to 25. The bars of
each count stand side by side. The dashed line marks the observed count, 12.
"""
from _f6_07 import B, N, S, hbar, poisson

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

P0 = [poisson(k, B) for k in range(26)]
P1 = [poisson(k, B + S) for k in range(26)]
assert round(max(P0), 4) == 0.1944 and P0.index(max(P0)) == 4 and round(max(P1), 4) == 0.1142
assert round(P0[N], 5) == 0.00094 and P1.index(max(P1)) == N and round(P1[11], 3) == 0.112

ALT = ("Bars of the probability of a count from 0 to 25. Grey bars, for the background 4.2 by itself, peak at 4 with "
       "0.19 and fall to almost nothing by 12. Coloured bars, for the background and a signal of 8, form a lower "
       "and wider hump that peaks at 12 with 0.11 and reaches out to 22. A dashed line at 12 marks the "
       "observed count; there the grey bar is invisible and the coloured bar is near its top.")


@figure("f6-07-counts", size=(FULL, 2.0), aspect="auto", alt=ALT)
def counts(c):
    f = ph.Frame(c, (-0.6, 25.6), (0, 0.21), box=(0, 0, 4.5, 1.6))
    f.axes("n", "P(n)", "", "", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 0.1, 0.2], grid=False, over=0.1)
    for k in range(26):
        hbar(c, f, k - 0.4, k, P0[k], color="muted", k=0.6)
        hbar(c, f, k, k + 0.4, P1[k], color="accent")
    c.segment(f(N, 0), f(N, 0.2), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(N, 0.2), "n = 12", pos="right", size="footnotesize")
    c.label(f(5, 0.195), "b = 4.2", pos="right", size="footnotesize", color="muted")
    c.label(f(14, 0.12), "b + s = 12.2", pos="right", size="footnotesize", color="accent")
