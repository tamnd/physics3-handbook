"""M1, Chapter 2, fig:galileo-fit.

Galileo's distances d against sqrt(h), with the least-squares line d = A sqrt(h) through the origin (A = 47.1
punti^(1/2)) and, dashed, the line of a sphere that rolls without slipping, d = 2 sqrt((5/7) h H). The error bars are
the standard deviation of the residuals about the fit, 15 punti; Galileo recorded no uncertainty. The lower panel
shows the residuals.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import GALILEO_D, GALILEO_H, galileo_fit, galileo_rolling  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402
from phb.figlib import mpl  # noqa: E402

A, RES, SD = galileo_fit()
assert abs(A - 47.09) < 0.01 and abs(SD - 15.4) < 0.05 and float(np.max(np.abs(RES))) < 19

ALT = ("Five points of d against the square root of h lie close to a straight line through the origin, each with "
       "an error bar of 15 punti. A dashed line for a rolling sphere lies about 3 percent above them. Below, the "
       "residuals scatter about zero by less than 19 punti.")


@figure("m1-02-galileo-fit", size=(WIDE, 3.0), backend="mpl", alt=ALT)
def fit(fig):
    gs = fig.add_gridspec(2, 1, height_ratios=(3, 1.2))
    ax, rx = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
    s = np.sqrt(np.array(GALILEO_H, float))
    d = np.array(GALILEO_D, float)
    xs = np.linspace(0, 34, 50)
    ax.plot(xs, A * xs, color=mpl.accent(), lw=1.2, label="fit")
    ax.plot(xs, [galileo_rolling(x * x) for x in xs], color="#6B7280", lw=0.8, ls="--", label="rolling sphere")
    ax.errorbar(s, d, yerr=SD, fmt="o", ms=3.5, color="#1F2328", ecolor="#1F2328", elinewidth=0.6, capsize=2.5)
    ax.set_xlim(0, 34)
    ax.set_ylim(0, 1700)
    ax.set_ylabel(r"$d$ (punti)")
    ax.tick_params(labelbottom=False)
    ax.text(25.5, A * 25.5 - 170, "fit", color=mpl.accent(), fontsize=8)
    ax.text(4.0, 1000, "rolling sphere (dashed)", color="#6B7280", fontsize=8)
    rx.axhline(0, color=mpl.accent(), lw=0.8)
    rx.errorbar(s, RES, yerr=SD, fmt="o", ms=3.5, color="#1F2328", ecolor="#1F2328", elinewidth=0.6, capsize=2.5)
    rx.set_xlim(0, 34)
    rx.set_ylim(-40, 40)
    rx.set_xlabel(r"$\sqrt{h}$ (punti$^{1/2}$)")
    rx.set_ylabel("residual")
    assert math.isclose(galileo_rolling(1000), 1538.1, abs_tol=0.1)
