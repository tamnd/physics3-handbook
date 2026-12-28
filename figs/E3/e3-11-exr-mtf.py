"""E3, Chapter 11, fig:fop-exr-mtf (exercise exr:fop-mtf-values). The universal transfer function of a round pupil.

The curve M = (2/pi)[acos u - u sqrt(1 - u^2)] (eq:fop-mtf, mtf of _e3_11b) against u = f_x/f_c from 0 to 1, with a
light grid every 0.1 in both directions, so that a reader can read values off it; the ticks are labelled every 0.2.
No points are marked (the exercise asks for the values). Asserted: M = 1 at u = 0, 0 at u = 1, and M(0.5) = 0.391.
"""

import numpy as np

from _e3_11b import W, mtf
from phb.figlib import figure, style
from phb.figlib import physics as ph

assert abs(float(mtf(0.0)) - 1) < 1e-12 and float(mtf(1.0)) == 0.0 and round(float(mtf(0.5)), 3) == 0.391
TK = [k / 10 for k in range(11)]
BOX = (0.0, 0.0, 3.4, 2.4)

ALT = ("A graph of the contrast M against f x over f c, from 0 to 1 on both axes, with a fine grid every 0.1. "
       "The curve starts at 1 on the left and falls smoothly, almost straight in the middle, to 0 at f x over "
       "f c = 1.")


@figure("e3-11-exr-mtf", size=(W(0.75), 2.45), alt=ALT)
def exr_mtf(c):
    lab = [f"{t:.1f}" if k % 2 == 0 else "" for k, t in enumerate(TK)]
    lab[0], lab[-1] = "0", "1"
    f = ph.Frame(c, (0, 1), (0, 1), box=BOX)
    f.axes(r"f_x/f_\mathrm{c}", "M", xticks=TK, yticks=TK, xticklabels=lab, yticklabels=lab, grid=True,
           over=(0.2, 0.15))
    us = np.linspace(0, 1, 501)
    f.curve((us, mtf(us)), color="accent", width=style.CURVE)
