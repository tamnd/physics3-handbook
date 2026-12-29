"""Shared tools of E4, Chapter 2, sections 5 to 7 and the exercises: the field of a loop and arrows on lines.

ellip(k)            the complete elliptic integrals K(k) and E(k), by the arithmetic-geometric mean.
loop_flux(b)        the flux function psi(x, z) = rho A_phi of a circular loop of radius b in the plane z = 0, centred
                    on the z axis, in a plane through the axis (rho = |x|), in units of mu0 m / 4 pi with m = I pi b^2.
                    Its level curves are the lines of B, exactly; far away psi tends to sin^2(theta) / r, so the level
                    1/C is the dipole line r = C sin^2(theta). It is nan on the wire.
flux_field(psi)     the field (Bx, Bz) of a flux function psi of a field with axial symmetry, by central differences:
                    B_rho = -(1/rho) d psi/dz, B_z = (1/rho) d psi/d rho, with x = +-rho.
head(c, p, d)       a small arrow head on the polyline p (n x 2) at its point nearest to `at`, turned along d(x, z).
"""

import math

import numpy as np


def ellip(k):
    a, g = 1.0, math.sqrt(1.0 - k * k)
    c2 = [k * k]
    for _ in range(40):
        a, g, c = (a + g) / 2, math.sqrt(a * g), (a - g) / 2
        c2.append(c * c)
        if abs(c) < 1e-15:
            break
    kk = math.pi / (2 * a)
    return kk, kk * (1 - sum(2.0 ** (n - 1) * v for n, v in enumerate(c2)))


def loop_flux(b):
    def psi(x, z):
        rho = abs(x)
        if rho < 1e-12:
            return 0.0
        k2 = 4 * b * rho / ((b + rho) ** 2 + z * z)
        if k2 > 1 - 1e-10:
            return math.nan
        k = math.sqrt(k2)
        kk, ee = ellip(k)
        f = (1 - k2 / 2) * kk - ee
        return 4 * rho * math.sqrt(b / rho) * f / (math.pi * k * b * b)
    return psi


# far out the loop flux is the dipole flux sin^2(theta)/r
_t, _r = math.radians(50), 30.0
assert abs(loop_flux(0.5)(_r * math.sin(_t), _r * math.cos(_t)) * _r / math.sin(_t) ** 2 - 1) < 1e-3
assert abs(ellip(0.0)[0] - math.pi / 2) < 1e-12 and abs(ellip(0.6)[1] - 1.4180833944487) < 1e-9


def flux_field(psi, h=1e-4):
    def f(x, z):
        rho = abs(x)
        s = 1.0 if x >= 0 else -1.0
        br = -(psi(rho, z + h) - psi(rho, z - h)) / (2 * h) / rho
        bz = (psi(rho + h, z) - psi(rho - h, z)) / (2 * h) / rho
        return s * br, bz
    return f


def head(c, p, d, at, color="ink", width=0.8, size=1e-3):
    """An arrow head on the polyline p at its point nearest to `at`, along the field d(x, z) there."""
    if len(p) < 3:
        return
    i = int(np.argmin(np.hypot(p[:, 0] - at[0], p[:, 1] - at[1])))
    i = min(max(i, 1), len(p) - 2)
    ex, ez = d(p[i, 0], p[i, 1])
    e = math.hypot(ex, ez)
    v = np.array([ex, ez]) / e * size
    c.path([p[i] - v, p[i] + v], color=color, width=width, arrow="->")
