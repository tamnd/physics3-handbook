"""M2, Chapter 7: the shared numbers, models and drawings of the figures of Travelling waves and energy.

The colours follow the house style of the volume (docs/plan/volumes/M2.md, section 3): a wave at one time in ink, the
same wave a little later in grey; the series colours for curves that must stand apart. A figure that uses the series
colours draws nothing in the accent.

A pulse at a join of two strings is computed from the exact solution: the incident pulse p(t - x/v1) and the reflected
pulse R p(t + x/v1) on the left, and the transmitted pulse T p(t - x/v2) on the right, with R and T of
eq:trw-coefficients. The simulation sims/M2/join (#435) steps the same join on a grid and finds the same R and T to
3e-15. A layer and a gradual change are computed with the impedance that a wave sees at the start of each piece, the
usual method of a transmission line; the results are asserted against the sum of the echoes of sec:trw-matching.
Every number that the text prints is asserted at the end of this file.
"""

from __future__ import annotations

import math

import numpy as np

G = 9.81  # m/s^2, \const{g} of the book

INK, LATER = "ink", "muted"
S1, S2, S3 = "series1", "series2", "series3"


def r_coef(z1, z2):
    """The reflection coefficient of the amplitude for a wave that goes from impedance z1 into z2."""
    return (z1 - z2) / (z1 + z2)


def t_coef(z1, z2):
    """The transmission coefficient of the amplitude for a wave that goes from impedance z1 into z2."""
    return 2 * z1 / (z1 + z2)


def gauss(s, w=1.0):
    """A smooth pulse of height 1 and half-width about w."""
    s = np.asarray(s, float)
    return np.exp(-(s / w) ** 2)


def join(x, t, z1, z2, v1=1.0, v2=1.0, p=gauss, t0=0.0):
    """The string at time t for a pulse p that comes from the left and reaches the join at x = 0 at t = t0.

    Left of the join: p(t - t0 - x/v1) + R p(t - t0 + x/v1). Right of it: T p(t - t0 - x/v2). Each p is a function of a
    time, so a pulse of duration w has the width v w on each string."""
    x = np.asarray(x, float)
    s = t - t0
    left = p(s - x / v1) + r_coef(z1, z2) * p(s + x / v1)
    right = t_coef(z1, z2) * p(s - x / v2)
    return np.where(x < 0, left, right)


def z_in(z_line, z_load, phase):
    """The impedance seen at the start of a piece of string of impedance z_line and phase k d, ended by z_load."""
    t = math.tan(phase)
    return z_line * (z_load + 1j * z_line * t) / (z_line + 1j * z_load * t)


def layer_r(d_over_lam, z1, z2, z3):
    """The reflection coefficient of a harmonic wave from z1 at a layer of impedance z2 and thickness d before z3;
    d is in wavelengths of the layer."""
    return r_coef(z1, z_in(z2, z3, 2 * math.pi * d_over_lam))


def taper_r(l_over_lam, z1, z3, n=400):
    """The reflection coefficient at a gradual change from z1 to z3 over the length l, with ln Z linear in x; l is in
    wavelengths, which the model takes the same along the change (a horn of one width of the air column)."""
    z = z3
    zs = z1 * (z3 / z1) ** ((np.arange(n) + 0.5) / n)
    ph = 2 * math.pi * l_over_lam / n
    for zk in zs[::-1]:
        z = z_in(zk, z, ph)
    return r_coef(z1, z)


# ex:trw-rope-power: a rope of 0.20 kg/m at 40 N, shaken at 5.0 Hz with an amplitude of 1.0 cm.
MU_ROPE, FT_ROPE, F_ROPE, A_ROPE = 0.20, 40.0, 5.0, 0.010
V_ROPE = round(math.sqrt(FT_ROPE / MU_ROPE), 1)          # 14.1 m/s
W_ROPE = round(2 * math.pi * F_ROPE, 1)                   # 31.4 rad/s
U_ROPE = 0.5 * MU_ROPE * W_ROPE ** 2 * A_ROPE ** 2        # J/m, the mean energy per length
P_ROPE = U_ROPE * V_ROPE                                  # W

# ex:trw-guitar-z: the plain steel string of ex:weq-guitar.
MU_GUITAR, FT_GUITAR, V_GUITAR = 5.55e-4, 70.0, 355.0
Z_GUITAR = math.sqrt(FT_GUITAR * MU_GUITAR)

# ex:trw-join and sims/M2/join: 1 g/m joined to 4 g/m at 10 N.
FT_JOIN, MU1, MU2 = 10.0, 1.0e-3, 4.0e-3
Z1, Z2 = math.sqrt(FT_JOIN * MU1), math.sqrt(FT_JOIN * MU2)
V1, V2 = math.sqrt(FT_JOIN / MU1), math.sqrt(FT_JOIN / MU2)
R12, T12 = r_coef(Z1, Z2), t_coef(Z1, Z2)

# The quarter-wave layer of sec:trw-matching and sims/M2/join: 1 g/m, a layer of 9 g/m, 81 g/m, at 10 N and 500 Hz.
MU_A, MU_L, MU_B, F_LAYER = 1.0e-3, 9.0e-3, 81.0e-3, 500.0
ZA, ZL, ZB = (math.sqrt(FT_JOIN * m) for m in (MU_A, MU_L, MU_B))
V_L = math.sqrt(FT_JOIN / MU_L)
LAM_L = V_L / F_LAYER
D_QUARTER = LAM_L / 4

# ex:trw-ultrasound: sound from air into soft tissue, with and without a gel; Z/A = rho v.
RHO_AIR, V_AIR = 1.20, 343.0
RHO_TISSUE, V_TISSUE = 1060.0, 1540.0
RHO_GEL, V_GEL = 1000.0, 1480.0
ZA_AIR = RHO_AIR * V_AIR
ZA_TISSUE = RHO_TISSUE * V_TISSUE
ZA_GEL = RHO_GEL * V_GEL


def energy_in(z1, z2):
    """The fraction of the power that crosses a join from z1 into z2: (z2/z1) T^2 = 4 z1 z2/(z1 + z2)^2."""
    return 4 * z1 * z2 / (z1 + z2) ** 2


# The numbers of the text.
assert abs(V_ROPE - 14.1) < 1e-9 and abs(W_ROPE - 31.4) < 1e-9
assert abs(U_ROPE - 9.86e-3) < 0.005e-3 and abs(P_ROPE - 0.139) < 0.0005
assert abs(Z_GUITAR - 0.197) < 0.0005 and abs(MU_GUITAR * V_GUITAR - 0.197) < 0.0005
assert abs(Z1 - 0.100) < 1e-12 and abs(Z2 - 0.200) < 1e-12 and abs(V1 - 100) < 1e-9 and abs(V2 - 50) < 1e-9
assert abs(R12 + 1 / 3) < 1e-12 and abs(T12 - 2 / 3) < 1e-12
assert abs(R12 ** 2 - 0.111111) < 1e-6 and abs(Z2 / Z1 * T12 ** 2 - 0.888889) < 1e-6
assert abs(r_coef(1, 0.1) - 0.8182) < 1e-4 and abs(t_coef(1, 0.1) - 1.8182) < 1e-4    # sims/M2/join ratios.csv
assert abs(r_coef(1, 10) + 0.8182) < 1e-4 and abs(t_coef(1, 10) - 0.1818) < 1e-4
assert abs(ZL - math.sqrt(ZA * ZB)) < 1e-12 and abs(ZL - 0.300) < 1e-12 and abs(ZB - 0.900) < 1e-12
assert abs(LAM_L - 0.0667) < 0.00005 and abs(D_QUARTER - 0.0167) < 0.00005
assert abs(abs(layer_r(0.0, ZA, ZL, ZB)) - 0.8) < 1e-12 and abs(layer_r(0.25, ZA, ZL, ZB)) < 1e-12
assert abs(abs(layer_r(0.5, ZA, ZL, ZB)) - 0.8) < 1e-12
_r = r_coef(ZA, ZL)                                                    # the sum of the echoes of the layer
assert abs(_r + 0.5) < 1e-12 and abs(_r - (-(1 - _r ** 2) * _r / (1 - _r ** 2)) - 2 * _r) < 1e-12
assert abs(abs(taper_r(0.0, 1, 9)) - 0.8) < 1e-9 and abs(taper_r(1.0, 1, 9)) < 0.02
assert abs(ZA_AIR - 412) < 0.5 and abs(ZA_TISSUE - 1.63e6) < 0.005e6 and abs(ZA_GEL - 1.48e6) < 0.005e6
assert abs(energy_in(ZA_AIR, ZA_TISSUE) - 1.01e-3) < 0.005e-3
assert abs(energy_in(ZA_GEL, ZA_TISSUE) - 0.998) < 0.0005
