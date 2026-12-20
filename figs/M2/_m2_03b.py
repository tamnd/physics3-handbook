"""M2, Chapter 3, part 2: the shared numbers of the figures of Sections 3.6 and 3.7.

The glass lab (lab:rsn-glass-resonance) uses the simulated readings of data/M2/rsn-glass-resonance/extract/, made by
its fetch.py from a model (f0 = 810.0 Hz, Q = 900); they are not a measurement. The fits here are those of the text:
a Lorentzian on a floor fitted to the power a^2 of the sweep (each point with the error 0.03 a^2), and a straight line
fitted to ln a of the ring-down for t <= 1.00 s (each point with the error 0.02).

The tuned mass damper is a structure (mass 1, natural frequency 1, quality factor QS) with a damper of mass ratio r on
a spring and a dashpot; the response is the exact solution of the two linear equations. The walkers on the
Millennium Bridge add the negative damping N b_w / 2 to a mode of modal mass M [@dallard2001].
"""

from __future__ import annotations

import math
import os

import numpy as np

from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M2", "rsn-glass-resonance", "extract")
MB = os.path.join(HERE, "..", "..", "data", "M2", "millennium-bridge", "extract")

SWEEP = ph.read_table(os.path.join(DATA, "sweep.csv"))
RING = ph.read_table(os.path.join(DATA, "ring.csv"))
SECOND = ph.read_table(os.path.join(DATA, "second.csv"))
F_HZ, A_SW = SWEEP["f_hz"], SWEEP["amplitude"]
T_S, A_RING = RING["t_s"], RING["amplitude"]


def lorentz_floor(p, f):
    """P0 h^2 / ((f - fc)^2 + h^2) + Pb: the power of the sweep, with the half width h."""
    p0, fc, h, pb = p
    return p0 * h * h / ((f - fc) ** 2 + h * h) + pb


def fit_sweep():
    """The weighted least-squares fit (Gauss-Newton) of the power a^2 with the error 0.03 a^2."""
    pw = A_SW**2
    w = 1 / (0.03 * pw) ** 2
    p = np.array([1.0, 810.0, 0.45, 0.04])
    for _ in range(60):
        m = lorentz_floor(p, F_HZ)
        jac = np.zeros((len(F_HZ), 4))
        for k in range(4):
            q = p.copy()
            q[k] += 1e-6
            jac[:, k] = (lorentz_floor(q, F_HZ) - m) / 1e-6
        a = jac.T @ (jac * w[:, None])
        p = p + np.linalg.solve(a, jac.T @ ((pw - m) * w))
    err = np.sqrt(np.diag(np.linalg.inv(a)))
    return p, err


P_SW, E_SW = fit_sweep()
FC, DF = P_SW[1], 2 * P_SW[2]                     # Hz: 810.001 and 0.895
Q_SW = FC / DF                                     # 905
MASK = T_S <= 1.0001
FIT_RING = ph.linear_fit(T_S[MASK], np.log(A_RING[MASK]), 0.02 * np.ones(int(MASK.sum())))
Q_RING = math.pi * FC / -FIT_RING.slope            # 905
assert abs(FC - 810.001) < 0.002 and abs(DF - 0.895) < 0.002 and round(Q_SW) == 905
assert abs(FIT_RING.slope + 2.812) < 0.002 and round(Q_RING) == 905


def tmd(u, r: float, qs: float, fd: float, zd: float):
    """The amplitude of the structure, in units of F0/K, at u = omega/omega0, with a damper of mass ratio r tuned to
    fd omega0 with the damping ratio zd (zd = 0: no dashpot). With r = 0 it is the plain oscillator."""
    u = np.asarray(u, float)
    kd, bd = r * fd * fd, 2 * zd * r * fd
    z11 = 1 - u * u + 1j * u / qs + kd + 1j * u * bd
    z12 = -(kd + 1j * u * bd)
    if r == 0:
        return np.abs(1 / z11)
    z22 = kd + 1j * u * bd - r * u * u
    return np.abs(z22 / (z11 * z22 - z12 * z12))


def den_hartog(r: float) -> tuple[float, float]:
    """The tuning and the damping ratio of the damper that make the two peaks equal and flat [@denhartog1956]."""
    return 1 / (1 + r), math.sqrt(3 * r / (8 * (1 + r) ** 3))


B_W = 300.0                                        # N s/m, the walking force coefficient of one walker
C_MB = 0.007                                       # the damping ratio of the lateral modes, 0.6 to 0.8 %


def n_limit(f: float, m: float, c: float = C_MB) -> float:
    """The limiting number of walkers 8 pi c f M / b_w = 2 M gamma / b_w."""
    return 8 * math.pi * c * f * m / B_W


assert round(n_limit(1.03, 113e3)) == 68 and round(n_limit(0.48, 128e3)) == 36
