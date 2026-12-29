"""F6, Chapter 6, fig:mce-acf. The autocorrelation of an AR(1) chain against its exact curve.

The estimate rho(k) of the AR(1) chain of 2^20 steps with phi = 0.9 (seed 1, as TestAR1Chain), from
sims/F6/bootstrap/out/ar1-acf.csv, as dots, and the exact 0.9^k as a line. (a) Lags 0 to 60. (b) The same on a log
scale from 10^-3 to 1; the estimates below 10^-3 have no point. The estimate follows the line down to about 0.05,
near lag 28, and from lag 15 on it lies below the line by 0.002 to 0.005, the noise of the chain.
"""
import math

import numpy as np

from _f6_06 import table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = table("ar1-acf.csv")
K = A["k"]
RHO = {int(k): float(r) for k, r in zip(K, A["rho"])}
assert (round(RHO[1], 4), round(RHO[10], 4), round(RHO[20], 4), round(RHO[40], 4)) == (0.8996, 0.3453, 0.1191, 0.0107)
assert np.allclose(A["exact"], 0.9 ** K, atol=6e-6)
GAP = A["rho"][K >= 15] - A["exact"][K >= 15]
assert -0.0051 < GAP.min() and GAP.max() < -0.0018

ALT = ("Two graphs of the autocorrelation against the lag from 0 to 60. (a) Dots that fall from 1 at lag 0 along "
       "a smooth decaying curve, 0.9 to the power k, to near zero by lag 40. (b) The same on a log scale from "
       "0.001 to 1: the curve is a straight falling line. The dots lie on it down to about 0.05 near lag 28, then "
       "fall further and further below it, and the last dot, at 0.001, is near lag 55, where the line is at 0.003.")


@figure("f6-06-acf", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def acf(a, b):
    f = ph.Frame(a, (0, 60), (-0.05, 1.0), box=(0, 0, 2.3, 1.7))
    f.axes("k", "\\hat\\rho(k)", "", "", xticks=[0, 20, 40, 60], yticks=[0, 0.5, 1], grid=False, over=0.1)
    a.segment(f(0, 0), f(60, 0), color="light", width=style.GRID)
    f.curve(lambda k: 0.9 ** k, 0, 60, color="accent", width=style.VECTOR)
    for k, r in zip(K, A["rho"]):
        if k <= 60:
            f.point(float(k), float(r), r=1.1, color="ink")
    a.caption = "the estimate and $0.9^k$"
    g = ph.Frame(b, (0, 60), (-3, 0), box=(0, 0, 2.3, 1.7))
    g.axes("k", "\\hat\\rho(k)", "", "", xticks=[0, 20, 40, 60], yticks=[-3, -2, -1, 0],
           yticklabels=["0.001", "0.01", "0.1", "1"], grid=False, over=0.1)
    g.curve(lambda k: k * math.log10(0.9), 0, 60, color="accent", width=style.VECTOR)
    for k, r in zip(K, A["rho"]):
        if k <= 60 and r > 1e-3:
            g.point(float(k), math.log10(r), r=1.1, color="ink")
    b.caption = "on a log scale"
