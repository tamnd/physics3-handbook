"""F6, Chapter 6, fig:mce-block-boot. The block bootstrap of an AR(1) chain against the error from blocks.

The error of the mean of an AR(1) chain of 16 384 steps with phi = 0.9, against the length b of the blocks on a log
scale from 1 to 1024, from sims/F6/bootstrap/out/block-boot.csv: the block bootstrap with 2000 samples (dots), the
error from blocks (rings), and the exact error of the mean of a block of b steps, sqrt(F(b)/16384) (curve). The
dashed line is the exact error of the mean of the chain, sqrt(F(16384)/16384) = 0.0340. Both estimates reach it at b = 256 and fall
below it by chance at b = 1024, where only 16 blocks remain.
"""
import math

import numpy as np

from _f6_06 import SUMMARY, f_ar1, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

B = table("block-boot.csv")
LB = np.log2(B["b"])
ROW = {int(b): (bb, bl) for b, bb, bl in zip(B["b"], B["block_boot"], B["blocks"])}
EXACT = math.sqrt(f_ar1(0.9, 16384) / 16384)
assert list(B["b"]) == [2 ** k for k in range(11)]
assert all(abs(e - math.sqrt(f_ar1(0.9, int(b)) / 16384)) < 6e-6 for b, e in zip(B["b"], B["exact"]))
assert round(EXACT, 4) == 0.0340 and round(SUMMARY["failures"]["chain_exact"], 3) == 0.034
assert (round(ROW[1][0], 4), round(ROW[1][1], 4)) == (0.0076, 0.0078)
assert (round(ROW[256][0], 4), round(ROW[256][1], 4)) == (0.0346, 0.0335)
assert 0.0275 < min(ROW[1024]) and max(ROW[1024]) < 0.029

ALT = ("A graph of the error of the mean, from 0 to 0.04, against the block length b on a log scale from 1 to "
       "1024. A smooth curve climbs from 0.008 at b equal to 1 and levels off near 0.034, where a dashed line "
       "runs. Dots for the block bootstrap and rings for the error from blocks follow the curve closely up to b "
       "equal to 256, where both are near 0.034. At 512 and 1024 both drop to about 0.028, below the curve.")


@figure("f6-06-block-boot", size=(FULL, 2.2), aspect="auto", alt=ALT)
def block_boot(c):
    f = ph.Frame(c, (0, 10), (0, 0.04), box=(0, 0, 4.4, 1.8))
    f.axes("b", "\\text{error}", "", "", xticks=[0, 2, 4, 6, 8, 10],
           xticklabels=["1", "4", "16", "64", "256", "1024"], yticks=[0, 0.01, 0.02, 0.03, 0.04], grid=False,
           over=0.1)
    c.segment(f(0, EXACT), f(10, EXACT), color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda x: math.sqrt(f_ar1(0.9, 2 ** x) / 16384), 0, 10, color="accent", width=style.VECTOR)
    for x, bb, bl in zip(LB, B["block_boot"], B["blocks"]):
        f.point(float(x), float(bl), r=2.1, color="ink", hollow=True)
        f.point(float(x), float(bb), r=1.2, color="ink")
    c.text(f(10, EXACT), "0.0340", pos="above left", size="footnotesize")
