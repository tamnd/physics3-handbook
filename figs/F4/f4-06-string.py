"""F4, Chapter 6, fig:pde-string. The pulls on a piece of a stretched string.

A string u = 0.9 sin(pi x / 5) on 0 <= x <= 5 (muted; the slopes drawn large to be seen), with the piece between
x = 1.8 and x + dx = 3.4 (accent). At each end an arrow of the same length 1.1 along the string, outwards: the
tension F_T. The slopes there are 0.2408 and -0.3030 (asserted), so both pulls tip down, and their sideways parts
-F_T sin(theta1) and F_T sin(theta2) add to a pull towards the axis (asserted negative). Dotted level lines at the two
ends show the angles. The axis below with the marks x and x + dx.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

A, LEN, X1, X2, F = 0.9, 5.0, 1.8, 3.4, 1.1
X = np.linspace(0, LEN, 201)
XP = np.linspace(X1, X2, 81)


def u(x):
    return A * np.sin(math.pi * np.asarray(x, float) / LEN)


def du(x):
    return A * math.pi / LEN * math.cos(math.pi * x / LEN)


S1, S2 = du(X1), du(X2)
assert round(S1, 4) == 0.2408 and round(S2, 4) == -0.3030
SIDE = -F * S1 / math.hypot(1, S1) + F * S2 / math.hypot(1, S2)
assert SIDE < 0

ALT = ("An arch of string over a horizontal axis. A piece of it near the top, between the marks x and x plus delta x "
       "on the axis, is highlighted. At its left end an arrow labelled F T points along the string to the left and "
       "a little down; at its right end an equal arrow points along the string to the right and more steeply down. "
       "Dotted level lines at the two ends show the two angles.")


@figure("f4-06-string", size=(WIDE, 1.75), alt=ALT)
def string(c):
    c.view(-0.4, 5.4, -0.45, 1.25)
    c.path([(-0.2, 0.0), (5.3, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path(np.stack([X, u(X)], 1), color="muted", width=style.CTRL)
    c.path(np.stack([XP, u(XP)], 1), color="accent", width=style.CURVE)
    for x, s, sgn in ((X1, S1, -1), (X2, S2, 1)):
        p = np.array([x, float(u(x))])
        d = sgn * np.array([1.0, s]) / math.hypot(1, s)
        c.arrow(p, p + F * d, color="ink", width=style.VECTOR)
        c.path([p, p + (sgn * 0.85, 0.0)], color="ink", width=style.CTRL, dash="dotted")
        c.path([(x, 0.0), p], color="muted", width=style.CTRL, dash="dashed")
        c.label(p + F * d, "F_\\mathrm{T}", pos="below left" if sgn < 0 else "below right", size="small", gap=2)
    c.label((X1, 0.0), "x", pos="below", size="small", gap=3)
    c.label((X2, 0.0), "x + \\Delta x", pos="below", size="small", gap=3)
    c.label((2.5, A), "u(x, t)", pos="above", size="small", gap=3)
