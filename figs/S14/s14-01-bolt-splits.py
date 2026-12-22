"""S14, Chapter 1, fig:msr-bolt-splits. The position of Usain Bolt against the time from the gun, Berlin 2009.

Data: Graubner and Nixdorf 2011, Table A (BOLT_T in _s14_01.py, from data/S14/berlin-2009-100m). The first point is
the push from the blocks at the reaction time, 0.146 s. The bars of 0.02 s are smaller than the dots. The two dashed
lines are the slopes that the text computes: 5.77 m/s from 0 to 10 m and 12.27 m/s from 60 m to 80 m.
"""

from _s14_01 import BOLT_SIGMA_T, BOLT_T, BOLT_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

S1 = (BOLT_X[1] - BOLT_X[0]) / (BOLT_T[1] - BOLT_T[0])
S2 = (BOLT_X[8] - BOLT_X[6]) / (BOLT_T[8] - BOLT_T[6])
assert f"{S1:.2f}" == "5.77" and f"{S2:.2f}" == "12.27"

ALT = ("A graph of position x from 0 to 100 metres against time t from 0 to 10 seconds. Eleven points: the first is "
       "at 0 m and about 0.15 s, the last at 100 m and 9.58 s. The points curve up at the start and then lie nearly "
       "on a straight line. A dashed line joins the points at 0 m and 10 m and is marked 5.77 m/s. A second dashed "
       "line joins the points at 60 m and 80 m and is marked 12.27 m/s.")


@figure("s14-01-bolt-splits", size=(4.8, 2.6), aspect="auto", alt=ALT)
def splits(c):
    f = ph.Frame(c, (0, 10), (0, 100))
    f.axes("t", "x", "s", "m", xticks=range(0, 11, 2), yticks=range(0, 101, 20))
    c.path(f.pts(BOLT_T, BOLT_X), color="muted", width=style.CONSTR)
    for (i, j, s, pos, tm) in ((0, 1, S1, "above", 0.9), (6, 8, S2, "left", None)):
        t0, t1 = BOLT_T[i], BOLT_T[j]
        x0, x1 = BOLT_X[i], BOLT_X[j]
        k = (x1 - x0) / (t1 - t0)
        c.path([f(t0 - 0.25 * (t1 - t0), x0 - 0.25 * (x1 - x0)), f(t1 + 0.25 * (t1 - t0), x1 + 0.25 * (x1 - x0))],
               color="accent", width=style.VECTOR, dash="dashed")
        tm = (t0 + t1) / 2 if tm is None else tm
        c.label(f(tm, x0 + k * (tm - t0)), f"{s:.2f}\\,\\mathrm{{m/s}}", pos=pos, color="accent", gap=7)
    f.errorbars(BOLT_T, BOLT_X, xerr=BOLT_SIGMA_T, r=2.0)
    c.arrow(f(2.3, 3), f(0.35, 0.6), color="muted", width=style.CTRL)
    c.text(f(2.3, 3), "reaction time", pos="right")
