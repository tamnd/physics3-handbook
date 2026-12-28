"""Q1, Chapter 12, fig:wpk-moving-packet. A free Gaussian electron packet at t = 0 and at t = t1, in units with
hbar = m = 1 and sigma0 = 1: k0 = 8, so v = 8 and omega0 = k0^2/2 = 32; t1 = 0.625, so v t1 = 5, and tau = 2 (eq:wpk-
spreading) makes the packet sqrt(1 + (t1/tau)^2) = 1.048 times wider at t1. Each row draws the exact free solution,
Re psi and the envelope +-|psi| (dashed), scaled to the peak height at t = 0. The marked crest is the one at x = 0 at
t = 0; at t1 it is found as the zero of the exact phase near v t1/2 = 2.5, and the program checks that it lies within
0.08 of 2.5 (the chirp and the slow phase of the spreading move it by about 0.04).
"""

import cmath
import math

from phb.figlib import FULL, figure, style

ALT = ("Two rows, one above the other, each showing the real part of a wave packet against the position, inside a "
       "dashed bell-shaped envelope. In the upper row, labelled t equals 0, the envelope is centred at 0 and one "
       "crest at 0 is marked with a dot. In the lower row, labelled t equals t1, the envelope is centred further "
       "right at a position marked v t1, and the marked crest is at half that distance. Vertical dotted lines at 0 "
       "and at v t1 run through both rows.")

K0, S0, TAU = 8.0, 1.0, 2.0
V = K0
T1 = 0.625
W0 = K0 * K0 / 2


def psi(x, t):
    q = 1 + 1j * t / TAU
    return q ** -0.5 * cmath.exp(-((x - V * t) ** 2) / (4 * S0 ** 2 * q) + 1j * (K0 * x - W0 * t))


def phase(x, t):
    return cmath.phase(psi(x, t))


def crest(t, x0):
    lo, hi = x0 - 0.3, x0 + 0.3          # the zero of the phase near x0, by bisection on a branch without a jump
    f = lambda x: math.sin(phase(x, t))   # noqa: E731
    xs = [lo + i * (hi - lo) / 600 for i in range(601)]
    best = min(xs, key=lambda x: abs(phase(x, t)))
    a, b = best - 0.01, best + 0.01
    for _ in range(60):
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


XC = crest(T1, V * T1 / 2)
assert abs(V * T1 - 5) < 1e-12 and abs(math.sqrt(1 + (T1 / TAU) ** 2) - 1.048) < 1e-3
assert abs(XC - 2.5) < 0.08 and math.cos(phase(XC, T1)) > 0.99
assert abs(psi(0, 0) - 1) < 1e-12

SX, SY = 0.37, 0.42                      # inches per unit of x and of psi
X0, X1 = -4.0, 9.5
ROWS = (1.15, 0.0)                       # the baselines of the rows, in inches


def row(c, t, y0, label):
    xs = [X0 + i * (X1 - X0) / 2000 for i in range(2001)]
    env = [abs(psi(x, t)) for x in xs]
    for s in (1, -1):
        c.path([(SX * x, y0 + s * SY * e) for x, e in zip(xs, env, strict=True)], color="muted", width=style.CTRL,
               dash="dashed")
    c.path([(SX * x, y0 + SY * psi(x, t).real) for x in xs], color="ink", width=style.VECTOR)
    c.path([(SX * X0, y0), (SX * X1, y0)], color="light", width=style.GRID)
    c.label((SX * X0, y0 + 0.3), label, pos="left", size="footnotesize", gap=4)


@figure("q1-12-moving-packet", size=(FULL, 2.4), alt=ALT)
def moving_packet(c):
    for x in (0.0, V * T1):
        c.path([(SX * x, ROWS[1] - 0.55), (SX * x, ROWS[0] + 0.5)], color="muted", width=style.CONSTR,
               dash="dotted")
    row(c, 0.0, ROWS[0], "t = 0")
    row(c, T1, ROWS[1], "t = t_1")
    c.point((0, ROWS[0] + SY * psi(0, 0).real), color="accent", r=2.4)
    c.point((SX * XC, ROWS[1] + SY * psi(XC, T1).real), color="accent", r=2.4)
    y = ROWS[1] - 0.62
    c.arrow((0, y), (SX * V * T1, y), color="ink", width=style.CTRL)
    c.label((SX * V * T1, y), r"vt_1", pos="right", size="footnotesize", gap=3)
    y2 = ROWS[1] - 0.48
    c.arrow((0, y2), (SX * XC, y2), color="accent", width=style.CTRL)
    c.label((SX * XC, y2), r"vt_1/2", pos="right", size="footnotesize", gap=3)
