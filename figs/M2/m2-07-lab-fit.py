"""M2, Chapter 7, fig:trw-lab-fit. Simulated readings of lab:trw-rope-join (_m2_07_lab), not a measurement.

(a) The measured R = h_r/h_i and T = h_t/h_i of the four runs against Z2/Z1 from the kitchen scale (0.35, 0.50,
2.00, 2.83), on a log axis from 0.25 to 4, with the curves R = (1 - r)/(1 + r) and T = 2/(1 + r) of
eq:trw-coefficients. The error bars are one standard deviation, 0.01 (SIG_R). Each measured value is 2 to 5 percent
smaller in size than the curve. (b) T - R of each run (0.95, 0.96, 0.97, 0.95), with error bars of one standard
deviation of the difference, sqrt(2) 0.01; the line at 1 is the value at the join, and the dashed line is the mean,
0.96.
"""

import numpy as np

from _m2_07_lab import Q, Q_MEAN, R, RATIO, SIG_R, T

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SIG_Q = float(np.sqrt(2) * SIG_R[0])
assert abs(SIG_Q - 0.014) < 1e-3

ALT = ("Simulated readings, not a measurement. (a) A graph against the ratio of the impedances on a log scale from "
       "0.25 to 4. A falling curve of the transmission coefficient goes from about 1.6 to 0.4, and a falling curve "
       "of the reflection coefficient from about 0.6 to minus 0.6. Four points with small error bars lie just "
       "below the transmission curve, and four lie just inside the reflection curve, nearer to zero. (b) The "
       "transmission minus the reflection coefficient for the runs 1 to 4, between 0.95 and 0.97, each below a "
       "solid line at 1 and near a dashed line at 0.96.")


@figure("m2-07-lab-fit", size=(FULL, 2.4), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def labfit(a, b):
    lo, hi = np.log10(0.25), np.log10(4)
    f = ph.Frame(a, (lo, hi), (-0.75, 1.75), box=(0, 0, 3.4, 2.1))
    ticks = [0.25, 0.5, 1, 2, 4]
    f.axes("Z_2/Z_1", "", xticks=list(np.log10(ticks)), xticklabels=[str(t) for t in ticks],
           yticks=[-0.5, 0, 0.5, 1, 1.5], xat=-0.75)
    a.segment(f(lo, 0), f(hi, 0), color="muted", width=style.CONSTR)
    lx = np.linspace(lo, hi, 300)
    r = 10 ** lx
    f.curve((lx, 2 / (1 + r)), color="series1", width=style.VECTOR, label="\\mathcal{T}", at=0.08,
            pos="above right")
    f.curve((lx, (1 - r) / (1 + r)), color="series2", width=style.VECTOR, label="\\mathcal{R}", at=0.08,
            pos="below left")
    f.errorbars(np.log10(RATIO), T, yerr=SIG_R, color="series1")
    f.errorbars(np.log10(RATIO), R, yerr=SIG_R, color="series2")
    a.caption = "measured and predicted"

    g = ph.Frame(b, (0.5, 4.5), (0.9, 1.02), box=(0, 0, 2.6, 2.1))
    g.axes("\\text{run}", "\\mathcal{T} - \\mathcal{R}", xticks=[1, 2, 3, 4], yticks=[0.92, 0.94, 0.96, 0.98, 1.0],
           yticklabels=["0.92", "0.94", "0.96", "0.98", "1.00"], xat=0.9)
    b.segment(g(0.5, 1.0), g(4.5, 1.0), color="muted", width=style.CTRL)
    b.segment(g(0.5, Q_MEAN), g(4.5, Q_MEAN), color="ink", width=style.CTRL, dash="dashed")
    b.text(g(2.5, 0.925), "mean")
    b.arrow(g(2.5, 0.931), g(2.5, Q_MEAN - 0.002), width=style.CTRL)
    g.errorbars([1, 2, 3, 4], Q, yerr=SIG_Q)
    b.caption = "the loss"
