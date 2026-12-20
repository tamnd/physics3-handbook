"""E1, Chapter 10, fig:far-lab-times. Simulated readings of lab:far-magnet-pipe and their analysis, not a measurement.

The readings are the file data/E1/far-pipe-lab/extract/times.csv, made by its fetch.py from the model below. A real
run of the lab should take their place (see the doubt issue #485).

The magnet of Example far-pipe-speed (M = 5.9 g, mu = 0.80 A m^2) falls through pipes 1.00 m long with walls of
1.0 mm and a = 8.0 mm: copper, sigma = 4.9e7 S/m, and aluminium 6063, 3.2e7 S/m. The model (h.pipe_drag) gives the
terminal speeds 0.109 and 0.167 m/s, and with the start from rest (fig:far-pipe-start) the times 9.19 and 6.01 s.
Each of the ten runs per pipe gets a random error of 0.10 s, the error of the start with the pen (seed 2), and is
rounded to 0.01 s.
(a) The ten times of each pipe, their mean and the band of the mean plus or minus s/sqrt(10): copper
9.19 +- 0.04 s, aluminium 6.00 +- 0.02 s. (b) The ratio v_Al/v_Cu = t_Cu/t_Al = 1.531 +- 0.008 with its error bar,
against the prediction for 6063, sigma_Cu/sigma_Al = 1.53, and for 6061, 4.9/2.5 = 1.96. Each prediction is drawn
as a band of +-4.2 %: the walls measured with a caliper to 0.03 mm, 3 % for each pipe. With a ruler, 20 % for each
wall, the bands would be +-28 % wide and would overlap.
"""

import csv
import math
import os

import numpy as np
from _e1_10 import G, pipe_drag

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MASS, MU, A, W, LEN = 5.9e-3, 0.80, 8.0e-3, 1.0e-3, 1.00
SIG_CU, SIG_63, SIG_61 = 4.9e7, 3.2e7, 2.5e7
N, UW = 10, 0.03                                # runs, the relative error of each wall
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "E1", "far-pipe-lab", "extract")


def fall_time(sigma):
    """The time of the fall through the pipe from rest: L/v_t plus the delay tau = v_t/g of the start."""
    vt = MASS * G / pipe_drag(MU, A, W, sigma)
    return LEN / vt + vt / G


with open(os.path.join(DATA, "times.csv"), newline="") as fh:
    ROWS = list(csv.DictReader(fh))
T_CU = np.array([float(r["t_s"]) for r in ROWS if r["pipe"] == "Cu"])
T_AL = np.array([float(r["t_s"]) for r in ROWS if r["pipe"] == "Al6063"])
assert len(T_CU) == len(T_AL) == N
M_CU, M_AL = T_CU.mean(), T_AL.mean()
U_CU, U_AL = T_CU.std(ddof=1) / math.sqrt(N), T_AL.std(ddof=1) / math.sqrt(N)
RATIO = M_CU / M_AL
U_RATIO = RATIO * math.hypot(U_CU / M_CU, U_AL / M_AL)
P63, P61 = SIG_CU / SIG_63, SIG_CU / SIG_61
UP = math.hypot(UW, UW)                         # the relative error of the predicted ratio

assert f"{fall_time(SIG_CU):.2f}" == "9.19" and f"{fall_time(SIG_63):.2f}" == "6.01"
assert f"{M_CU:.2f}" == "9.19" and f"{U_CU:.2f}" == "0.04"
assert f"{M_AL:.2f}" == "6.00" and f"{U_AL:.2f}" == "0.02"
assert f"{RATIO:.3f}" == "1.531" and f"{U_RATIO:.3f}" == "0.008"
assert f"{P63:.2f}" == "1.53" and f"{P61:.2f}" == "1.96" and f"{100 * UP:.1f}" == "4.2"
assert abs(RATIO - P63) < UP * P63 and abs(RATIO - P61) > 3 * UP * P61      # it picks out the alloy
assert f"{100 * math.hypot(0.2, 0.2):.0f}" == "28"                         # with a ruler

ALT = ("Simulated readings, not a measurement. Two graphs. (a) The times of ten simulated runs for each pipe, "
       "plotted against the number of the run, from 1 to 10. "
       "The copper times scatter between about 9.0 and 9.4 seconds about a mean of 9.19, with a narrow band of plus "
       "or minus 0.04. The aluminium times scatter about a mean of 6.00 with a band of plus or minus 0.02. (b) The "
       "ratio of the speeds, 1.531 with a small error bar, lies inside the shaded band of the prediction for "
       "aluminium 6063 at 1.53 and far below the band for 6061 at 1.96.")


def strip(c, ts, mean, unc, y0, y1, box, ticks, last):
    """The times of one pipe against the run, with the mean and its band."""
    f = ph.Frame(c, (0.5, 10.5), (y0, y1), box=box)
    f.axes(r"\text{run}" if last else "", "t", "", "s", xticks=range(1, 11),
           xticklabels=None if last else [""] * 10, yticks=ticks, over=(0.25, 0.15))
    c.region([f(0.5, mean - unc), f(10.5, mean - unc), f(10.5, mean + unc), f(0.5, mean + unc)], color="accent")
    c.segment(f(0.5, mean), f(10.5, mean), color="accent", width=style.CTRL)
    for i, t in enumerate(ts):
        f.point(i + 1, t, color="ink")
    return f


@figure("e1-10-lab-times", size=(FULL, 2.8), panels=2, ratios=(2.2, 1), share=False, alt=ALT)
def lab_times(a, b):
    f = strip(a, T_CU, M_CU, U_CU, 8.9, 9.5, (0, 1.85, 4.0, 3.0), [9.0, 9.2, 9.4], False)
    a.text(f(10.5, 9.45), "copper", pos="left", size="small")
    g = strip(a, T_AL, M_AL, U_AL, 5.7, 6.3, (0, 0, 4.0, 1.15), [5.8, 6.0, 6.2], True)
    a.text(g(10.5, 6.25), "Al 6063", pos="left", size="small")
    a.caption = "times"

    h = ph.Frame(b, (0, 2), (1.3, 2.2), box=(0, 0, 1.4, 3.0))
    h.axes("", r"v_\text{Al}/v_\text{Cu}", xticks=[], yticks=[1.4, 1.6, 1.8, 2.0, 2.2], over=(0.1, 0.15))
    for p, name in ((P63, "6063"), (P61, "6061")):
        b.region([h(0, p * (1 - UP)), h(2, p * (1 - UP)), h(2, p * (1 + UP)), h(0, p * (1 + UP))], color="muted")
        b.segment(h(0, p), h(2, p), color="muted", width=style.CTRL, dash="dashed")
        b.text(h(2, p), name, pos="right", gap=2, size="small")
    h.errorbars([1.0], [RATIO], yerr=[U_RATIO], color="accent")
    b.caption = "ratio"
