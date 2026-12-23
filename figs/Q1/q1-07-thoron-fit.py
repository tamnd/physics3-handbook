"""Q1, Chapter 7, fig:dcy-thoron-fit. Rutherford's thoron currents of 1900 (data/Q1/rutherford1900-thoron, Table
III): (a) on a logarithmic axis, with the least squares line of ln I against t (t_half = 60.6 s) and the line of the
half-life of radon-220 in NUBASE2020, 55.6 s, through I = 1 at t = 0; (b) the residuals of ln I about the fit."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import RN220_HALF, TH_A, TH_B, TH_HALF, TH_I, TH_RES, TH_T  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two panels. Panel (a): the relative current I on a logarithmic axis from 0.01 to 1 against the time from 0 to "
       "400 s. Eight dots fall from 1 at time 0 to 0.018 at 360 s. A straight solid line labelled fit, half-life 60.6 "
       "s, passes among them. A dashed line labelled 55.6 s, NUBASE2020, starts at 1 and falls more steeply. Panel "
       "(b): the residual, the log of the reading minus the log of the fit, from minus 0.3 to 0.3, against the same "
       "time axis, with a horizontal line at zero. The eight residuals lie between about minus 0.22 and plus 0.18; the"
       " last one is the highest.")

L10 = math.log(10)
assert f"{TH_HALF:.1f}" == "60.6" and f"{RN220_HALF:.1f}" == "55.6"
assert f"{min(TH_RES):.2f}" == "-0.22" and f"{max(TH_RES):.2f}" == "0.18" and TH_RES[-1] == max(TH_RES)


@figure("q1-07-thoron-fit", size=(FULL, 2.6), alt=ALT)
def thoron_fit(c):
    g = ph.Frame(c, (0, 400), (-2, 0), box=(0, 0, 3.2, 2.8))
    g.axes("t", "I", "s", "", xticks=[0, 100, 200, 300, 400], yticks=[-2, -1, 0],
           yticklabels=["0.01", "0.1", "1"])
    g.curve(lambda t: (TH_A + TH_B * t) / L10, 0, (-2 * L10 - TH_A) / TH_B, color="series1")
    g.curve(lambda t: -t * math.log(2) / RN220_HALF / L10, 0, 2 * L10 * RN220_HALF / math.log(2),
            color="series2", dash="dashed")
    for t, i in zip(TH_T, TH_I, strict=True):
        g.point(t, math.log10(i), color="ink", r=1.8)
    c.text(g(150, -0.55), f"fit, $t_{{1/2}} = {TH_HALF:.1f}$ s", pos="right", color="series1")
    c.text(g(225, -1.62), f"{RN220_HALF:.1f} s, NUBASE2020", pos="left", color="series2")
    c.text(g(400, 0) + (-0.05, 0.1), "(a)", pos="below left")
    h = ph.Frame(c, (0, 400), (-0.3, 0.3), box=(4.7, 0, 7.9, 2.8))
    h.axes("t", r"\ln I - \ln I_\mathrm{fit}", "s", "", xticks=[0, 100, 200, 300, 400],
           yticks=[-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3], xat=-0.3)
    c.segment(h(0, 0), h(400, 0), color="muted", width=style.CTRL)
    for t, r in zip(TH_T, TH_RES, strict=True):
        h.point(t, r, color="ink", r=1.8)
    c.text(h(400, 0.3) + (-0.05, 0.1), "(b)", pos="below left")
