"""E1, Chapter 8: the simulated records of lab:bsv-coil-field and lab:bsv-coil-balance, shared by fig:bsv-lab-field and
fig:bsv-lab-balance.

Simulated records, not measurements. The coil has N = 50 turns of radius R = 4.50 cm.

The field on the axis: the current is 0.600 A, so B0 = mu0 N I/(2R) = 418.9 uT. The reader puts the mark of the
sensor at z = 0, 1, ..., 12 cm; the sensor is really at z plus a random error of 1 mm, and each reading (half the
difference of the two readings with the current reversed) has a random error of 1 uT, then is rounded to 0.1 uT. The
straight line through the origin of B against u = (1 + z^2/R^2)^(-3/2) gives the slope B0 = 417.6 uT with the
standard error 2.2 uT, and mu0 = 2 R B0/(N I) = 1.253e-6 T m/A (asserts).

The coil balance: two such coils, d = 10 mm apart, in series with 1 to 4 AA cells. The current is V/(8.3 ohm + 0.15
ohm for each cell); the multimeter reads it with a random error of 0.5 percent, rounded to 1 mA. The force is
F = eta mu0 N^2 I^2 R/d with eta = 0.9494, the exact force between two circles over the force between two straight
wires of the same length (computed here from the elliptic integrals, assert). Each reading of the scale has a random
error of 0.005 g and is rounded to 0.01 g. The line through the origin of F = (m_r - m_a) g/2 against I^2 has the
slope 13.47e-3 N/A^2 with a standard error of 0.6 percent, and mu0 = k d/(eta N^2 R) = 1.261e-6 T m/A (asserts; 1.262e-6 with eta rounded to 0.949).
"""

import math

import numpy as np
from _e1_08 import ellipke

MU0 = 1.25663706127e-6
G = 9.81
N = 50
R = 0.045
I_COIL = 0.600
D = 0.010
B0_TRUE = MU0 * N * I_COIL / (2 * R)
assert abs(B0_TRUE * 1e6 - 418.88) < 0.01


def u_of(z):
    """The shape of the field on the axis, (1 + z^2/R^2)^(-3/2), with z in metres."""
    return (1 + (np.asarray(z, float) / R) ** 2) ** -1.5


def field_run(seed=1):
    """The positions z (m) and the readings B (uT) of the simulated run of the field on the axis."""
    rng = np.random.default_rng(seed)
    z = np.arange(0, 13) * 0.01
    zt = z + rng.normal(0, 0.001, z.size)
    b = np.round((B0_TRUE * u_of(zt) + rng.normal(0, 1.0e-6, z.size)) * 1e6, 1)
    return z, b


def origin_fit(x, y):
    """The slope of the straight line through the origin that fits y against x, and its standard error."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    k = float(x @ y / (x @ x))
    res = y - k * x
    return k, math.sqrt(float(res @ res) / (x.size - 1) / float(x @ x))


ZF, BF = field_run()
B0_FIT, B0_ERR = origin_fit(u_of(ZF), BF)
MU0_FIELD = 2 * R * B0_FIT * 1e-6 / (N * I_COIL)
assert abs(B0_FIT - 417.6) < 0.05 and abs(B0_ERR - 2.2) < 0.05, (B0_FIT, B0_ERR)
assert abs(MU0_FIELD * 1e6 - 1.253) < 0.0005, MU0_FIELD


def eta(d, a=R):
    """The force between two coaxial circles of radius a at the distance d, one current each, over mu0 a/d, the force
    between two straight wires of length 2 pi a at the distance d. The force between the circles is
    F = mu0 d k ((2 - k^2) E/(1 - k^2) - 2 K)/(4 a), with k^2 = m = 4 a^2/(4 a^2 + d^2) and the complete elliptic
    integrals K(m) and E(m)."""
    m = 4 * a * a / (4 * a * a + d * d)
    k_, e_ = ellipke(m)
    f = MU0 * d * math.sqrt(m) / (4 * a) * ((2 - m) / (1 - m) * e_ - 2 * k_)
    return f / (MU0 * a / d)


ETA = eta(D)
assert abs(ETA - 0.9494) < 0.0005, ETA
assert abs(eta(0.015) - 0.9036) < 0.0005 and abs(eta(0.020) - 0.8512) < 0.0005


def balance_run(seed=1):
    """The currents (A), the readings m_a and m_r (g) and the forces (N) of the simulated coil balance."""
    rng = np.random.default_rng(seed)
    cells = np.arange(1, 5)
    i_true = 1.5 * cells / (8.3 + 0.15 * cells)
    i_read = np.round(i_true * (1 + rng.normal(0, 0.005, 4)), 3)
    f = ETA * MU0 * N**2 * i_true**2 * R / D
    m_a = np.round(-f / G * 1e3 + rng.normal(0, 0.005, 4), 2)
    m_r = np.round(f / G * 1e3 + rng.normal(0, 0.005, 4), 2)
    return i_read, m_a, m_r, (m_r - m_a) / 2 * 1e-3 * G


IB, MA, MR, FB = balance_run()
K_FIT, K_ERR = origin_fit(IB**2, FB)
MU0_BALANCE = K_FIT * D / (ETA * N**2 * R)
assert abs(K_FIT * 1e3 - 13.47) < 0.005 and abs(K_ERR / K_FIT - 0.006) < 0.001, (K_FIT, K_ERR)
assert abs(MU0_BALANCE * 1e6 - 1.262) < 0.001, MU0_BALANCE
assert list(IB) == [0.178, 0.35, 0.515, 0.67] and MA[3] == -0.62 and MR[3] == 0.62, (IB, MA, MR)
