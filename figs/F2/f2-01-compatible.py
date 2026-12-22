"""F2, Chapter 1, fig:msr-compatible. Two results and their difference, compatible in (a) and not in (b).

In each panel the results are x_1 = 0 and x_2 = 4, so the difference is d = 4. The standard uncertainty of the
difference of two independent results is u(d) = sqrt(u_1^2 + u_2^2). (a) u = 2.5 each: u(d) = 3.54 and d/u(d) = 1.13,
and the bar d +- 2u(d) covers zero. (b) u = 1 each: u(d) = 1.41 and d/u(d) = 2.83, and the bar does not cover zero.
The numbers are asserted to the digits of the caption. Both panels use one scale, from -4 to 12.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X1, X2 = 0.0, 4.0
CASES = {"a": 2.5, "b": 1.0}
UD = {k: math.hypot(u, u) for k, u in CASES.items()}
assert round(UD["a"], 2) == 3.54 and round((X2 - X1) / UD["a"], 2) == 1.13
assert round(UD["b"], 2) == 1.41 and round((X2 - X1) / UD["b"], 2) == 2.83
assert (X2 - X1) - 2 * UD["a"] < 0 < (X2 - X1) - 2 * UD["b"]

V0, V1, K = -4.0, 12.0, 0.15        # the scale: -4 to 12, 0.15 in per unit

ALT = ("Two panels at one scale from -4 to 12. In each, the upper line has two results as dots with bars of one "
       "standard uncertainty, at 0 and at 4, and the lower line has their difference, 4, as a dot with a bar of two "
       "standard uncertainties of the difference; a dashed vertical line marks zero. (a) Each result has the "
       "uncertainty 2.5; the difference has the uncertainty 3.54, its bar runs from -3.07 to 11.07 and covers zero, "
       "and the difference is 1.13 times its uncertainty. (b) Each result has the uncertainty 1; the difference has "
       "the uncertainty 1.41, its bar runs from 1.17 to 6.83 and does not reach zero, and the difference is 2.83 "
       "times its uncertainty.")


def X(v):
    return (v - V0) * K


def panel(c, key):
    u, ud = CASES[key], UD[key]
    d = X2 - X1
    yu, yd = 1.2, 0.5
    c.segment((X(0), -0.05), (X(0), 1.6), color="muted", width=style.CTRL, dash="dashed")
    for t in range(-4, 13, 4):
        c.tick((X(t), 0), (0, 1))
        c.label((X(t), 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.path([(X(V0), 0), (X(V1) + 0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((X(V1) + 0.12, 0), "x", pos="right", gap=3)
    ph.errorbars(c, [X(X1)], [yu + 0.13], xerr=u * K)
    ph.errorbars(c, [X(X2)], [yu - 0.13], xerr=u * K)
    c.label((X(X1 - u), yu + 0.13), "x_1", pos="left", gap=3)
    c.label((X(X2 + u), yu - 0.13), "x_2", pos="right", gap=3)
    ph.errorbars(c, [X(d)], [yd], xerr=2 * ud * K)
    c.label((X(d), yd), "d", pos="above", gap=3)
    c.label((X(d), yd - 0.04), f"u(d) = {ud:.2f},\\ d/u(d) = {d / ud:.2f}", pos="below", gap=4, halo=True)


@figure("f2-01-compatible", size=(FULL, 1.9), panels=2, alt=ALT)
def compatible(a, b):
    panel(a, "a")
    a.caption = "compatible"
    panel(b, "b")
    b.caption = "not compatible"
