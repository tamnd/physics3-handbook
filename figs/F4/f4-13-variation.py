"""F4, Chapter 13, fig:var-variation. A path, a changed path and the change, in arbitrary units.

Above: the path y = 0.5 + 0.2 x + 0.2 sin(1.3 x) from x1 = 0 to x2 = 3 (ink) and y + eps eta with eps = 0.25 and
eta = sin(pi x/3) + 0.35 sin(2 pi x/3) (accent), with eps eta marked at x = 1.0. Below: eta (ink), zero at x1 and
x2, and a narrow bump 0.8 exp(-((x - 1.9)/0.15)^2) about x0 = 1.9 (dashed), which is zero outside a short stretch.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

EPS, XM, X0 = 0.25, 1.0, 1.9

ALT = ("Above, two curves between the same two end points over x 1 and x 2: a path y of x, and the changed path y "
       "plus epsilon eta, which lies a little above it in between. A short double arrow marks the gap epsilon eta "
       "at one place. Below, the graph of the change eta of x, a hump that is zero at x 1 and at x 2. A narrow "
       "dashed bump centred on a point x 0 shows a change that is zero everywhere except near x 0.")


def y(x):
    return 0.5 + 0.2 * x + 0.2 * np.sin(1.3 * x)


def eta(x):
    return np.sin(math.pi * x / 3) + 0.35 * np.sin(2 * math.pi * x / 3)


def bump(x):
    return 0.8 * np.exp(-((x - X0) / 0.15) ** 2)


assert abs(eta(0.0)) < 1e-12 and abs(eta(3.0)) < 1e-12 and bump(X0 - 0.6) < 1e-6


@figure("f4-13-variation", size=(WIDE, 2.7), alt=ALT)
def variation(c):
    xs = np.linspace(0, 3, 200)
    up = ph.Frame(c, (-0.12, 3), (0, 1.7), box=(0, 1.85, 3.0, 3.55))
    up.axes("x", "y", xticks=(0, 3), yticks=(), xticklabels=("x_1", "x_2"), grid=False)
    up.curve((xs, y(xs)), color="ink", label="y(x)", at=0.3, pos="below right")
    up.curve((xs, y(xs) + EPS * eta(xs)), color="accent", label="y + \\varepsilon\\eta", at=0.45, pos="above left")
    up.point(0, y(0), r=2.0)
    up.point(3, y(3), r=2.0)
    c.path([up(XM, y(XM)), up(XM, y(XM) + EPS * eta(XM))], color="ink", width=style.CTRL, arrow="<->")
    c.label(up(XM, y(XM) + 0.5 * EPS * eta(XM)), "\\varepsilon\\eta", pos="right", gap=3)

    lo = ph.Frame(c, (-0.12, 3), (-0.15, 1.3), box=(0, 0, 3.0, 1.3))
    lo.axes("x", "\\eta", xticks=(0, X0, 3), yticks=(), xticklabels=("x_1", "x_0", "x_2"), grid=False, xat=0)
    lo.curve((xs, eta(xs)), color="ink")
    fine = np.linspace(X0 - 0.6, X0 + 0.6, 121)
    lo.curve((fine, bump(fine)), color="ink", width=style.VECTOR, dash="dashed")
