"""Shared numbers and tools of E4, Chapter 3: fields in matter (the figures of the iron shield, the oil lab, and the
exercises on the gap, the pipe and the spinning shell).

IRON                 the tint of soft iron, the grey of the matter of the other figures of the chapter.
OIL                  the tint of the oil of the lab, a light accent.
head(c, p, d)        a small arrow head at the point p, turned along the vector d.
shield(mu, a, b)     S of a spherical shell (eq:fim-shield): 1/S = 9 mu/[(2 mu + 1)(mu + 2) - 2 (a/b)^3 (mu - 1)^2].
shield_pipe(mu,a,b)  S of a long pipe across the field (exr:fim-shield-pipe): [(mu + 1)^2 - (a/b)^2 (mu - 1)^2]/4 mu.
Sphere, Pipe         the exact potential problem of a shell of permeability mu between the radii a and b = 1 in a
                     uniform field B0 = 1 (mu0 = 1 for the drawing), along +z (the sphere) or +y (the pipe). Both
                     solve the four conditions at r = a and r = b (the potential and mu times its normal derivative
                     continuous) for the four coefficients of the one harmonic that the field excites: l = 1,
                     Phi = -f(r) cos(theta), for the sphere, and the cos(theta) term of the plane for the pipe.
                     psi(x, y) is the flux function, the same on both sides of each surface (B_perp is continuous),
                     and B(x, y) the field; each class asserts that the coefficient of the hollow is 1/S and that B
                     is the curl of psi, by differences.
lab_readings()       the simulated readings of the oil lab, from the code of the chapter (the generator of numpy,
                     seed 31): C_L = 14 pF, C_a = 206 pF, eps_r = 2.96, an error of 1 mm in each level and of 1 pF in
                     each reading, rounded to 1 pF; it gives back (the five readings of the leads, h in mm, C in pF).
"""

import math

import numpy as np

from phb.figlib import style, tint

IRON = tint("muted", 0.72)
OIL = tint("accent", 0.8)


def head(c, p, d, size=0.04, color="ink", width=style.VECTOR):
    d = np.asarray(d, float)
    n = math.hypot(*d)
    if n == 0:
        return
    d = d / n * size
    p = np.asarray(p, float)
    c.path([p - d, p + d], color=color, width=width, arrow="->")


def shield(mu, a, b):
    return ((2 * mu + 1) * (mu + 2) - 2 * (a / b) ** 3 * (mu - 1) ** 2) / (9 * mu)


def shield_pipe(mu, a, b):
    return ((mu + 1) ** 2 - (a / b) ** 2 * (mu - 1) ** 2) / (4 * mu)


class Sphere:
    """A spherical shell, mu between r = a and r = 1, in B0 = 1 along +z. Phi = -A r cos inside,
    -(C r + D/r^2) cos in the wall, -(r - E/r^2) cos outside. psi = Bz rho^2/2 for a uniform field, and
    mu (C rho^2/2 - D rho^2/r^3) in the wall: the level curves are the lines of B."""

    def __init__(self, mu, a):
        self.mu, self.a = mu, a
        m = np.array([[1, -1, -1 / a ** 3, 0], [1, -mu, 2 * mu / a ** 3, 0],
                      [0, 1, 1.0, 1.0], [0, mu, -2 * mu, -2.0]], float)
        self.A, self.C, self.D, self.E = np.linalg.solve(m, [0, 0, 1, 1])
        assert abs(1 / self.A - shield(mu, a, 1.0)) < 1e-9 * shield(mu, a, 1.0)
        _check_curl(self, (0.37, 0.52), (0.62, 0.55), (1.3, 0.8), axial=True)

    def psi(self, x, z):
        r2 = x * x + z * z
        r = math.sqrt(r2)
        if r < self.a:
            return self.A * x * x / 2
        if r < 1.0:
            return self.mu * (self.C * x * x / 2 - self.D * x * x / r ** 3)
        return x * x / 2 + self.E * x * x / r ** 3

    def B(self, x, z):
        r = math.hypot(x, z)
        if r < self.a:
            return 0.0, self.A
        ct, rx, rz = z / r, x / r, z / r
        if r < 1.0:
            k = -self.D / r ** 3
            return self.mu * k * 3 * ct * rx, self.mu * (self.C + k * (3 * ct * rz - 1))
        k = self.E / r ** 3
        return k * 3 * ct * rx, 1 + k * (3 * ct * rz - 1)


class Pipe:
    """A long pipe, mu between r = a and r = 1, in B0 = 1 along +y, its axis along z (out of the page).
    Phi = -A r cos inside, -(C r + D/r) cos in the wall, -(r - E/r) cos outside, theta from +y. psi = B x for a
    uniform field, mu (C - D/r^2) x in the wall: B_x = -d psi/dy, B_y = d psi/dx."""

    def __init__(self, mu, a):
        self.mu, self.a = mu, a
        m = np.array([[1, -1, -1 / a ** 2, 0], [1, -mu, mu / a ** 2, 0],
                      [0, 1, 1.0, 1.0], [0, mu, -mu, -1.0]], float)
        self.A, self.C, self.D, self.E = np.linalg.solve(m, [0, 0, 1, 1])
        assert abs(1 / self.A - shield_pipe(mu, a, 1.0)) < 1e-9 * shield_pipe(mu, a, 1.0)
        _check_curl(self, (0.37, 0.52), (0.62, 0.55), (1.3, 0.8), axial=False)

    def psi(self, x, y):
        r2 = x * x + y * y
        if r2 < self.a ** 2:
            return self.A * x
        if r2 < 1.0:
            return self.mu * (self.C - self.D / r2) * x
        return (1 + self.E / r2) * x

    def B(self, x, y):
        r = math.hypot(x, y)
        if r < self.a:
            return 0.0, self.A
        ct, rx, ry = y / r, x / r, y / r
        if r < 1.0:
            k = -self.D / r ** 2
            return self.mu * k * 2 * ct * rx, self.mu * (self.C + k * (2 * ct * ry - 1))
        k = self.E / r ** 2
        return k * 2 * ct * rx, 1 + k * (2 * ct * ry - 1)


def _check_curl(shell, *pts, axial):
    """B from psi by differences, at a point of each region: B_z = (1/rho) dpsi/drho, B_rho = -(1/rho) dpsi/dz for
    the sphere (rho = x), B_y = dpsi/dx, B_x = -dpsi/dy for the pipe."""
    h = 1e-6
    for x, y in pts:
        dx = (shell.psi(x + h, y) - shell.psi(x - h, y)) / (2 * h)
        dy = (shell.psi(x, y + h) - shell.psi(x, y - h)) / (2 * h)
        k = 1 / x if axial else 1.0
        bx, by = shell.B(x, y)
        assert abs(-k * dy - bx) < 1e-5 * shell.mu and abs(k * dx - by) < 1e-5 * shell.mu, (x, y)


def lab_readings():
    rng = np.random.default_rng(31)
    cl, cp, er, height = 14.0, 206.0, 2.96, 150.0
    leads = (cl + rng.normal(0, 0.8, 5)).round(0)
    hs = np.array([0, 25, 50, 75, 100, 125, 150.0])
    herr = rng.normal(0, 1.0, len(hs))
    cerr = rng.normal(0, 1.0, len(hs))
    c = (cl + cp * (1 + (er - 1) * (hs + herr) / height) + cerr).round(0)
    return leads, hs, c
