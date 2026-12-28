"""M3, Chapter 3, fig:act-bump. The step of @der:act-euler-lagrange, drawn: the bracket f(s) = 0.5 sin(2 pi (s -
0.15)) of @eq:act-first-variation, positive near s_0 = 0.4, and the bump eta = 0.7 ((s - a)(b - s)/r^2)^2 on the span
a = 0.25 < s < b = 0.55, with r = (b - a)/2, zero elsewhere. On the span both are positive, so the integral of f eta is
positive. s = (t - t_1)/(t_2 - t_1) runs along the time axis."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

X1, X2 = 0.3, 3.9
A, B, S0 = 0.25, 0.55, 0.4
SS = np.linspace(0, 1, 401)
XS = X1 + (X2 - X1) * SS
F = 0.5 * np.sin(2 * math.pi * (SS - 0.15))
R = (B - A) / 2
ETA = np.where((SS > A) & (SS < B), 0.7 * (((SS - A) * (B - SS)) / R ** 2) ** 2, 0.0)
assert F[(SS > A) & (SS < B)].min() > 0.25 and abs(F[160] - 0.5) < 1e-9
ALT = ("Two sets of axes, one above the other, with time to the right from t 1 to t 2. Above, a wavy curve marked "
       "bracket rises above zero, peaks at t 0 and falls below zero. Below, a narrow hump eta sits under the peak and "
       "is zero everywhere else. Dashed lines mark the span of the hump in both drawings, and the area under the "
       "bracket over the span is shaded.")


def x_of(s):
    return X1 + (X2 - X1) * s


@figure("m3-03-bump", size=(0.75 * FULL, 2.6), alt=ALT)
def bump(c):
    for y0, top, bot in ((1.6, 2.35, 0.85), (0.0, 0.95, -0.1)):
        c.path([(0, y0), (4.2, y0)], color="ink", width=style.AXIS, arrow="->")
        c.path([(0, bot), (0, top)], color="ink", width=style.AXIS, arrow="->")
        c.label((4.2, y0), "t", pos="right", gap=3)
    on = (SS >= A) & (SS <= B)
    c.region([(x_of(A), 1.6)] + [(x, 1.6 + f) for x, f in zip(XS[on], F[on])] + [(x_of(B), 1.6)], color="accent")
    c.path(np.stack([XS, 1.6 + F], axis=1), color="ink", width=style.VECTOR)
    c.path(np.stack([XS, ETA], axis=1), color="accent", width=style.VECTOR)
    for s in (A, B):
        c.path([(x_of(s), 2.2), (x_of(s), -0.05)], color="muted", width=style.CONSTR, dash="dashed")
    for s, name in ((0.0, "t_1"), (S0, "t_0"), (1.0, "t_2")):
        c.tick((x_of(s), 0.0), (0, 1))
        c.label((x_of(s), 0.0), name, pos="below", gap=3)
    c.text((x_of(0.78), 1.6 - 0.5), "bracket", pos="below", gap=3)
    c.label((x_of(B), 0.45), r"\eta", pos="right", gap=3, color="accent")
