"""F3, Chapter 4, fig:mul-exr-grid-mc. The error of the factor of a disc from a grid and from random points.

The factor of a uniform disc of radius 1 is the mean of r^2 over the disc, 1/2 (exr:mul-go-disc, examples/F3/discbeta).
The grid of n by n squares over -1 <= x, y <= 1, averaged over the centres inside the disc, is computed here for
n = 10, 32, 100, 316, 1000 and 3162 (N = n^2 points): beta = 0.5080000, 0.5046471, 0.5003755, 0.5001862, 0.5000368
and 0.5000019, the errors 8.0e-3, 4.6e-3, 3.8e-4, 1.9e-4, 3.7e-5 and 1.9e-6 (asserted; the values of n = 10, 100 and
1000 are those of the Go tests). The random points are the root mean square errors of 20 runs of
discbeta.MonteCarlo (seeds 1 to 20) at N = 10^2 to 10^7: 3.4e-2, 1.1e-2, 3.8e-3, 9.5e-4, 3.4e-4 and 9.7e-5, typed
here from the Go program. The standard error is sqrt(1/12)/sqrt(N pi/4) = 0.326/sqrt(N) (asserted), the dashed accent
line: 3.26e-2 at N = 100 and 1.03e-4 at 10^7 (asserted); each random point lies within 20 percent of it, the scatter
of an RMS of 20 runs (asserted). Log-log axes, N from 10^2 to 10^7 and the error from 10^-7 to 10^-1. The grid error
jumps up and down from one n to the next (by a factor of 10 near n = 1000), so its points show the trend, not a law.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph


def grid(n: int) -> float:
    c = -1 + (np.arange(n) + 0.5) * 2 / n
    total, count = 0.0, 0
    for x in c:
        r2 = x * x + c * c
        inside = r2 < 1
        total += float(r2[inside].sum())
        count += int(inside.sum())
    return total / count


NS = (10, 32, 100, 316, 1000, 3162)
BETA = [grid(n) for n in NS]
assert np.allclose(BETA, (0.5080000, 0.5046471, 0.5003755, 0.5001862, 0.5000368, 0.5000019), atol=6e-7)
GRID_ERR = [abs(b - 0.5) for b in BETA]
assert [f"{e:.1e}" for e in GRID_ERR] == ["8.0e-03", "4.6e-03", "3.8e-04", "1.9e-04", "3.7e-05", "1.9e-06"]
MC_N = [10.0 ** k for k in range(2, 8)]
MC_ERR = [3.4e-2, 1.1e-2, 3.8e-3, 9.5e-4, 3.4e-4, 9.7e-5]       # RMS of 20 runs of discbeta.MonteCarlo
K = math.sqrt(1 / 12) / math.sqrt(math.pi / 4)
assert round(K, 3) == 0.326
assert round(0.326 / math.sqrt(100), 4) == 0.0326 and f"{0.326 / math.sqrt(1e7):.2e}" == "1.03e-04"
assert all(abs(e / (0.326 / math.sqrt(n)) - 1) < 0.2 for n, e in zip(MC_N, MC_ERR, strict=True))

ALT = ("Log-log axes: the number of points N from 10 squared to 10 to the 7 across, the error of the factor of a disc "
       "from 10 to the minus 7 to 10 to the minus 1 up. A dashed accent line, 0.326 over the square root of N, falls "
       "one decade for every two decades of N. The random points, open circles, lie on it, from 3.4 times 10 to the "
       "minus 2 at 100 points to 9.7 times 10 to the minus 5 at 10 to the 7. The grid, dots joined by a solid line, "
       "lies below it and falls faster but unevenly: 8.0 times 10 to the minus 3 at 100 points, 3.7 times 10 to the "
       "minus 5 at a million and 1.9 times 10 to the minus 6 at 10 to the 7.")


@figure("f3-04-exr-grid-mc", size=(4.1, 2.55), alt=ALT)
def grid_mc(c):
    f = ph.Frame(c, (2, 7), (-7, -1), box=(0, 0, 3.6, 2.6))
    f.axes("N", "|\\beta - 1/2|", xticks=[2, 3, 4, 5, 6, 7], yticks=[-7, -6, -5, -4, -3, -2, -1],
           xticklabels=[f"10^{{{k}}}" for k in range(2, 8)], yticklabels=[f"10^{{{k}}}" for k in range(-7, 0)],
           over=0.25)
    f.curve(lambda x: math.log10(0.326) - x / 2, 2, 7, color="accent", width=style.VECTOR, dash="dashed")
    c.label(f(5.6, math.log10(0.326) - 2.8), "0.326/\\sqrt{N}", pos="above right", color="accent", gap=3)
    lx = 2 * np.log10(NS)
    ly = np.log10(GRID_ERR)
    f.curve((lx, ly), color="ink", width=style.VECTOR)
    for x, y in zip(lx, ly, strict=True):
        f.point(x, y, r=2.0)
    for n, e in zip(MC_N, MC_ERR, strict=True):
        f.point(math.log10(n), math.log10(e), r=2.2, hollow=True)
    c.text(f(lx[3], ly[3]), "grid", pos="below left", gap=4)
    c.text(f(3, math.log10(MC_ERR[1])), "random", pos="above right", gap=4)
