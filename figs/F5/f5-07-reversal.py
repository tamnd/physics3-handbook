"""F5, Chapter 7, fig:ham-reversal. The pendulum from 90 degrees at rest, run to the time T and back.

The leapfrog (ink) and RK4 (accent) take n = round(T/h) steps with h and then n steps with -h, as in Example_reversal,
for T = 10^(k/10), k = 0 to 30, with h = 0.2 (solid) and h = 0.1 (dashed). Drawn is the distance of the end from (pi/2,
0) in the plane of q and p, d, against T, both on base-10 logarithmic scales. RK4 misses by 8.74e-5 at T = 10 with h =
0.2 and by 2.76e-6 with h = 0.1, a factor of 31.7, and by 0.593 and 0.0181 at T = 1000. The leapfrog stays between
1.4e-17 and 1.4e-12. Its digits are rounding: Python's sin and Go's math.Sin differ in the last bit, so they differ from
the leapfrog columns of the Go output, which are of the same size.
"""

import math

from _f5_07 import swing_leapfrog, swing_rk4

from phb.figlib import figure, style
from phb.figlib import physics as ph


def back(step, h, n):
    s = (math.pi / 2, 0.0)
    for _ in range(n):
        s = step(*s, h)
    for _ in range(n):
        s = step(*s, -h)
    return math.hypot(s[0] - math.pi / 2, s[1])


def runs(h):
    ns = sorted({int(round(10 ** (k / 10) / h)) for k in range(31)})
    ts = [math.log10(n * h) for n in ns]
    return ts, [back(swing_leapfrog, h, n) for n in ns], [back(swing_rk4, h, n) for n in ns]


RUNS = {h: runs(h) for h in (0.2, 0.1)}
_ts, _lf, _rk = RUNS[0.2]
_ts1, _lf1, _rk1 = RUNS[0.1]


def at(ts, x):
    """The index of the time nearest to 10^x."""
    return min(range(len(ts)), key=lambda i: abs(ts[i] - x))


assert f"{_rk[at(_ts, 1)]:.2e}" == "8.74e-05" and f"{_rk1[at(_ts1, 1)]:.2e}" == "2.76e-06"
assert f"{_rk[-1]:.3f}" == "0.593" and f"{_rk1[-1]:.4f}" == "0.0181"
assert 1e-17 < min(_lf + _lf1) and max(_lf + _lf1) < 2e-12

ALT = ("One panel with log axes: the time T across from 1 to 1000, and the distance d of the end from the start up "
       "from 10 to the -18 to 1. Two accent lines labelled RK4, one solid and one dashed, rise from left to right: "
       "the solid one from about 10 to the -6 at T = 1 to about 0.6 at T = 1000, the dashed one about 30 times lower "
       "at first and ending near 0.02. Two black lines labelled leapfrog, solid and dashed, wander between 10 to the "
       "-17 and 10 to the -12 across the whole width, far below the accent lines. A key: solid h = 0.2, dashed "
       "h = 0.1.")


@figure("f5-07-reversal", size=(4.2, 2.6), alt=ALT)
def reversal_fig(a):
    g = ph.Frame(a, (0, 3), (-18, 0), box=(0, 0, 3.0, 2.0))
    g.axes("T", "d", "", "", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "10^2", "10^3"],
           yticks=[-16, -12, -8, -4, 0], yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"], grid=False)
    for h, dash in ((0.2, "solid"), (0.1, "dashed")):
        ts, lf, rk = RUNS[h]
        g.curve((ts, [math.log10(d) for d in lf]), color="ink", width=style.VECTOR, dash=dash)
        g.curve((ts, [math.log10(d) for d in rk]), color="accent", width=style.CURVE, dash=dash)
    a.text(g(1.5, -15.0), "leapfrog", pos="below")
    a.text(g(_ts[at(_ts, 1.2)], math.log10(_rk[at(_ts, 1.2)])), "RK4", pos="above left", color="accent")
    a.path(g.pts([2.05, 2.3], [-5.0, -5.0]), color="ink", width=style.CONSTR)
    a.text(g(2.35, -5.0), "$h = 0.2$", pos="right")
    a.path(g.pts([2.05, 2.3], [-7.0, -7.0]), color="ink", width=style.CONSTR, dash="dashed")
    a.text(g(2.35, -7.0), "$h = 0.1$", pos="right")
