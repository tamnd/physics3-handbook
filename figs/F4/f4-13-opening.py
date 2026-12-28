"""F4, Chapter 13, fig:var-opening. Two marbles race from a shelf to a point 1.0 m lower and 2.0 m along.

Drawn to scale in metres, with the depth y downward (drawn at -y). The straight ramp (ink) and the cycloid through
the end (accent), phi = 3.508, R = 0.5172 m, which dips 2R - 1.0 = 3.4 cm below the end at x = pi R = 1.62 m.
Solid marbles roll, so their speed is sqrt(2 g y / K) with K = 7/5 (_f4_13). The marbles are drawn at 0.3, 0.6
and 0.9 s, at the points found by adding up ds/v along each track, and joined by thin dashed lines:
  0.3 s  ramp x = 0.126, curve (0.109, 0.285);  0.6 s  ramp 0.504, curve (0.727, 0.825);
  0.9 s  ramp 1.135, curve (1.801, 1.027).
The marble on the curve arrives at 0.953 s, the one on the ramp at 1.195 s.
"""

import math

import numpy as np
from _f4_13 import H, K_ROLL, PHI, R, X, at_time, cycloid, dense_cycloid, dense_ramp, walk

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TIMES = (0.3, 0.6, 0.9)
BALL = 0.04
FLOOR = -1.28

ALT = ("A shelf on a wall at the left, and a low block on the floor at the right, 2.0 metres along and 1.0 metre "
       "lower. Two tracks join them: a straight ramp, and a curve that starts straight down, runs below the ramp, "
       "dips 3.4 centimetres below the end and rises to it. Two marbles are drawn at 0.3, 0.6 and 0.9 seconds, the "
       "pairs joined by dashed lines. The marble on the curve falls behind at first in distance along, then is "
       "far ahead: it arrives at 0.95 seconds, the one on the ramp at 1.19 seconds.")

xr, yr = dense_ramp()
xc, yc = dense_cycloid()
tr_, tc = walk(xr, yr, K_ROLL), walk(xc, yc, K_ROLL)
T_RAMP_ROLL, T_CYC_ROLL = tr_[-1], tc[-1]
assert round(T_RAMP_ROLL, 2) == 1.19 and round(T_CYC_ROLL, 2) == 0.95
assert round(2 * R - H, 3) == 0.034


def on_ramp(t):
    p = at_time(t, tr_, xr, yr)
    return np.array([p[0], -p[1]]) + BALL * np.array([1.0, 2.0]) / math.sqrt(5)


def on_curve(t):
    p = at_time(t, tc, xc, yc)
    phi = math.acos(1 - p[1] / R)
    if p[0] > math.pi * R:
        phi = 2 * math.pi - phi
    n = np.array([math.sin(phi), 1 - math.cos(phi)])
    return np.array([p[0], -p[1]]) + BALL * n / np.linalg.norm(n)


@figure("f4-13-opening", size=(FULL, 2.5), alt=ALT)
def opening(c):
    ph.wall(c, -0.45, FLOOR, 0.12, side="left")
    c.path([(-0.45, 0), (0, 0), (0, -0.05), (-0.45, -0.05)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.8))
    ph.ground(c, -0.45, X + 0.45, FLOOR)
    c.path([(X, -H), (X + 0.3, -H), (X + 0.3, FLOOR), (X, FLOOR)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.8))
    c.path([(0, 0), (X, -H)], color="ink", width=style.CURVE)
    px, py = cycloid(np.linspace(0, PHI, 300), R)
    c.path(np.stack([px, -py], axis=1), color="accent", width=style.CURVE)
    for t in TIMES:
        p, q = on_ramp(t), on_curve(t)
        c.path([p, q], color="muted", width=style.CONSTR, dash="dashed")
        ph.ball(c, p, BALL, fill="ink", k=0.55)
        ph.ball(c, q, BALL, color="accent", fill="accent", k=0.55)
        c.label(p + np.array([0.02, 0.04]), f"{t:.1f}\\,\\mathrm{{s}}", pos=63, gap=3)
    c.text((1.62, -0.81 + 0.05), f"arrives at {T_RAMP_ROLL:.2f} s", pos=63)
    c.text((1.0, -0.96 - 0.03), f"arrives at {T_CYC_ROLL:.2f} s", pos="below", color="accent")
    ph.dimension(c, (0, 0), (X, 0), "2.0\\,\\mathrm{m}", offset=0.42)
    ph.dimension(c, (X, 0), (X, -H), "1.0\\,\\mathrm{m}", offset=0.5)
