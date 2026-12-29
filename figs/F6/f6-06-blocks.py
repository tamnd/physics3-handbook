"""F6, Chapter 6, fig:mce-blocks. The still of the moving figure mce-blocks: the error of a mean from blocks.

The AR(1) chain of 4096 steps with phi = 0.9 from the seed of the moving figure, made again by blocks_chain.
(a) The first 256 steps, with the mean of each block of 16 steps as a level line across its block. (b) The error
from blocks of b = 2^k steps, k = 0 to 9, in units of the true error sqrt(2 tau/4096) = 0.068, as dots, and the exact
sqrt(F(b)/(2 tau)) as a line. The large dot is b = 16, where 256 blocks give the error 0.047, 0.69 of the true error.
"""
import math

from _f6_06 import block_err, blocks_chain, f_ar1, tau_ar1

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PHI, N, B, SHOW, KMAX = 0.9, 4096, 16, 256, 9
X = blocks_chain(PHI, N)
TRUTH = math.sqrt(2 * tau_ar1(PHI) / N)
ERRS = [block_err(X, 2 ** k) / TRUTH for k in range(KMAX + 1)]
assert abs(X[0] + 0.8581174139953626) < 1e-12 and abs(block_err(X, B) - 0.04670336797303493) < 1e-12
assert round(TRUTH, 3) == 0.068 and round(ERRS[4], 2) == 0.69
assert round(ERRS[7], 2) == 0.95 and round(ERRS[9], 2) == 0.77

ALT = ("Two graphs. (a) A jagged trace of the chain over its first 256 steps, wandering between about -2.8 and 1.9 "
       "in slow swings, with sixteen short level lines, each the mean of a block of 16 steps. (b) The error from "
       "blocks, in units of the true error, against the block length from 1 to 512 on a log scale. A smooth "
       "curve rises from 0.23 towards 1. The dots follow it from 0.23 to 0.69 at 16 steps, marked with a large "
       "dot, reach 0.95 at 128 steps and fall back to 0.77 at 512 steps.")


@figure("f6-06-blocks", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def blocks(a, b):
    f = ph.Frame(a, (0, SHOW), (-3.5, 3.5), box=(0, 0, 2.3, 1.8))
    f.axes("t", "x_t", "", "", xticks=[0, 128, 256], yticks=[-3, 0, 3], grid=False, over=0.1, xat=-3.5)
    a.segment(f(0, 0), f(SHOW, 0), color="light", width=style.GRID)
    a.path(f.pts([i + 0.5 for i in range(SHOW)], X[:SHOW]), color="muted", width=style.CTRL)
    for j in range(SHOW // B):
        m = float(X[j * B:(j + 1) * B].mean())
        a.segment(f(j * B, m), f((j + 1) * B, m), color="accent", width=style.VECTOR)
    a.caption = "the chain and its block means"
    g = ph.Frame(b, (0, KMAX), (0, 1.5), box=(0, 0, 2.3, 1.8))
    g.axes("b", "\\epsilon(b)/\\epsilon", "", "", xticks=[0, 3, 6, 9], xticklabels=["1", "8", "64", "512"],
           yticks=[0, 0.5, 1, 1.5], grid=False, over=0.1)
    b.segment(g(0, 1), g(KMAX, 1), color="light", width=style.GRID)
    g.curve(lambda k: math.sqrt(f_ar1(PHI, 2 ** k) / (2 * tau_ar1(PHI))), 0, KMAX, color="accent",
            width=style.VECTOR)
    for k, r in enumerate(ERRS):
        g.point(k, r, r=2.6 if k == 4 else 1.3, color="accent" if k == 4 else "ink")
    b.caption = "the error from blocks"
