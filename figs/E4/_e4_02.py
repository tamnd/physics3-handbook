"""Shared numbers and tools of E4, Chapter 2: multipoles.

M                    the moment of one disc magnet of the opening, 10 mm across and 3 mm thick, with the
                     remanence 1.3 T: m = (Br/mu0) pi (5 mm)^2 (3 mm) = 0.24375 A m^2.
one(x)               the vertical field in tesla on the table at the distance x (m) from one disc, north up: the
                     field of a dipole in its equatorial plane, (mu0/4 pi) m/x^3 (the size; it points down).
pair(x, s)           the same for the pair, north up at -s/2 and south up at +s/2, the phone at x on the line through
                     the centres: the exact sum of the two dipole fields, (mu0/4 pi) m (1/(x - s/2)^3 - 1/(x + s/2)^3).
phone(b)             a field in tesla rounded as a phone shows it, to 0.01 microtesla, in microtesla.
K                    1/(4 pi eps0) of constants.yaml (CODATA 2022).
stokes(charges)      the flux function psi(x, z) = sum q cos(theta_n) of point charges [(q, z0), ...] on the z axis, in
                     a plane through the axis; theta_n is the angle at the charge between +z and the point. Its level
                     curves are the field lines of the charges, exactly.
pot_axis(charges)    the potential sum q / r of the same charges at (x, z).
keep(lines, inside)  cut polylines to the parts where inside(x, y) is true.
mid_arrow(c, p, f)   a small arrow on the polyline p near its point closest to f(p), pointing along the field.
"""

import math

import numpy as np

MU0_4PI = 1e-7
BR, MU0 = 1.3, 1.25663706127e-6
M = BR / MU0 * math.pi * 0.005 ** 2 * 0.003
assert abs(M - 0.24375) < 1e-4
EPS0 = 8.8541878188e-12
K = 1 / (4 * math.pi * EPS0)


def one(x):
    return MU0_4PI * M / x ** 3


def pair(x, s=0.01):
    return MU0_4PI * M * (1 / (x - s / 2) ** 3 - 1 / (x + s / 2) ** 3)


def phone(b):
    return round(b * 1e6, 2)


def stokes(charges):
    def psi(x, z):
        out = 0.0
        for q, z0 in charges:
            r = math.hypot(x, z - z0)
            if r < 1e-12:
                return math.nan
            out += q * (z - z0) / r
        return out
    return psi


def pot_axis(charges):
    def v(x, z):
        out = 0.0
        for q, z0 in charges:
            r = math.hypot(x, z - z0)
            if r < 1e-12:
                return math.inf
            out += q / r
        return out
    return v


def field(charges, x, z):
    """The field (Ex, Ez) of point charges [(q, x0, z0), ...] in their plane, in units of 1/(4 pi eps0)."""
    ex = ez = 0.0
    for q, x0, z0 in charges:
        dx, dz = x - x0, z - z0
        r3 = (dx * dx + dz * dz) ** 1.5
        ex += q * dx / r3
        ez += q * dz / r3
    return ex, ez


def keep(lines, inside):
    out = []
    for p in lines:
        cur = []
        for q in p:
            if inside(q[0], q[1]):
                cur.append(q)
            elif cur:
                if len(cur) > 1:
                    out.append(np.array(cur))
                cur = []
        if len(cur) > 1:
            out.append(np.array(cur))
    return out


def mid_arrow(c, p, charges, color="ink", width=0.8, at=None):
    """An arrow head on the polyline p (an n x 2 array) at its middle, or at its point nearest to `at`, turned
    along the field of the charges [(q, x0, z0), ...] there."""
    if len(p) < 3:
        return
    if at is None:
        seg = np.cumsum(np.r_[0, np.hypot(*np.diff(p, axis=0).T)])
        i = int(np.searchsorted(seg, seg[-1] / 2))
    else:
        i = int(np.argmin(np.hypot(p[:, 0] - at[0], p[:, 1] - at[1])))
    i = min(max(i, 1), len(p) - 2)
    ex, ez = field(charges, p[i, 0], p[i, 1])
    e = math.hypot(ex, ez)
    d = np.array([ex, ez]) / e * 1e-3
    c.path([p[i] - d, p[i] + d], color=color, width=width, arrow="->")
