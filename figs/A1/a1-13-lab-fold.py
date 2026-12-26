"""A1, Chapter 13, fig:exo-lab-fold (lab:exo-tess-transit). The TESS light curve of HD 209458 in sector 56, folded on
the period and averaged in bins of 5 minutes, with the fit of a limb-darkened disk (solid) and the best uniform
disk (dashed); below, the residuals of the limb-darkened fit in parts in a million.

All numbers come from sims/A1/transit/out: fold.csv (t_min, flux, model, uniform, resid_ppm) and summary.json.
The time is counted in minutes from the middle of the transit.

Numbers checked below: 203 bins from -505 to 505 minutes; P = 3.524734 d (the caption: 3.52473); chi-square 199.8
for 199 degrees of freedom against 1606.4 for the uniform disk; the residuals scatter by 80 to 90 parts in a
million, within plus and minus 300; the deepest bin near 0.9838.
"""

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

TAB = s.sim_table("fold")
T, FL, MOD, UNI, RES = (np.array([r[k] for r in TAB], float) for k in ("t_min", "flux", "model", "uniform",
                                                                        "resid_ppm"))
SUM = s.summary()
assert len(T) == 203 and T[0] == -505 and T[-1] == 505
assert round(SUM["period_d"], 6) == 3.524734
assert round(SUM["chi2"], 1) == 199.8 and SUM["dof"] == 199 and round(SUM["chi2_uniform"], 1) == 1606.4
assert 80 < float(np.sqrt(np.mean(RES ** 2))) < 90 and np.abs(RES).max() < 300
assert abs(FL.min() - 0.9838) < 0.0002

ALT = ("Two graphs, one above the other, against the time from the middle of the transit, from minus 500 to 500 "
       "minutes. Top: the folded light of the star, from 0.982 to 1.002, as dots. It is flat at 1, then drops over "
       "about 25 minutes into a rounded bottom near 0.984, 3 hours long, and rises again. A solid curve, the fit of "
       "a limb-darkened disk, follows the dots; a dashed curve, the best uniform disk, has a flat bottom and steeper "
       "sides, and misses the dots near the edges of the dip. Bottom: the residuals of the solid fit, from minus "
       "300 to 300 parts in a million, scatter evenly around zero with no pattern.")


@figure("a1-13-lab-fold", size=(FULL, 3.4), aspect="auto", alt=ALT)
def lab_fold(c):
    top = ph.Frame(c, (-520.0, 520.0), (0.982, 1.002), box=(0, 2.0, 10.0, 5.2))
    top.axes("", "F", "", "", xticks=[-400, -200, 0, 200, 400], xticklabels=[""] * 5,
             yticks=[0.984, 0.988, 0.992, 0.996, 1.000], yticklabels=["0.984", "0.988", "0.992", "0.996", "1.000"],
             grid=True)
    for x, y in zip(T, FL):
        top.point(x, y, color="ink", r=1.0)
    top.curve((T, UNI), color="ink", width=style.VECTOR, dash="dashed")
    top.curve((T, MOD), color="accent", width=style.CURVE)
    bot = ph.Frame(c, (-520.0, 520.0), (-350.0, 350.0), box=(0, 0, 10.0, 1.5))
    bot.axes("t", r"\Delta F", "min", "ppm", xticks=[-400, -200, 0, 200, 400], yticks=[-300, 0, 300], grid=True)
    for x, y in zip(T, RES):
        bot.point(x, y, color="ink", r=1.0)
