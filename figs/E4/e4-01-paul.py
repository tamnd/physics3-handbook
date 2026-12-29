"""E4, Chapter 1, fig:bnd-paul. The saddle of four rods, and the motion of an ion in the Paul trap.

(a) Units with r0 = 1: V = (x^2 - y^2)/2 in units of V0 (eq:bnd-saddle), equipotentials at +-0.1, +-0.25, +-0.4
and 0 inside r < 1.3 and outside the rods, four rods of radius 0.5 with centres at 1.5 on the axes (+V0/2 on x,
-V0/2 on y), and the force -grad V on a positive ion at (+-0.6, 0) (toward the axis) and (0, +-0.6) (away from it).
(b) The equation of motion d^2x/dtau^2 + 2 q cos(2 tau) x = 0 with tau = Omega t / 2 and q = 0.367 (ex:bnd-paul),
x(0) = 1, x'(0) = 0, by RK4 with 400 steps per drive period, for 16 periods (ink), and the pseudopotential motion
X0 cos(w t) with w = q Omega / (2 sqrt 2) and X0 = 1/(1 + q/2) (dashed). Asserted: the secular period from the
upward zero crossings of the exact motion is within 3 % of 2 sqrt 2 / q = 7.71 drive periods.
"""

import math

import numpy as np

from _e4_01 import keep
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

Q = 0.367
RATIO = 2 * math.sqrt(2) / Q
NPER, STEPS = 16, 400


def rhs(t, s):
    return np.array([s[1], -2 * Q * math.cos(2 * t) * s[0]])


def motion():
    h = math.pi / STEPS
    s, t = np.array([1.0, 0.0]), 0.0
    ts, xs = [0.0], [1.0]
    for _ in range(NPER * STEPS):
        k1 = rhs(t, s)
        k2 = rhs(t + h / 2, s + h / 2 * k1)
        k3 = rhs(t + h / 2, s + h / 2 * k2)
        k4 = rhs(t + h, s + h * k3)
        s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        ts.append(t / math.pi)
        xs.append(s[0])
    return np.array(ts), np.array(xs)


T, X = motion()
X0 = 1 / (1 + Q / 2)


def secular(n):
    return X0 * math.cos(2 * math.pi * n / RATIO)


# the slow swing: zero crossings of the exact motion, smoothed over the wobble by the mean over one period
MEAN = np.convolve(X, np.ones(STEPS) / STEPS, mode="same")
UP = [T[i] for i in range(STEPS, len(T) - STEPS) if MEAN[i - 1] < 0 <= MEAN[i]]
DN = [T[i] for i in range(STEPS, len(T) - STEPS) if MEAN[i - 1] > 0 >= MEAN[i]]
CROSS = sorted(UP + DN)
assert len(CROSS) >= 3
assert abs(2 * (CROSS[2] - CROSS[1]) / RATIO - 1) < 0.03

RODS = [((1.5, 0.0), "+"), ((-1.5, 0.0), "+"), ((0.0, 1.5), "-"), ((0.0, -1.5), "-")]
BOXA = (-2.1, 2.1, -2.1, 2.1)


def saddle(x, y):
    return (x * x - y * y) / 2


def between(x, y):
    return x * x + y * y < 1.3 ** 2 and all(math.hypot(x - c[0], y - c[1]) > 0.5 for c, _ in RODS)


ALT = ("(a) Four round rods seen end on, two on the horizontal axis marked plus V0 over 2 and two on the vertical "
       "axis marked minus V0 over 2. Between them the equipotentials are hyperbolas that cross at the centre. "
       "Arrows on the horizontal axis point in toward the centre; arrows on the vertical axis point out from it. "
       "(b) The position of an ion against time over 16 periods of the voltage: a slow swing from plus 1 to about "
       "minus 0.85 and back, about two swings in all, with a small fast wobble on it. A dashed smooth cosine "
       "follows the middle of the wobble.")


@figure("e4-01-paul", size=(FULL, 2.0), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def paul(a, b):
    a.view(*BOXA)
    for lev in (-0.4, -0.25, -0.1, 0.0, 0.1, 0.25, 0.4):
        for p in keep(ph.contour(saddle, BOXA, lev, n=200), between):
            a.path(p, color="muted" if lev else "light", width=style.GRID if lev else style.GRID)
    for (cx, cy), sgn in RODS:
        a.circle((cx, cy), 0.5, color="ink", width=style.CURVE,
                 fill=tint("accent" if sgn == "+" else "ink", 0.7))
        a.label((cx, cy), sgn, pos="center", size="small")
    for p, d in (((0.6, 0), (-0.35, 0)), ((-0.6, 0), (0.35, 0)), ((0, 0.6), (0, 0.35)), ((0, -0.6), (0, -0.35))):
        a.arrow(p, (p[0] + d[0], p[1] + d[1]), color="accent", width=style.CURVE)
    a.label((1.5, 0.5), "+V_0/2", pos="above", size="small")
    a.label((0.5, 1.5), "-V_0/2", pos="right", size="small")
    a.caption = "the saddle"

    f = ph.Frame(b, (0, NPER), (-1.2, 1.2), box=(0, 0, 3.2, 1.7))
    f.axes("\\Omega t/2\\pi", "x/x_0", "", "", xticks=[0, 4, 8, 12, 16], yticks=[-1, 0, 1], grid=False, xat=-1.2)
    b.segment(f(0, 0), f(NPER, 0), color="light", width=style.GRID)
    f.curve((T, X), color="ink", width=style.VECTOR)
    f.curve(secular, 0, NPER, color="accent", dash="dashed", n=400)
    b.caption = "the ion in the trap"
