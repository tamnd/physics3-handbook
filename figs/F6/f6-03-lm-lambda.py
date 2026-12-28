"""F6, Chapter 3, fig:nlf-lm-lambda. The trials of Levenberg-Marquardt on the simulated decay from A = 0.5, tau = 2 s.

(a) The damping lambda of each trial, on a logarithmic axis: the first three steps, at lambda = 0.001, 0.01 and 0.1,
raise the chi-square and are refused (hollow); the fourth, at lambda = 1, lowers it and is taken (filled), and from
then on every step is taken and lambda falls tenfold each time. (b) The chi-square after each step taken.
"""
import math

from _f6_03 import DECAY_LM, DECAY_TRIALS, DECAY_Y, T, U, chi2, decay

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = [chi2(decay, T, DECAY_Y, U, p) for p in DECAY_LM]
assert [k for _, k in DECAY_TRIALS] == [False] * 3 + [True] * 7
assert [round(c, 2) for c in C[:5]] == [2067.47, 1320.13, 855.44, 34.83, 33.45]

ALT = ("Two graphs. (a) The damping lambda, on a logarithmic axis from 10^-7 to 10, against the trial number from "
       "1 to 10: three hollow dots climb from 0.001 to 0.1, then filled dots go from 1 at trial 4 down by a factor "
       "of ten at each trial to 10^-6 at trial 10. (b) The chi-square, on a logarithmic axis from 10 to 3000, "
       "against the step from 0 to 7: it falls from about 2000 to 1300 and 860, then drops to 35 at step 3 and "
       "stays at 33 after that.")


@figure("f6-03-lm-lambda", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def lmlambda(a, b):
    f = ph.Frame(a, (0, 10.5), (-7, 1), box=(0, 0, 2.3, 1.7))
    f.axes("\\text{trial}", "\\lambda", "", "", xticks=[1, 4, 7, 10], yticks=[-6, -4, -2, 0],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False, over=0.1)
    for k, (lam, taken) in enumerate(DECAY_TRIALS, start=1):
        f.point(k, math.log10(lam), r=1.8, color="accent" if taken else "ink", hollow=not taken)
    a.caption = "the damping"
    g = ph.Frame(b, (0, 7.5), (1, 3.5), box=(0, 0, 2.3, 1.7))
    g.axes("k", "\\chi^2", "", "", xticks=[0, 1, 2, 3, 4, 5, 6, 7], yticks=[1, 2, 3],
           yticklabels=["10", "100", "1000"], grid=False, over=0.1)
    g.curve(([float(k) for k in range(len(C))], [math.log10(c) for c in C]), color="ink", width=style.CTRL)
    for k, c in enumerate(C):
        g.point(k, math.log10(c), r=1.8, color="accent")
    b.caption = "the chi-square"
