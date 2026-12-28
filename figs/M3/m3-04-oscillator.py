"""M3, Chapter 4, fig:noe-oscillator. The puck of @ex:noe-puck: 0.10 kg tied to a pin, started at (0.20 m, 0) with
the velocity (0.30 m/s, 0.60 m/s), computed for 5 s. (a) A spring of 4.0 N/m in every direction: one ellipse, of
semi-axes 0.207 m and 0.092 m, tilted by 7.6 degrees. (b) A spring of 8.0 N/m along y: the path never closes."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

M, KX = 0.10, 4.0
X0, V0 = np.array([0.20, 0.0]), np.array([0.30, 0.60])
T = np.linspace(0.0, 5.0, 2500)


def path(ky):
    wx, wy = math.sqrt(KX / M), math.sqrt(ky / M)
    return np.stack([X0[0] * np.cos(wx * T) + V0[0] / wx * np.sin(wx * T),
                     X0[1] * np.cos(wy * T) + V0[1] / wy * np.sin(wy * T)], axis=1)


A, B = path(KX), path(2 * KX)
AXX = 0.5 * M * V0[0] ** 2 + 0.5 * KX * X0[0] ** 2
AYY = 0.5 * M * V0[1] ** 2
AXY = 0.5 * M * V0[0] * V0[1]
BETA = 0.5 * math.atan2(2 * AXY, AXX - AYY)
R = np.hypot(A[:, 0], A[:, 1])
assert abs(math.degrees(BETA) - 7.57) < 0.01
assert abs(R.max() - 0.207) < 0.001 and abs(R.min() - 0.0917) < 0.001
U = np.array([math.cos(BETA), math.sin(BETA)])
ALT = ("Two views of an air table from above, with a pin at the centre. (a) A single ellipse round the pin, slightly "
       "tilted, with a dashed line along its long axis at 7.6 degrees from the x axis; the puck has gone round it "
       "five times on the same curve. (b) With a stiffer spring along y the path winds round and round without "
       "closing and fills much of a rectangle.")


def table(a):
    a.segment((-0.27, 0), (0.27, 0), color="muted", width=style.CONSTR, dash="dotted")
    a.segment((0, -0.27), (0, 0.27), color="muted", width=style.CONSTR, dash="dotted")
    a.label((0.27, 0), "x", pos="right", gap=2)
    a.label((0, 0.27), "y", pos="above", gap=2)


@figure("m3-04-oscillator", size=(FULL, 2.6), panels=2, alt=ALT)
def oscillator(a, b):
    table(a)
    a.segment(-0.26 * U, 0.26 * U, color="series2", width=style.CTRL, dash="dashed")
    a.path(A[::5], color="series1", width=style.VECTOR)
    a.point(X0, color="series1", r=2.0)
    a.arrow(X0, X0 + 0.12 * V0, color="series1")
    a.circle((0, 0), 0.008, color="ink", width=style.CTRL, fill="white")
    a.arc((0, 0), 0.15, 0, math.degrees(BETA), color="series2", width=style.CTRL)
    a.label(0.15 * np.array([math.cos(BETA / 2), math.sin(BETA / 2)]), r"\beta", pos="right", gap=2, color="series2")
    a.caption = "the same pull in every direction"
    table(b)
    b.path(B[::2], color="series1", width=style.CTRL)
    b.point(X0, color="series1", r=2.0)
    b.circle((0, 0), 0.008, color="ink", width=style.CTRL, fill="white")
    b.caption = "twice as stiff along y"
