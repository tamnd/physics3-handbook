"""F6, Chapter 6, fig:mce-plateau. The error of the mean from blocks, against the length of the blocks.

The error eps(b) from the spread of the means of blocks of b steps, b = 1, 2, 4, ..., 65536, from
sims/F6/bootstrap/out/blocks.csv, on a log scale of b. (a) The AR(1) chain of 2^20 steps with phi = 0.9, with bars
eps/sqrt(2(N/b - 1)), the exact sqrt(F(b)/N) for sigma = 1 as a line and its plateau sqrt(19/N) = 0.00426 dashed.
(b) The tuned and the timid chain of the opening, in units of their errors from tau, 0.00789 and 0.0786.
"""
import math

import numpy as np

from _f6_06 import AR, TIMID, TUNED, f_ar1, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("blocks.csv")
B, N = T["b"], AR["steps"]
LB = np.log2(B)
assert list(B) == [2 ** k for k in range(17)] and N == 2 ** 20
assert np.allclose(T["ar1_exact"], [math.sqrt(f_ar1(0.9, b) / N) for b in B], atol=6e-7)
PLATEAU = math.sqrt(19 / N)
assert round(PLATEAU, 5) == AR["exact_error"] == 0.00426
BAR = T["ar1"] / np.sqrt(2 * (N / B - 1))
RT, RS = T["tuned"] / TUNED["error"], T["timid"] / TIMID["error"]
I = {int(b): i for i, b in enumerate(B)}
assert all(0.975 <= RT[I[b]] <= 1.0 for b in (64, 128, 256, 512, 1024, 2048))
assert [round(T["timid"][I[b]], 3) for b in (1024, 4096)] == [0.068, 0.076]
assert [round(T["timid"][I[b]], 4) for b in (8192, 16384)] == [0.0805, 0.0805]
TICKS = [0, 4, 8, 12, 16]
LABELS = ["1", "16", "256", "4096", "65536"]

ALT = ("Two graphs of the error of the mean against the block length on a log scale from 1 to 65536. (a) For "
       "the AR(1) chain the dots rise from 0.001 at a block of 1 step along a smooth exact curve and level off "
       "near 0.0042 from blocks of about 128 steps, just under a dashed line at 0.00426. Past 4096 steps the "
       "dots scatter and their bars grow. (b) In units of each chain's error, the coloured dots of the tuned "
       "chain rise from 0.46 and reach 1 by a block of 64 steps. The black dots of the timid chain rise from "
       "0.05 much more slowly and reach 1 only near 8192 steps. Past 4096 steps both scatter: the tuned dots "
       "dip to 0.86 and the timid dots climb to 1.25.")


@figure("f6-06-plateau", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def plateau(a, b):
    f = ph.Frame(a, (0, 16), (0, 0.005), box=(0, 0, 2.3, 1.8))
    f.axes("b", "\\epsilon(b)", "", "", xticks=TICKS, xticklabels=LABELS, yticks=[0, 0.002, 0.004],
           yticklabels=["0", "0.002", "0.004"], grid=False, over=0.1)
    a.segment(f(0, PLATEAU), f(16, PLATEAU), color="muted", width=style.GRID, dash="dashed")
    f.curve(lambda k: math.sqrt(f_ar1(0.9, 2 ** k) / N), 0, 16, color="accent", width=style.VECTOR)
    f.errorbars(LB, T["ar1"], yerr=BAR, r=1.1, cap=1.5)
    a.caption = "the AR(1) chain"
    g = ph.Frame(b, (0, 16), (0, 1.3), box=(0, 0, 2.3, 1.8))
    g.axes("b", "\\epsilon(b)/\\epsilon_\\tau", "", "", xticks=TICKS, xticklabels=LABELS,
           yticks=[0, 0.5, 1], grid=False, over=0.1)
    b.segment(g(0, 1), g(16, 1), color="muted", width=style.GRID, dash="dashed")
    b.path(g.pts(LB, RT), color="accent", width=style.CTRL)
    b.path(g.pts(LB, RS), color="ink", width=style.CTRL)
    for k, rt, rs in zip(LB, RT, RS):
        g.point(float(k), float(rt), r=1.1, color="accent")
        g.point(float(k), float(rs), r=1.1, color="ink")
    b.text(g(5.3, 0.8), "step 8", pos="right", size="footnotesize", color="accent")
    b.text(g(9.5, 0.45), "step 0.35", pos="right", size="footnotesize")
    b.caption = "the two chains of the opening"
