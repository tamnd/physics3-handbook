"""F2, Chapter 12, fig:sys-lab-amplitude. Part A of lab:sys-corrections: the period of the bag pendulum against the
square of its amplitude, simulated readings.

The five simulated periods LP_T at the amplitudes LP_TH, each the mean of five runs of 20 swings, against theta0^2.
(a) The periods with the straight line T = T0 (1 + k theta0^2) fitted by weighted least squares with effective
variances. (b) The residuals from the line in ms, each with its effective standard uncertainty, which grows with the
amplitude because u(theta0) enters through the slope.
"""

import numpy as np

from _f2_12 import LP_A, LP_B, LP_T, LP_UEFF, LP_X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RES = (LP_T - LP_A - LP_B * LP_X) * 1e3
assert np.all(np.abs(RES) + LP_UEFF * 1e3 < 1.2)
assert 1.799 < LP_T.min() and LP_T.max() < 1.829
assert [f"{t:.4f}" for t in LP_T] == ["1.7997", "1.8034", "1.8090", "1.8165", "1.8277"]
assert np.all(np.abs(RES) < 0.5) and np.all(np.abs(RES) < LP_UEFF * 1e3)
assert f"{LP_UEFF[0] * 1e3:.2f}" == "0.17" and f"{LP_UEFF[-1] * 1e3:.2f}" == "0.67"

ALT = ("Two panels against the square of the amplitude in square radians, from 0 to 0.27. (a) The period in "
       "seconds, from 1.795 to 1.830. Five dots at 0.01, 0.04, 0.09, 0.16 and 0.25 rise from 1.7997 to 1.8277 and lie "
       "on a straight line that starts near 1.7986 at zero. (b) The residuals from the line in milliseconds, from "
       "minus 1.2 to plus 1.2, five dots within 0.5 of zero with vertical bars that grow from 0.17 at the left to 0.67 at the right. A dashed line marks zero.")


def bar(c, f, x, lo, hi, color="accent"):
    p, q = f(x, lo), f(x, hi)
    c.segment(p, q, color=color, width=style.VECTOR)
    for y in (p[1], q[1]):
        c.segment((p[0] - 0.035, y), (p[0] + 0.035, y), color=color, width=style.VECTOR)


@figure("f2-12-lab-amplitude", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def amplitude(a, b):
    f = ph.Frame(a, (0, 0.27), (1.795, 1.830), box=(0, 0, 2.1, 1.9))
    f.axes(r"\theta_0^2", "T", r"\mathrm{rad^2}", r"\mathrm{s}", xticks=(0, 0.1, 0.2), yticks=(1.80, 1.81, 1.82, 1.83),
           grid=False, over=0.1)
    a.segment(f(0, LP_A), f(0.27, LP_A + LP_B * 0.27), color="accent", width=style.CURVE)
    for x, t in zip(LP_X, LP_T):
        f.point(x, t, color="accent", r=1.8)
    g = ph.Frame(b, (0, 0.27), (-1.2, 1.2), box=(0, 0, 2.1, 1.9))
    g.axes(r"\theta_0^2", r"T - T_\text{fit}", r"\mathrm{rad^2}", r"\mathrm{ms}", xticks=(0, 0.1, 0.2),
           yticks=(-1, -0.5, 0, 0.5, 1), grid=False, over=0.1)
    b.segment(g(0, 0), g(0.27, 0), color="muted", width=style.CTRL, dash="dashed")
    for x, r, u in zip(LP_X, RES, LP_UEFF * 1e3):
        bar(b, g, x, r - u, r + u)
        g.point(x, r, color="accent", r=1.8)
