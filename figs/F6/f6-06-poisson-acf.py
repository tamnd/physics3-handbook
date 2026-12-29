"""F6, Chapter 6, fig:mce-poisson-acf. The autocorrelation of the two chains of the opening.

The estimate rho(k) of each chain of a million steps on the posterior of 12 counts, from
sims/F6/bootstrap/out/poisson-acf.csv, against the lag on a log scale from 1 to 5000. The tuned chain (step 8)
loses its correlation within 10 steps; the timid chain (step 0.35) keeps half of it for about 160 steps. The marks
are Sokal's windows, 12 and 1205 steps.
"""
import math

import numpy as np

from _f6_06 import TIMID, TUNED, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = table("poisson-acf.csv")
K = A["k"]
R1 = {int(k): float(r) for k, r in zip(K, A["tuned"])}
R2 = {int(k): float(r) for k, r in zip(K, A["timid"])}
assert round(R1[1], 3) == 0.650 and round(R1[10], 4) == 0.0147 and round(R2[1], 4) == 0.9955
assert round(R2[147], 3) == 0.530 and round(R2[178], 3) == 0.467 and round(R2[1000], 4) == 0.0193
L = K[K >= 1]

ALT = ("A graph of the autocorrelation, from -0.2 to 1, against the lag on a log scale from 1 to 5000. The "
       "coloured curve of the tuned chain starts at 0.65 at lag 1 and falls to zero by lag 10. The black curve "
       "of the timid chain falls slowly from 1, passes 0.5 near lag 160 and reaches zero near lag 1300, then "
       "stays within 0.03 of zero. Short marks on the axis show the windows at 12 and 1205.")


@figure("f6-06-poisson-acf", size=(FULL, 2.2), aspect="auto", alt=ALT)
def poisson_acf(c):
    f = ph.Frame(c, (0, math.log10(5000)), (-0.2, 1.0), box=(0, 0, 4.4, 1.8))
    f.axes("k", "\\hat\\rho(k)", "", "", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"],
           yticks=[0, 0.5, 1], grid=False, over=0.1, xat=-0.2)
    c.segment(f(0, 0), f(math.log10(5000), 0), color="light", width=style.GRID)
    for key, color, w, words in (("tuned", "accent", TUNED["window"], "step 8"),
                                 ("timid", "ink", TIMID["window"], "step 0.35")):
        rho = A[key][K >= 1]
        c.path(f.pts(np.log10(L), rho), color=color, width=style.VECTOR)
        for k, r in zip(L, rho):
            f.point(math.log10(k), float(r), r=1.0, color=color)
        c.segment(f(math.log10(w), -0.2), f(math.log10(w), -0.04), color=color, width=style.VECTOR)
        c.label(f(math.log10(w), -0.12), "W = %d" % w, pos="right", size="footnotesize", color=color)
    c.text(f(0.25, 0.62), "step 8", pos="right", size="footnotesize", color="accent")
    c.text(f(1.6, 0.95), "step 0.35", pos="right", size="footnotesize")
