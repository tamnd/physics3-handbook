"""R1, Chapter 3, fig:tdl-fs-counts. The one-hour runs of Frisch and Smith [frisch1963], from
data/R1/frisch-smith-1963 (Table I of the paper).

Six runs on the summit of Mount Washington at runs 1 to 6 and five at Cambridge at runs 1 to 5 of a second group,
each with its counting error sqrt(N). The solid lines are the averages, 563 and 408 an hour. The dashed line is the
count of ex:tdl-fs at sea level without dilation, 563 x 0.054 = 31 an hour (_r1_03).
"""

import math

from _r1_03 import N_SEA, N_TOP, S_NO, fs_runs

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RUNS = fs_runs()
TOP, SEA = RUNS["summit"], RUNS["sea"]
XS_TOP = [float(k) for k in range(1, len(TOP) + 1)]
XS_SEA = [float(k) for k in range(len(TOP) + 2, len(TOP) + 2 + len(SEA))]
NO_DIL = N_TOP * S_NO
assert len(TOP) == 6 and len(SEA) == 5 and round(NO_DIL) == 31
assert max(n + math.sqrt(n) for n in TOP) < 650

ALT = ("A graph of the counts of muons in runs of one hour, from 0 to 700. On the left, six dots for the runs on "
       "the summit of Mount Washington lie between 527 and 588, each with a short error bar, around a solid line at "
       "the average of 563. On the right, five dots for the runs at Cambridge lie between 393 and 436, around a solid "
       "line at 408. A dashed line near the bottom, at 31, shows the count expected at sea level if the muons lived "
       "only 2.2 microseconds in flight.")


@figure("r1-03-fs-counts", size=(FULL, 2.6), aspect="auto", alt=ALT)
def fs_counts(c):
    f = ph.Frame(c, (0, 13), (0, 700), box=(0, 0, 3.9, 2.0))
    f.axes(r"\text{run}", r"N", yunit=r"h^{-1}", xticks=XS_TOP + XS_SEA,
           xticklabels=[str(k) for k in range(1, len(TOP) + 1)] + [str(k) for k in range(1, len(SEA) + 1)],
           yticks=[0, 100, 200, 300, 400, 500, 600, 700])
    for xs, ns, mean in ((XS_TOP, TOP, N_TOP), (XS_SEA, SEA, N_SEA)):
        f.curve(([xs[0] - 0.4, xs[-1] + 0.4], [mean, mean]), color="accent", width=style.VECTOR)
        f.errorbars(xs, ns, yerr=[math.sqrt(n) for n in ns], color="ink", r=2.2)
        c.label(f(xs[-1] + 0.4, mean), str(mean), pos="right", color="accent", gap=3)
    f.curve(([XS_TOP[0] - 0.4, XS_SEA[-1] + 0.4], [NO_DIL, NO_DIL]), color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(XS_SEA[-1] + 0.4, NO_DIL), str(round(NO_DIL)), pos="right", gap=3)
    c.text(f(sum(XS_TOP) / len(XS_TOP), 660), "Mount Washington", pos="center")
    c.text(f(sum(XS_SEA) / len(XS_SEA), 510), "Cambridge", pos="center")
    c.text(f(sum(XS_SEA) / len(XS_SEA), 31), "no dilation", pos="above", gap=4)
