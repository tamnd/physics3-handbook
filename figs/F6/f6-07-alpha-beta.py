"""F6, Chapter 7, fig:hyp-alpha-beta. The two errors of the count test with the critical count 9.

(a) The Poisson probabilities of n on the background 4.2; the bars of 9 and more (accent) add up to alpha =
0.0279, the size of the test at the level 0.05. (b) The same for the background and a signal of 8, mean 12.2; the
bars below 9 (accent) add up to beta = 0.142, and the rest to the power 0.858. The dashed line is the cut.
"""
from _f6_07 import B, CRIT, S, hbar, poisson, tail

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 9
ALPHA, BETA = tail(C, B), 1 - tail(C, B + S)
assert C == CRIT["c_0.05"] and round(ALPHA, 4) == 0.0279 and round(BETA, 3) == 0.142

ALT = ("Two bar charts of the probability of a count from 0 to 25, with a dashed cut between 8 and 9. (a) The "
       "background 4.2 by itself: grey bars peak at 4; the few small bars right of the cut are coloured and hold "
       "alpha, 0.028. (b) The background and a signal of 8: grey bars right of the cut peak at 12 and hold the "
       "power 0.858; the coloured bars left of the cut hold beta, 0.142.")


@figure("f6-07-alpha-beta", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def alpha_beta(a, b):
    for c, mu, cap, err in ((a, B, "background only, $b = 4.2$", "alpha"), (b, B + S, "signal $s = 8$ added", "beta")):
        f = ph.Frame(c, (-0.6, 25.6), (0, 0.21), box=(0, 0, 2.3, 1.7))
        f.axes("n", "P(n)", "", "", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 0.1, 0.2], grid=False, over=0.1)
        for k in range(26):
            hot = k >= C if err == "alpha" else k < C
            hbar(c, f, k - 0.4, k + 0.4, poisson(k, mu), color="accent" if hot else "muted", k=0.7 if hot else 0.6)
        c.segment(f(C - 0.5, 0), f(C - 0.5, 0.2), color="ink", width=style.CTRL, dash="dashed")
        if err == "alpha":
            c.label(f(10.5, 0.06), "\\alpha = 0.028", pos="right", size="footnotesize", color="accent")
        else:
            c.label(f(7.5, 0.15), "\\beta = 0.142", pos="left", size="footnotesize", color="accent")
            c.label(f(17, 0.12), "1 - \\beta = 0.858", pos="right", size="footnotesize")
        c.caption = cap
