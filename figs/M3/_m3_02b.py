"""M3, Chapter 2, part 2: the shared runs of the figures of sections 05 to 07 of The Lagrangian.

`friction_run` integrates the ideal rulers of @eq:lag-rulers with the friction of the bolt of @ex:lag-bolt-friction,
F = (1/2) c (w_1 - w_2)^2, given as gamma = c/(m l^2). The lab model of @sec:lag-double-pendulum-lab has rulers of
length l = 0.300 m whose holes are d = 0.280 m apart, a joint of mass m_j at the lower hole of the upper ruler, and
the same friction; its Lagrangian is the one displayed in that section. Its runs are computed, not measured: the
"readings" of the lab are this model with the friction that gives the fast mode Gamma_2 = 0.5 per second.
"""

from __future__ import annotations

import math

import numpy as np

import _m3_02 as k

G = k.G
L, D = 0.300, 0.280          # m, the length of a lab ruler and the distance between its holes
MASS, MJ = 0.026, 0.013      # kg, a ruler and the joint (bolt, lock nuts, spacer, shims and bearing)
FPS = 240                    # frames a second of the slow-motion video


def rk4(rhs, y, tmax, h, every):
    """Runs y' = rhs(y) from y up to tmax with the classical Runge-Kutta method. Gives back the times and the
    states, one row for each `every` steps of h."""
    ts, ys = [0.0], [y.copy()]
    n = int(round(tmax / h))
    for i in range(1, n + 1):
        k1 = rhs(y)
        k2 = rhs(y + 0.5 * h * k1)
        k3 = rhs(y + 0.5 * h * k2)
        k4 = rhs(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if i % every == 0:
            ts.append(i * h)
            ys.append(y.copy())
    return np.array(ts), np.array(ys)


def friction_run(t1, t2, tmax, gamma, h=2e-4, every=10, kk=G / k.L):
    """The ideal rulers of 0.30 m from rest at t1 and t2 (radians) with the bolt friction gamma = c/(m l^2)."""
    def rhs(y):
        a1, a2, w1, w2 = y
        d = a1 - a2
        c, s = math.cos(d), math.sin(d)
        f = 6 * gamma * (w1 - w2)
        r1 = -3 * s * w2 * w2 - 9 * kk * math.sin(a1) - f
        r2 = 3 * s * w1 * w1 - 3 * kk * math.sin(a2) + f
        det = 16 - 9 * c * c
        return np.array([w1, w2, (2 * r1 - 3 * c * r2) / det, (8 * r2 - 3 * c * r1) / det])
    return rk4(rhs, np.array([t1, t2, 0.0, 0.0]), tmax, h, every)


def lab_matrices(m=MASS, mj=MJ, l=L, d=D):
    """The mass matrix and the stiffness matrix of the lab model for small swings (SI units)."""
    i1 = m * l * l / 12 + m * d * d / 4 + (m + mj) * d * d
    i2 = m * l * l / 12 + m * d * d / 4
    mm = np.array([[i1, m * d * d / 2], [m * d * d / 2, i2]])
    kk = np.diag([G * (1.5 * m + mj) * d, G * m * d / 2])
    return mm, kk


def lab_modes(m=MASS, mj=MJ, l=L, d=D):
    """The two angular frequencies of the lab model and the shapes theta_2/theta_1, slow mode first."""
    mm, kk = lab_matrices(m, mj, l, d)
    w2, v = np.linalg.eig(np.linalg.solve(mm, kk))
    i = np.argsort(w2.real)
    return np.sqrt(w2.real[i]), (v[1] / v[0]).real[i]


def lab_friction(gamma2=0.5):
    """The friction constant c (N m s) of the bolt that makes the fast mode of the lab model lose its energy at
    gamma2 per second, by the formula of @ex:lag-bolt-friction with the lab matrices."""
    mm, _ = lab_matrices()
    _, s = lab_modes()
    a = np.array([1.0, s[1]])
    return gamma2 * (a @ mm @ a) / (a[0] - a[1]) ** 2


def lab_run(t1, t2, tmax, c=None, h=2e-4, every=1):
    """The lab model from rest at t1 and t2 (radians), with the bolt friction c (default lab_friction())."""
    c = lab_friction() if c is None else c
    mm, kk = lab_matrices()
    i1, i2, x = mm[0, 0], mm[1, 1], mm[0, 1]

    def rhs(y):
        a1, a2, w1, w2 = y
        cd, sd = math.cos(a1 - a2), math.sin(a1 - a2)
        f1 = -x * sd * w2 * w2 - kk[0, 0] * math.sin(a1) - c * (w1 - w2)
        f2 = x * sd * w1 * w1 - kk[1, 1] * math.sin(a2) + c * (w1 - w2)
        det = i1 * i2 - x * x * cd * cd
        return np.array([w1, w2, (i2 * f1 - x * cd * f2) / det, (i1 * f2 - x * cd * f1) / det])
    return rk4(rhs, np.array([t1, t2, 0.0, 0.0]), tmax, h, every)


_W, _S = lab_modes()
assert abs(2 * math.pi / _W[0] - 1.2197) < 5e-4 and abs(2 * math.pi / _W[1] - 0.5754) < 5e-4
assert abs(_S[0] - 1.590) < 0.002 and abs(_S[1] + 2.516) < 0.002
