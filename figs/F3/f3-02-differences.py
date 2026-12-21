"""F3, Chapter 2, fig:ser-differences. The forward and the central difference, and their errors.

(a) f = sin t with readings at t - h, t and t + h, for t = 1 and h = 0.4: the tangent at t (solid, slope cos 1 =
0.5403), the forward chord (dashed, slope 0.3599) and the central chord (accent, slope 0.5260, within 3 percent of the
tangent, so nearly parallel; asserted). (b) The errors |difference - cos 1| of the two differences for f = sin t at
t = 1, computed in double precision at 97 steps h from 1e-12 to 1, on log-log axes. For large h the forward error is
(h/2) sin 1 = 0.42 h and the central error (h^2/6) cos 1 = 0.090 h^2 (asserted at h = 1e-3 to 1 percent). The
rounding error takes over below h near 1e-5 for the central difference and 1e-8 for the forward one: the least
errors are at h between 1e-6 and 1e-4 and between 1e-9 and 1e-7 (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T, H = 1.0, 0.4
S, C = math.sin(T), math.cos(T)
FWD = (math.sin(T + H) - S) / H
CEN = (math.sin(T + H) - math.sin(T - H)) / (2 * H)
assert round(C, 4) == 0.5403 and round(FWD, 4) == 0.3599 and round(CEN, 4) == 0.5260 and abs(CEN / C - 1) < 0.03

HS = 10.0 ** np.linspace(-12, 0, 97)
EF = np.abs((np.sin(T + HS) - np.sin(T)) / HS - C)
EC = np.abs((np.sin(T + HS) - np.sin(T - HS)) / (2 * HS) - C)
assert np.all(EF > 0) and np.all(EC > 0)
k3 = int(np.argmin(np.abs(HS - 1e-3)))
assert abs(EF[k3] / (HS[k3] / 2 * S) - 1) < 0.01 and abs(EC[k3] / (HS[k3] ** 2 / 6 * C) - 1) < 0.01
assert round(S / 2, 2) == 0.42 and round(C / 6, 3) == 0.090
assert 1e-6 <= HS[np.argmin(EC)] <= 1e-4 and 1e-9 <= HS[np.argmin(EF)] <= 1e-7
LO = -14.0                                  # the bottom of the log axis, 1e-14
assert np.log10(EC.min()) > LO

ALT = ("(a) A curve that rises and bends over, with three readings marked at t minus h, t and t plus h. The tangent "
       "at the middle point is a solid straight line. The forward chord, dashed, joins the middle point to the right "
       "one and is clearly less steep than the tangent. The central chord joins the left and the right points and "
       "is nearly parallel to the tangent. (b) A log-log graph of the error against the step h from 10 to the minus "
       "12 to 1. The error of the forward difference, dashed, falls in a straight line of slope 1 as h shrinks, down "
       "to about 10 to the minus 8 near h = 10 to the minus 8, and then rises again in a jagged line. The error of "
       "the central difference falls along a steeper line of slope 2, down to about 10 to the minus 11 near h = 10 "
       "to the minus 5, and then rises again, jagged, as the rounding takes over.")


@figure("f3-02-differences", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def differences(a, b):
    f = ph.Frame(a, (0.3, 1.75), (0.35, 1.1), box=(0, 0, 4.6, 4.0))
    f.axes("t", "f", xticks=[T - H, T, T + H], xticklabels=["t - h", "t", "t + h"], yticks=[], grid=False)
    f.curve(math.sin, 0.3, 1.75, color="ink")
    for t in (T - H, T, T + H):
        a.segment(f(t, 0.35), f(t, math.sin(t)), color="muted", width=style.CONSTR, dash="dashed")
    a.segment(f(0.45, S + C * (0.45 - T)), f(1.62, S + C * (1.62 - T)), color="ink", width=style.VECTOR)
    a.segment(f(T, S), f(T + H, math.sin(T + H)), color="ink", width=style.VECTOR, dash="dashed")
    a.segment(f(T - H, math.sin(T - H)), f(T + H, math.sin(T + H)), color="accent", width=style.CURVE)
    for t in (T - H, T, T + H):
        f.point(t, math.sin(t), r=2.0)
    a.text(f(1.62, S + C * 0.62), "tangent", pos="above", gap=2)
    a.text(f(1.2, S + FWD * 0.2), "forward", pos="below right", gap=2)
    a.text(f(0.8, math.sin(T - H) + CEN * 0.2), "central", pos="below right", color="accent", gap=2)
    a.caption = "three readings"

    lx, ec, ef = np.log10(HS), np.log10(EC), np.log10(EF)
    g = ph.Frame(b, (-12, 0), (LO, 0), box=(0, 0, 5.6, 4.0))
    g.axes("h", "", xticks=[-12, -9, -6, -3, 0], yticks=[-12, -8, -4, 0],
           xticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"],
           yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"])
    b.text(g(-12, 0) + (0, 0.25), "error", pos="above", size="footnotesize")
    g.curve((lx, ef), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((lx, ec), color="accent", width=style.CURVE)
    b.label(g(-1.5, math.log10(0.42 * 10 ** -1.5)), "\\propto h", pos="above left", gap=3)
    b.label(g(-2.5, math.log10(0.09 * 10 ** -5)), "\\propto h^2", pos="below right", color="accent", gap=3)
    b.text(g(-10, -2.8), "rounding", pos="center", size="footnotesize", color="mutedtext")
    b.caption = "the errors against the step"
