"""M3, Chapter 4, fig:noe-family. The puck of @ex:noe-puck: 0.10 kg on an air table, tied to a pin by springs, started
at (0.20 m, 0) with the velocity (0.30 m/s, 0.60 m/s), computed for 1 s. (a) Springs of 4.0 N/m in every direction:
the path (grey) and the path from the start turned by 40 degrees (ink) are the same ellipse, turned. (b) A spring of
8.0 N/m along y: the path (grey), the turned copy of it (dashed), and the path from the turned start (ink), which
differs. The moving figure is interactive/noe-symmetry."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, KX = 0.10, 4.0
X0, V0 = np.array([0.20, 0.0]), np.array([0.30, 0.60])
TURN = math.radians(40.0)
T = np.linspace(0.0, 1.0, 400)


def rot(v, a):
    c, s = math.cos(a), math.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def path(x0, v0, ky):
    wx, wy = math.sqrt(KX / M), math.sqrt(ky / M)
    x = x0[0] * np.cos(wx * T) + v0[0] / wx * np.sin(wx * T)
    y = x0[1] * np.cos(wy * T) + v0[1] / wy * np.sin(wy * T)
    return np.stack([x, y], axis=1)


def turned(p, a):
    c, s = math.cos(a), math.sin(a)
    return np.stack([c * p[:, 0] - s * p[:, 1], s * p[:, 0] + c * p[:, 1]], axis=1)


X1, V1 = rot(X0, TURN), rot(V0, TURN)
A0, A1 = path(X0, V0, KX), path(X1, V1, KX)
B0, B1 = path(X0, V0, 2 * KX), path(X1, V1, 2 * KX)
assert np.abs(turned(A0, TURN) - A1).max() < 1e-12
assert np.abs(turned(B0, TURN) - B1).max() > 0.05
ALT = ("Two views of an air table from above, each with a pin at the centre. (a) Two equal ellipses round the pin, "
       "one grey and one black, the black one turned by 40 degrees from the grey one; a dot and an arrow mark where "
       "each starts. (b) With a stiffer spring along y, the grey path does not close; a dashed copy of it turned by "
       "40 degrees and the black path from the turned start go different ways.")


def panel(a, p0, p1, extra=None):
    a.segment((-0.27, 0), (0.27, 0), color="muted", width=style.CONSTR, dash="dotted")
    a.segment((0, -0.27), (0, 0.27), color="muted", width=style.CONSTR, dash="dotted")
    a.path(p0, color="muted", width=style.VECTOR)
    if extra is not None:
        a.path(extra, color="series2", width=style.CTRL, dash="dashed")
    a.path(p1, color="series1", width=style.VECTOR)
    for x, v, c in ((X0, V0, "muted"), (X1, V1, "series1")):
        a.point(x, color=c, r=2.0)
        a.arrow(x, x + 0.12 * v, color=c)
    a.circle((0, 0), 0.008, color="ink", width=style.CTRL, fill="white")
    a.arc((0, 0), 0.12, 0, 40, color="series2", width=style.CTRL, arrow="->")
    # The label sits inside the arc, where no path comes within 0.019 of its box in either panel.
    a.label((0.07 * math.cos(math.radians(15)), 0.07 * math.sin(math.radians(15))), r"40^\circ", pos="center",
            color="series2")
    a.label((0.27, 0), "x", pos="right", gap=2)
    a.label((0, 0.27), "y", pos="above", gap=2)


@figure("m3-04-family", size=(FULL, 2.6), panels=2, alt=ALT)
def family(a, b):
    panel(a, A0, A1)
    a.caption = "equal springs"
    panel(b, B0, B1, turned(B0, TURN))
    b.caption = "stiffer along y"
