"""F6, Chapter 5, fig:mcm-modes. Four chains on the damped sine of Chapter 3.

A e^{-t} cos(2 pi f t) with A and f free, on the 61 readings of @sec:nlf-traps. (a) The chi-square with the best
amplitude for each frequency, on a logarithmic axis, with triangles at the starts 1.5, 2.5, 3.5 and 4.5 Hz of the
chains. (b) The traces of f, every tenth step of 20 000: the chains from 1.5 and 2.5 Hz meet at 2.007 Hz, the chains
from 3.5 and 4.5 Hz stay at the false minima near 3.47 and 4.18 Hz. All from sims/F6/mcmc/out.
"""
import math

import numpy as np

from _f6_05 import SUMMARY, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PRO = table("ring-profile.csv")
TR = table("ring-traces.csv")
STARTS = (1.5, 2.5, 3.5, 4.5)
RING = SUMMARY["ring"]


def near(f0, w=0.15):
    """The frequency and the chi-square of the lowest point of the profile within w of f0."""
    m = np.abs(PRO["f"] - f0) < w
    i = int(np.argmin(np.where(m, PRO["chi2"], np.inf)))
    return float(PRO["f"][i]), float(PRO["chi2"][i])


# the true minimum lies between two points of the grid of 0.005 Hz: a parabola through three points finds it
_I = int(np.argmin(PRO["chi2"]))
_C = np.polyfit(PRO["f"][_I - 1:_I + 2], PRO["chi2"][_I - 1:_I + 2], 2)
_F0 = -_C[1] / (2 * _C[0])
assert abs(_F0 - 2.007) < 5e-4 and abs(np.polyval(_C, _F0) - 64.1) < 0.05
assert abs(near(3.47)[0] - 3.47) < 0.003 and abs(near(3.47)[1] - 2400) < 25
assert abs(near(4.18)[0] - 4.185) < 0.003 and abs(near(4.18)[1] - 2400) < 25
assert len(TR["step"]) == 2000 and TR["step"][-1] == 19991
assert abs(RING["start_1.5_f"] - 2.007) < 5e-4 and abs(RING["start_2.5_f"] - 2.007) < 5e-4
assert abs(RING["start_3.5_f"] - 3.47) < 0.002 and abs(RING["start_4.5_f"] - 4.18) < 0.003
assert np.all(np.abs(TR["f_1.5"][100:] - 2.007) < 0.03) and np.all(np.abs(TR["f_2.5"][100:] - 2.007) < 0.03)
# the chains from 3.5 and 4.5 Hz never cross the ridges at 3.18 and 3.80 Hz
assert np.all((TR["f_3.5"] > 3.18) & (TR["f_3.5"] < 3.80)) and np.all(TR["f_4.5"] > 3.80)

ALT = ("Two graphs. (a) The chi-square on a logarithmic axis from 30 to 4000 against the frequency from 0.5 to 6.5 "
       "hertz: a curve near 2400 with a deep, narrow dip to 64 at 2 hertz and shallow dips near 3.5 and 4.2 hertz; "
       "four triangles on the curve at 1.5, 2.5, 3.5 and 4.5 hertz. (b) Four traces of the frequency against the "
       "step from 0 to 20000: two start at 1.5 and 2.5 and join at once along a line at 2, one stays flat near "
       "3.5, one falls from 4.5 to 4.2 and stays there.")


def triangle(c, p, s=0.07):
    """A small filled triangle pointing down, with its tip at the point p of the drawing."""
    c.polygon([p, p + (-s, 1.7 * s), p + (s, 1.7 * s)], fill="accent", color="accent", width=style.GRID)


@figure("f6-05-modes", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def modes(a, b):
    lo, hi = math.log10(30), math.log10(4000)
    f = ph.Frame(a, (0.5, 6.5), (lo, hi), box=(0, 0, 2.3, 1.8))
    f.axes("f", "\\chi^2", "Hz", "", xticks=[1, 2, 3, 4, 5, 6], yticks=[2, 3], yticklabels=["100", "1000"],
           grid=False, over=0.1)
    f.curve((PRO["f"], np.log10(PRO["chi2"])), color="ink", width=style.VECTOR)
    for s in STARTS:
        triangle(a, f(s, math.log10(float(np.interp(s, PRO["f"], PRO["chi2"])))))
    a.caption = "$\\chi^2$ at the best $A$"
    g = ph.Frame(b, (0, 20000), (1.2, 4.8), box=(0, 0, 2.3, 1.8))
    g.axes("\\text{step}", "f", "", "Hz", xticks=[0, 10000, 20000], xticklabels=["0", "10\\,000", "20\\,000"],
           yticks=[2, 3, 4], grid=False, over=0.1)
    for s in STARTS:
        b.path(g.pts(TR["step"], TR[f"f_{s}"]), color="accent", width=style.GRID)
        if s > 3:
            b.text(g(20000, float(TR[f"f_{s}"][-1])), f"{s}", pos="right", size="footnotesize")
    b.text(g(20000, 2.007), "1.5, 2.5", pos="right", size="footnotesize")
    b.caption = "the traces of $f$"
