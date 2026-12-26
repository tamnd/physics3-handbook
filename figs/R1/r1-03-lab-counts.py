"""R1, Chapter 3, fig:tdl-lab-counts and ex:tdl-lab. Simulated readings of lab:tdl-muons, not a measurement, from
sims/R1/muons/out.

(a) Twelve runs of 30 minutes, on the roof (hollow dots) and at the foot (filled dots) in turn, each with its
counting error sqrt(N). The two lines are the counts expected at the foot from the mean of the roof, 3050/6 = 508,
with time dilation (ratio 0.9887) and without it (ratio 0.8177).
(b) The predicted ratio of the rates at the foot and on the roof against the height, with dilation and without it,
and the simulated ratio at 100 m, 3099/3050 = 1.016 with the error 0.026.
"""

import math
import os

from _r1_03 import MU_OUT, lab_runs, lab_summary

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = lab_summary()
RUNS = lab_runs()
ROOF = [(k, n) for k, p, n in RUNS if p == "roof"]
FOOT = [(k, n) for k, p, n in RUNS if p == "foot"]
MEAN = S["simulated_counts_on_the_roof"] / len(ROOF)
DIL, NEWT = MEAN * S["ratio_with_dilation"], MEAN * S["ratio_without_dilation"]
R = ph.read_table(os.path.join(MU_OUT, "ratio.csv"))
assert len(ROOF) == len(FOOT) == 6 and round(MEAN) == 508
assert round(DIL) == 503 and round(NEWT) == 416
assert all(350 < n - math.sqrt(n) and n + math.sqrt(n) < 600 for _, n in ROOF + FOOT)

ALT = ("Two graphs of simulated readings. The first shows the counts in twelve runs of 30 minutes, taken in turn on "
       "the roof and at the foot of a building 100 metres tall. All twelve lie between 486 and 540, each with an "
       "error bar of about 22. A solid line at 503 is the count expected at the foot with time dilation, and a "
       "dashed line at 416 the count expected without it. The second graph shows the predicted ratio of the rate "
       "at the foot to the rate on the roof, against the height from 0 to 400 metres. With dilation it falls "
       "slowly, to 0.95 at 400 metres. Without dilation it falls fast, to 0.45. The simulated ratio at 100 metres, "
       "1.016 with an error bar of 0.026, lies on the first curve and far above the second.")


@figure("r1-03-lab-counts", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def lab_counts(a, b):
    # (a) the runs
    f = ph.Frame(a, (0, 13), (350, 600), box=(0, 0, 2.3, 1.7))
    f.axes(r"\text{run}", r"N", xticks=[2, 4, 6, 8, 10, 12], yticks=[350, 400, 450, 500, 550, 600])
    f.curve(([0.5, 12.5], [DIL, DIL]), color="accent", width=style.VECTOR)
    f.curve(([0.5, 12.5], [NEWT, NEWT]), color="ink", width=style.VECTOR, dash="dashed")
    f.errorbars([k for k, _ in ROOF], [n for _, n in ROOF], yerr=[math.sqrt(n) for _, n in ROOF], color="ink",
                r=2.2, hollow=True)
    f.errorbars([k for k, _ in FOOT], [n for _, n in FOOT], yerr=[math.sqrt(n) for _, n in FOOT], color="ink",
                r=2.2)
    a.label(f(12.5, DIL), str(round(DIL)), pos="right", color="accent", gap=3)
    a.label(f(12.5, NEWT), str(round(NEWT)), pos="right", gap=3)
    a.text(f(6.5, NEWT), "no dilation", pos="above", gap=4)
    a.caption = "the runs"
    # (b) the ratio against the height
    g = ph.Frame(b, (0, 400), (0.4, 1.05), box=(0, 0, 2.3, 1.7))
    g.axes(r"h", r"R_\mathrm{f}/R_\mathrm{r}", xunit=r"m", xticks=[0, 100, 200, 300, 400],
           yticks=[0.4, 0.6, 0.8, 1.0])
    g.curve((list(R["h_m"]), list(R["with_dilation"])), color="accent", width=style.CURVE)
    g.curve((list(R["h_m"]), list(R["without_dilation"])), color="ink", width=style.CURVE, dash="dashed")
    g.errorbars([100.0], [S["simulated_ratio"]], yerr=[S["simulated_ratio_error"]], color="ink", r=2.2)
    b.text(g(300, 0.96), "dilation", pos="below", gap=6)
    b.text(g(260, 0.56), "no dilation", pos="right", gap=4)
    b.caption = "the ratio"
