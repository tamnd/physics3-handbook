"""E1, Chapter 3, sections 4 to 7: the shared physics of the figures of conductors, the divergence and the lab.

`trace_fn` follows a field line of a field given as a function of (x, y), with fourth-order Runge-Kutta steps along
E/|E|, as `trace` of _e1_03.py does for point charges. `sphere_in_field` is the field of a conducting sphere in a
uniform field, `cage` solves for the charges of a cage of parallel wires in a uniform field, and `pail` solves for
the potential of an open can (Faraday's ice pail) with a point charge on its axis. Each solution is checked by an
assert in the program that draws it.
"""

from __future__ import annotations

import math

import numpy as np


def trace_fn(fn, start, sign=1.0, h=0.02, nmax=4000, keep=None):
    """A field line of fn(x, y) -> (ex, ey) from start, along E (sign=1) or against it (sign=-1). It stops when
    keep(x, y) is False, when the field is zero, or after nmax steps. Returns the points as an array."""
    def u(x, y):
        ex, ey = fn(x, y)
        n = math.hypot(ex, ey)
        if n < 1e-14:
            return None
        return sign * ex / n, sign * ey / n

    x, y = float(start[0]), float(start[1])
    pts = [(x, y)]
    for _ in range(nmax):
        k1 = u(x, y)
        if k1 is None:
            break
        k2 = u(x + 0.5 * h * k1[0], y + 0.5 * h * k1[1])
        if k2 is None:
            break
        k3 = u(x + 0.5 * h * k2[0], y + 0.5 * h * k2[1])
        if k3 is None:
            break
        k4 = u(x + h * k3[0], y + h * k3[1])
        if k4 is None:
            break
        x += h * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += h * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        pts.append((x, y))
        if keep is not None and not keep(x, y):
            break
    return np.array(pts)


# ------------------------------------------------------------------------------------------ a sphere in a field
def sphere_in_field(x, y, e0=1.0, r0=1.0):
    """The field in the plane through the axis of a conducting sphere of radius r0 at the origin in the uniform
    field e0 along x: the uniform field plus the field of the dipole p = 4 pi eps0 r0^3 e0 of the surface charge.
    Inside the sphere the field is zero."""
    r2 = x * x + y * y
    if r2 < r0 * r0:
        return 0.0, 0.0
    r = math.sqrt(r2)
    ux, uy = x / r, y / r
    f = e0 * r0**3 / r**3
    return e0 + f * (3 * ux * ux - 1), f * 3 * ux * uy


# ------------------------------------------------------------------------------------------ a cage of wires
def cage(n, radius=1.0, rw=0.03, e0=1.0, offset=0.5):
    """A cage of n long parallel wires of radius rw on a circle of radius `radius`, joined so that they are one
    conductor with no net charge, in the uniform field e0 along x (a cut across the wires). The charge per length
    lam_i of each wire makes the potential the same on all wires. Units: 2k = 1, so a line charge lam makes the
    potential -lam ln r and the field lam (r - r_i)/|r - r_i|^2. Returns the centres and the charges."""
    a = 2 * math.pi * (np.arange(n) + offset) / n
    cs = np.stack([radius * np.cos(a), radius * np.sin(a)], axis=1)
    m = np.zeros((n + 1, n + 1))
    rhs = np.zeros(n + 1)
    for i in range(n):
        for j in range(n):
            d = rw if i == j else float(np.hypot(*(cs[i] - cs[j])))
            m[i, j] = -math.log(d)
        m[i, n] = -1.0                       # minus the common potential V
        rhs[i] = e0 * cs[i, 0]              # the uniform field has the potential -e0 x
    m[n, :n] = 1.0                           # no net charge
    sol = np.linalg.solve(m, rhs)
    return cs, sol[:n]


def cage_field(x, y, cs, lam, e0=1.0):
    ex, ey = e0, 0.0
    for (cx, cy), l in zip(cs, lam):
        dx, dy = x - cx, y - cy
        d2 = dx * dx + dy * dy
        ex += l * dx / d2
        ey += l * dy / d2
    return ex, ey


# ------------------------------------------------------------------------------------------ the ice pail
def _ring_pot(rho_i, z_i, rho_j, z_j, m=256):
    """The potential at (rho_i, z_i) of a ring of unit charge of radius rho_j at height z_j, with k = 1."""
    phi = 2 * math.pi * (np.arange(m) + 0.5) / m
    d = np.sqrt(rho_i**2 + rho_j**2 - 2 * rho_i * rho_j * np.cos(phi) + (z_i - z_j) ** 2)
    return float(np.mean(1.0 / d))


def pail_mesh(a=1.0, h=3.0, n_side=60, n_bot=20):
    """The rings of an open can of radius a and height h, bottom at z = 0: (rho, z, width) of each ring."""
    rings = []
    for k in range(n_bot):
        w = a / n_bot
        rings.append(((k + 0.5) * w, 0.0, w))
    for k in range(n_side):
        w = h / n_side
        rings.append((a, (k + 0.5) * w, w))
    return rings


def pail_matrix(rings):
    """The potential at the middle of ring i of the unit charge of ring j. The self term is the mean over the width
    of the ring of the potential of the ring charge spread over that width."""
    n = len(rings)
    m = np.zeros((n, n))
    for i, (ri, zi, wi) in enumerate(rings):
        for j, (rj, zj, wj) in enumerate(rings):
            if i == j or abs(i - j) == 1:
                # spread ring j over its width in 8 sub-rings, so that the near terms have no singular point
                sub = (np.arange(8) + 0.5) / 8 - 0.5
                bottom = zj == 0.0 and rj < rings[-1][0]
                vals = []
                for s in sub:
                    if bottom:
                        vals.append(_ring_pot(ri, zi + 1e-9, rj + s * wj, zj))
                    else:
                        vals.append(_ring_pot(ri, zi, rj, zj + s * wj))
                m[i, j] = float(np.mean(vals))
            else:
                m[i, j] = _ring_pot(ri, zi, rj, zj, m=64)
    return m


def pail_potential(rings, mat, zq, q=1.0):
    """The potential V of the can (no net charge) with the point charge q on the axis at height zq, and the ring
    charges. Units: k = 1."""
    n = len(rings)
    big = np.zeros((n + 1, n + 1))
    big[:n, :n] = mat
    big[:n, n] = -1.0
    big[n, :n] = 1.0
    rhs = np.zeros(n + 1)
    for i, (ri, zi, _) in enumerate(rings):
        rhs[i] = -q / math.hypot(ri, zi - zq)
    sol = np.linalg.solve(big, rhs)
    return float(sol[n]), sol[:n]


def pail_charged(rings, mat, qc=1.0):
    """The potential of the can alone with the charge qc on it: the reading when the charge sits on the can."""
    n = len(rings)
    big = np.zeros((n + 1, n + 1))
    big[:n, :n] = mat
    big[:n, n] = -1.0
    big[n, :n] = 1.0
    rhs = np.zeros(n + 1)
    rhs[n] = qc
    sol = np.linalg.solve(big, rhs)
    return float(sol[n])


# ------------------------------------------------------------------------------------------ a 2D conductor
def conductor2d(pts, ds, q=0.0, ext=None):
    """The charges of a long conductor whose cut is the closed curve through pts (elements of length ds), with the
    net charge q per length and, if ext is given, in the outside potential ext(x, y). Each element carries a line
    charge spread evenly over its length; the charges make the potential the same on all elements. Units: 2k = 1,
    so a line charge lam has the potential -lam ln r. Returns the charge of each element and the potential."""
    pts = np.asarray(pts, float)
    n = len(pts)
    m = np.zeros((n + 1, n + 1))
    rhs = np.zeros(n + 1)
    d = np.hypot(pts[:, None, 0] - pts[None, :, 0], pts[:, None, 1] - pts[None, :, 1])
    np.fill_diagonal(d, 1.0)
    m[:n, :n] = -np.log(d)
    for i in range(n):
        m[i, i] = -(math.log(ds[i] / 2) - 1)      # the mean of -ln|s| over the element itself
        if ext is not None:
            rhs[i] = -ext(pts[i, 0], pts[i, 1])
    m[:n, n] = -1.0
    m[n, :n] = 1.0
    rhs[n] = q
    sol = np.linalg.solve(m, rhs)
    return sol[:n], float(sol[n])


def line_field(x, y, pts, lam):
    """The field at (x, y) of the line charges lam at pts (2k = 1)."""
    dx = x - pts[:, 0]
    dy = y - pts[:, 1]
    d2 = dx * dx + dy * dy
    return float(np.sum(lam * dx / d2)), float(np.sum(lam * dy / d2))


def ellipse(a, b, n):
    """n points on the ellipse x^2/a^2 + y^2/b^2 = 1 at equal steps of the parameter, and the length of each
    element."""
    t = 2 * math.pi * (np.arange(n) + 0.5) / n
    pts = np.stack([a * np.cos(t), b * np.sin(t)], axis=1)
    dt = 2 * math.pi / n
    ds = dt * np.hypot(a * np.sin(t), b * np.cos(t))
    return pts, ds


def equal_charge_points(pts, charge, n, offset=0.5):
    """n points along a closed chain of elements at equal steps of the cumulative charge (all of one sign)."""
    c = np.concatenate([[0.0], np.cumsum(np.abs(charge))])
    targets = (np.arange(n) + offset) / n * c[-1]
    idx = np.searchsorted(c, targets) - 1
    return pts[np.clip(idx, 0, len(pts) - 1)]


# ------------------------------------------------------------------------------------------ a hole in a metal tube
def cavity_field(x, y, a, q_pos, centre=(0.0, 0.0), lam=1.0):
    """The field in a round hole of radius a (centre `centre`) in a metal, with a line charge lam at q_pos inside
    the hole: the charge plus its image -lam at the inverse point a^2/d (2k = 1). Zero outside the hole."""
    cx, cy = centre
    px, py = q_pos[0] - cx, q_pos[1] - cy
    dd = px * px + py * py
    if (x - cx) ** 2 + (y - cy) ** 2 >= a * a:
        return 0.0, 0.0
    ix, iy = cx + a * a * px / dd, cy + a * a * py / dd
    ex = lam * (x - q_pos[0]) / ((x - q_pos[0]) ** 2 + (y - q_pos[1]) ** 2)
    ey = lam * (y - q_pos[1]) / ((x - q_pos[0]) ** 2 + (y - q_pos[1]) ** 2)
    ex -= lam * (x - ix) / ((x - ix) ** 2 + (y - iy) ** 2)
    ey -= lam * (y - iy) / ((x - ix) ** 2 + (y - iy) ** 2)
    return ex, ey
