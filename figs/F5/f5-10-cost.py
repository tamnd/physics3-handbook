"""F5, Chapter 10, fig:fft-cost. The time of one transform against N.

The times are the fastest of many runs of DFT and Transform of fft.go on one core of the writer's computer (an 8-core
server under load, Go 1.26), measured with a scratch test that called each function repeatedly: DFT for N = 8 to
8192, Transform for N = 8 to 65536. The thin lines are c N^2 and c' N log2 N, drawn through the points at N = 256.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NS = [2 ** n for n in range(3, 17)]
T_DFT = [4.6e-07, 1.461e-06, 5.279e-06, 2.061e-05, 8.243e-05, 3.374e-04, 1.436e-03, 6.136e-03, 7.021e-02,
         2.555e-01, 1.072]
T_FFT = [1.7e-07, 3.9e-07, 8.81e-07, 1.972e-06, 4.206e-06, 1.023e-05, 1.835e-05, 3.798e-05, 7.95e-05, 2.026e-04,
         4.934e-04, 1.139e-03, 2.632e-03, 6.407e-03]
assert f"{T_DFT[9] / T_FFT[9]:.0f}" == "1261" and NS[9] == 4096
C2 = T_DFT[5] / 256 ** 2
C1 = T_FFT[5] / (256 * 8)
LG = [3 + 0.1 * i for i in range(131)]

ALT = ("A plot of the time of one transform, from a tenth of a microsecond to about ten seconds on a logarithmic "
       "scale, against the number of samples N from 8 to 65536, also logarithmic. Black dots for the direct sum rise "
       "steeply, from about half a microsecond at N = 8 to about one second at N = 8192, along a thin line of slope "
       "2, with a jump above the line from N = 2048 on. Accent dots for the FFT rise slowly, from about 0.2 "
       "microseconds at N = 8 to about 6 milliseconds at N = 65536, close to a thin curve proportional to N log N.")


@figure("f5-10-cost", size=(FULL * 0.8, 2.4), panels=1, alt=ALT)
def cost_fig(a):
    g = ph.Frame(a, (2.6, 16.6), (-7.2, 1.2), box=(0, 0, 3.4, 1.9))
    g.axes("N", "\\text{time}", "", "s", xticks=[4, 8, 12, 16], xticklabels=["16", "256", "4096", "65536"],
           yticks=[-6, -4, -2, 0], yticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=False, xat=-7.2,
           yat=2.6)
    g.curve((LG[:111], [math.log10(C2 * 4 ** x) for x in LG[:111]]), color="muted", width=style.CONSTR)
    g.curve((LG, [math.log10(C1 * 2 ** x * x) for x in LG]), color="muted", width=style.CONSTR)
    for n, t in zip(NS, T_DFT):
        g.point(math.log2(n), math.log10(t), r=1.9)
    for n, t in zip(NS, T_FFT):
        g.point(math.log2(n), math.log10(t), r=1.9, color="accent")
    a.text(g(10.5, -1.0), "direct sum", pos="left")
    a.text(g(13, -3.6), "FFT", pos="below right", color="accent")
    a.label(g(13.6, 0.9), "N^2", pos="right")
    a.label(g(13.5, -2.7), "N\\log_2 N", pos="above left")
