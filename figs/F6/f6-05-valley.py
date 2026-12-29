"""F6, Chapter 5, fig:mcm-valley. A long valley: the ensemble against the Metropolis algorithm.

The posterior of the offset delta, the deceleration q0 and the jerk j0 from the 955 supernovae below z = 0.5, with
flat priors. q0 and j0 have the correlation -0.960. (a) 5600 points of the ensemble of 32 walkers in the plane of q0
and j0 (grey), and the first 2000 steps of a Metropolis chain with steps along the axes of 0.4 times 2.38/sqrt 3 of
each standard deviation (accent), from the mean. (b) The mean squared jump of j0 for each evaluation of the posterior:
the Metropolis chains with five step sizes (dots, with the acceptance rate beside each), and the ensemble (dashed
line), 0.0675, three times the best chain. All from sims/F6/mcmc/out.
"""
import math

import numpy as np

from _f6_05 import SUMMARY, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PTS = table("jerk-points.csv")
PATH = table("jerk-path.csv")
MH = table("jerk-mh.csv")
JE = SUMMARY["jerk"]["jump_ensemble"]
assert len(PTS["q0"]) == 5600 and abs(JE / MH["jump"].max() - 3.29) < 0.01

ALT = ("Two graphs. (a) A map of j0, from -4 to 2.5, against q0, from -0.7 to 0.4: a long, thin grey cloud runs "
       "from upper left to lower right, and a coloured path of steps covers only part of it. (b) The mean squared "
       "jump of j0, from 0 to 0.08, against the step scale from 0.05 to 1 on a logarithmic axis: dots rise from "
       "0.002 to 0.02, labelled with acceptance rates from 79 to 5 percent, all far below a dashed line at 0.0675 "
       "for the ensemble.")


@figure("f6-05-valley", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def valley(a, b):
    f = ph.Frame(a, (-0.7, 0.4), (-4, 2.5), box=(0, 0, 2.3, 1.9))
    f.axes("q_0", "j_0", "", "", xticks=[-0.6, -0.2, 0.2], yticks=[-4, -2, 0, 2], grid=False, over=0.1)
    for q, j in zip(PTS["q0"], PTS["j0"]):
        f.point(float(q), float(j), r=0.35, color="muted")
    a.path(f.pts(PATH["q0"], PATH["j0"]), color="accent", width=style.GRID)
    a.caption = "the valley of $q_0$ and $j_0$"
    g = ph.Frame(b, (math.log10(0.04), 0.1), (0, 0.08), box=(0, 0, 2.3, 1.9))
    g.axes("\\text{scale}", "\\text{jump}", "", "", xticks=[math.log10(0.05), math.log10(0.2), 0],
           xticklabels=["0.05", "0.2", "1"], yticks=[0, 0.04, 0.08], grid=False, over=0.1)
    b.segment(g(math.log10(0.04), JE), g(0.1, JE), color="accent", width=style.VECTOR, dash="dashed")
    b.text(g(math.log10(0.04), JE) + (0.05, 0.13), "ensemble", pos="right", size="footnotesize", color="accent")
    for s, r, j in zip(MH["scale"], MH["rate"], MH["jump"]):
        g.point(math.log10(s), float(j), r=1.6, color="ink")
        b.text(g(math.log10(s), float(j)) + (0, 0.1), f"{100 * r:.0f}\\%", pos="above", size="footnotesize")
    b.caption = "jump of $j_0$ per evaluation"
