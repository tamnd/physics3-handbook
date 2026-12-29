"""F6, Chapter 5, fig:mcm-modes. Four chains on the damped sine of Chapter 3.

A e^{-t} cos(2 pi f t) with A and f free, on the 61 readings of @sec:nlf-traps. (a) The chi-square with the best
amplitude for each frequency, on a logarithmic axis, with triangles at the starts 1.5, 2.5, 3.5 and 4.5 Hz of the
chains. (b) The same from 3 to 5 Hz on a linear axis: the false minima at 3.47 and 4.185 Hz lie 11.4 and 32.0 below
the nearest ridge, at 3.18 and 3.825 Hz. (c) The traces of f, every tenth step of 20 000: the chains from 1.5 and
2.5 Hz meet at 2.007 Hz, the chains from 3.5 and 4.5 Hz stay at the false minima. All from sims/F6/mcmc/out.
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


def near(f0, w=0.15, sign=1):
    """The frequency and the chi-square of the lowest point (sign 1) or the highest (sign -1) of the profile
    within w of f0."""
    m = np.abs(PRO["f"] - f0) < w
    i = int(np.argmin(np.where(m, sign * PRO["chi2"], np.inf)))
    return float(PRO["f"][i]), float(PRO["chi2"][i])


# the true minimum lies between two points of the grid of 0.005 Hz: a parabola through three points finds it
_I = int(np.argmin(PRO["chi2"]))
_C = np.polyfit(PRO["f"][_I - 1:_I + 2], PRO["chi2"][_I - 1:_I + 2], 2)
_F0 = -_C[1] / (2 * _C[0])
assert abs(_F0 - 2.007) < 5e-4 and abs(np.polyval(_C, _F0) - 64.1) < 0.05
# the two false minima and the ridges about them
M1, M2 = near(3.47), near(4.18)
R1, R2 = near(3.2, sign=-1), near(3.8, sign=-1)
assert abs(M1[0] - 3.47) < 0.003 and abs(M1[1] - 2419.2) < 0.05
assert abs(M2[0] - 4.185) < 0.003 and abs(M2[1] - 2403.9) < 0.05
assert abs(R1[0] - 3.18) < 0.003 and abs(R1[1] - 2430.7) < 0.05
assert abs(R2[0] - 3.825) < 0.003 and abs(R2[1] - 2436.0) < 0.05
D1, D2, D3 = R1[1] - M1[1], R2[1] - M1[1], R2[1] - M2[1]
assert abs(D1 - 11.4) < 0.05 and abs(D2 - 16.8) < 0.05 and abs(D3 - 32.0) < 0.1
_Z = (PRO["f"] >= 3) & (PRO["f"] <= 5)
assert PRO["chi2"][_Z].min() > 2400 and PRO["chi2"][_Z].max() < 2440
assert len(TR["step"]) == 2000 and TR["step"][-1] == 19991
assert abs(RING["start_1.5_f"] - 2.007) < 5e-4 and abs(RING["start_2.5_f"] - 2.007) < 5e-4
assert abs(RING["start_3.5_f"] - 3.47) < 0.002 and abs(RING["start_4.5_f"] - 4.18) < 0.003
assert np.all(np.abs(TR["f_1.5"][100:] - 2.007) < 0.03) and np.all(np.abs(TR["f_2.5"][100:] - 2.007) < 0.03)
# the chains from 3.5 and 4.5 Hz never cross the ridges at 3.18 and 3.825 Hz
assert np.all((TR["f_3.5"] > R1[0]) & (TR["f_3.5"] < R2[0])) and np.all(TR["f_4.5"] > R2[0])
# the chain from 3.5 Hz climbs at most 7 of the 11.4 to the lower ridge (the profile at its farthest points)
assert np.interp([TR["f_3.5"].min(), TR["f_3.5"].max()], PRO["f"], PRO["chi2"]).max() - M1[1] < 7

ALT = ("Three graphs. (a) The chi-square on a logarithmic axis from 30 to 4000 against the frequency from 0.5 to 6.5 "
       "hertz: a curve near 2400 with a deep, narrow dip to 64 at 2 hertz and shallow dips near 3.5 and 4.2 hertz; "
       "four triangles on the curve at 1.5, 2.5, 3.5 and 4.5 hertz. (b) The same curve from 3 to 5 hertz on a linear "
       "axis from 2390 to 2445: hills at 3.18 and 3.83 hertz and two dots at the minima, 3.47 hertz, 11.4 below the "
       "lower hill beside it, and 4.19 hertz, 32.0 below the hill at 3.83; triangles at 3.5 and 4.5 hertz. (c) Four "
       "traces of the frequency against the step from 0 to 20000: two start at 1.5 and 2.5 and join at once along a "
       "line at 2, one stays flat near 3.5, one falls from 4.5 to 4.2 and stays there.")


def triangle(c, p, s=0.07):
    """A small filled triangle pointing down, with its tip at the point p of the drawing."""
    c.polygon([p, p + (-s, 1.7 * s), p + (s, 1.7 * s)], fill="accent", color="accent", width=style.GRID)


def depth(c, h, m, r, x, text):
    """A thin bar at the frequency x from the minimum m up to the height of the ridge r, a dashed line from the
    ridge to it, and the height difference below the minimum."""
    c.segment(h(r[0], r[1]), h(x, r[1]), color="muted", width=style.GRID, dash="dashed")
    c.segment(h(x, m[1]), h(x, r[1]), color="muted", width=style.CTRL)
    c.text(h(x, m[1]), text, pos="below", size="footnotesize")


@figure("f6-05-modes", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def modes(a, b, c):
    lo, hi = math.log10(30), math.log10(4000)
    f = ph.Frame(a, (0.5, 6.5), (lo, hi), box=(0, 0, 1.45, 1.3))
    f.axes("f", "\\chi^2", "Hz", "", xticks=[1, 3, 5], yticks=[2, 3], yticklabels=["100", "1000"],
           grid=False, over=0.1)
    f.curve((PRO["f"], np.log10(PRO["chi2"])), color="ink", width=style.VECTOR)
    for s in STARTS:
        triangle(a, f(s, math.log10(float(np.interp(s, PRO["f"], PRO["chi2"])))), s=0.055)
    a.caption = "$\\chi^2$ at the best $A$"
    h = ph.Frame(b, (3, 5), (2390, 2445), box=(0, 0, 1.45, 1.3))
    h.axes("f", "\\chi^2", "Hz", "", xticks=[3, 4, 5], yticks=[2400, 2420, 2440], grid=False, over=0.1)
    h.curve((PRO["f"][_Z], PRO["chi2"][_Z]), color="ink", width=style.VECTOR)
    depth(b, h, M1, R1, M1[0], f"{D1:.1f}")
    depth(b, h, M2, R2, M2[0], f"{D3:.1f}")
    for m in (M1, M2):
        h.point(m[0], m[1], color="ink")
    for s in (3.5, 4.5):
        triangle(b, h(s, float(np.interp(s, PRO["f"], PRO["chi2"]))), s=0.055)
    b.caption = "the same, 3 to 5 Hz"
    g = ph.Frame(c, (0, 20000), (1.2, 4.8), box=(0, 0, 1.45, 1.3))
    g.axes("\\text{step}", "f", "", "Hz", xticks=[0, 20000], xticklabels=["0", "20\\,000"],
           yticks=[2, 3, 4], grid=False, over=0.1)
    for s in STARTS:
        c.path(g.pts(TR["step"], TR[f"f_{s}"]), color="accent", width=style.GRID)
        if s > 3:
            c.text(g(20000, float(TR[f"f_{s}"][-1])), f"{s}", pos="right", size="footnotesize")
    c.text(g(20000, 2.007), "1.5, 2.5", pos="right", size="footnotesize")
    c.caption = "the traces of $f$"
