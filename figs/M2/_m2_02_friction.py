"""M2, Chapter 2: the motions under dry friction, linear drag and quadratic drag (Section 2.5).

Dry friction: each half swing is half a cycle of the free oscillator about the centre +x_f (moving left from x > 0)
or -x_f (moving right from x < 0), @eq:dmp-coulomb-force, so the next turning point is 2 x_f - x or -2 x_f - x. The
block stops at the first turning point with |x| <= x_f (static friction taken equal to kinetic friction).
"""

from __future__ import annotations

import math

import numpy as np
from _m2_02 import peaks, rk4


def coulomb_turns(x0: float, xf: float) -> list[float]:
    """The turning points from rest at x0 until the block stops, the start included."""
    xs = [x0]
    while abs(xs[-1]) > xf:
        x = xs[-1]
        xs.append(2 * xf - x if x > 0 else -2 * xf - x)
    return xs


def coulomb_motion(t, x0: float, xf: float, w0: float):
    """The position and the velocity at the times t: half swings of length pi/w0, then rest."""
    t = np.asarray(t, float)
    turns = coulomb_turns(x0, xf)
    half = math.pi / w0
    x, v = np.full_like(t, turns[-1]), np.zeros_like(t)
    for j, xj in enumerate(turns[:-1]):
        c = xf if xj > 0 else -xf
        m = (t >= j * half) & (t < (j + 1) * half)
        ph = w0 * (t[m] - j * half)
        x[m] = c + (xj - c) * np.cos(ph)
        v[m] = -(xj - c) * w0 * np.sin(ph)
    return x, v


def drag_motion(w0: float, x0: float, t1: float, n: int, gamma: float = 0.0, b_m: float = 0.0):
    """Linear drag gamma and quadratic drag b_m = B/m, by RK4 from rest at x0. Gives t, x, v."""
    return rk4(w0, gamma, x0, 0.0, t1, n, force=(lambda x, v: -b_m * v * abs(v)) if b_m else None)


def turning_points(t, x):
    """The times and the sizes |x| of the turning points on both sides, the start included."""
    tp, xp = peaks(t, x)
    tm, xm = peaks(t, -x)
    tt = np.concatenate([[t[0]], tp[tp > t[0] + 1e-9], tm])
    aa = np.concatenate([[abs(x[0])], xp[tp > t[0] + 1e-9], xm])
    k = np.argsort(tt)
    return tt[k], aa[k]
