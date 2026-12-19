"""E1, Chapter 7: the shared physics and drawings of the figures of The magnetic field.

The paths of charges are computed here, not drawn by hand. `boris` steps the Lorentz force F = q(E + v x B) with
the Boris method: half an electric kick, a rotation of the velocity about B, half an electric kick. In a magnetic
field alone the rotation keeps the speed exactly, as the field does. `bar_field` adds the Biot-Savart fields of the
loops of a solenoid, a model of a bar magnet, and `trace` follows a field line with fourth-order Runge-Kutta steps
along B/|B|. The house style of the volume (docs/plan/volumes/E1.md, section 3.7): B lines in the accent, a positive
charge in the accent with a "+", a negative charge in ink with a "-", a current as an arrow labelled I, a current or
a field into the page as a cross in a circle and out of the page as a dot in a circle.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint
from phb.figlib import physics as ph

# The constants of the chapter, from constants.yaml (CODATA 2022)
E_CHARGE = 1.602176634e-19     # C, exact
M_E = 9.1093837139e-31         # kg
M_P = 1.67262192595e-27        # kg
M_U = 1.66053906892e-27        # kg


# ------------------------------------------------------------------------------------------ marks into and out of the page
def into(c, p, r=0.09, color="accent", width=style.VECTOR):
    """A cross in a circle: a field or a current into the page."""
    x, y = p
    c.circle((x, y), r, color=color, width=width)
    d = r * 0.62
    c.segment((x - d, y - d), (x + d, y + d), color=color, width=width)
    c.segment((x - d, y + d), (x + d, y - d), color=color, width=width)


def outof(c, p, r=0.09, color="accent", width=style.VECTOR):
    """A dot in a circle: a field or a current out of the page."""
    c.circle(p, r, color=color, width=width)
    c.point(p, color=color, r=1.3)


def crosses(c, x0, x1, y0, y1, step=0.5, color="accent", size=0.07, skip=None):
    """A field into the page over a region: small crosses on a grid. skip(x, y) leaves a point out."""
    for x in np.arange(x0, x1 + 1e-9, step):
        for y in np.arange(y0, y1 + 1e-9, step):
            if skip and skip(x, y):
                continue
            c.segment((x - size, y - size), (x + size, y + size), color=color, width=style.CTRL)
            c.segment((x - size, y + size), (x + size, y - size), color=color, width=style.CTRL)


def dots(c, x0, x1, y0, y1, step=0.5, color="accent", r=1.1, skip=None):
    """A field out of the page over a region: small dots on a grid."""
    for x in np.arange(x0, x1 + 1e-9, step):
        for y in np.arange(y0, y1 + 1e-9, step):
            if skip and skip(x, y):
                continue
            c.point((x, y), color=color, r=r)


def charge(c, p, q, r=0.13, label=None):
    """A point charge in the house style."""
    ph.charge(c, p, q, r=r, label=label)


# ------------------------------------------------------------------------------------------ the Boris method
def boris(qm, E, B, x0, v0, dt, n):
    """The path of a charge with the ratio q/m = qm, from x0 with v0, in the fields E(x) and B(x) (functions that
    return 3-vectors, or constant 3-vectors), by n steps of the Boris method with the step dt. Returns the positions
    (n + 1) x 3 and the velocities (n + 1) x 3."""
    fE = E if callable(E) else (lambda x, e=np.asarray(E, float): e)
    fB = B if callable(B) else (lambda x, b=np.asarray(B, float): b)
    x = np.asarray(x0, float).copy()
    v = np.asarray(v0, float).copy()
    xs, vs = [x.copy()], [v.copy()]
    for _ in range(n):
        e, b = fE(x), fB(x)
        vm = v + 0.5 * qm * dt * e
        t = 0.5 * qm * dt * b
        s = 2 * t / (1 + t @ t)
        vp = vm + np.cross(vm + np.cross(vm, t), s)
        v = vp + 0.5 * qm * dt * e
        x = x + dt * v
        xs.append(x.copy())
        vs.append(v.copy())
    return np.array(xs), np.array(vs)


# ------------------------------------------------------------------------------------------ fields of loops
def _loop_segments(z, a, n=40):
    """The straight pieces of a circular loop of radius a about the z axis at the height z, counterclockwise from
    above: the starts and the vectors of the pieces."""
    t = np.linspace(0, 2 * math.pi, n + 1)
    pts = np.stack([a * np.cos(t), a * np.sin(t), np.full_like(t, z)], axis=1)
    return pts[:-1], np.diff(pts, axis=0)


def solenoid(length=2.0, a=0.32, loops=24, n=40):
    """The pieces of a solenoid along z from -length/2 to length/2: a model of a bar magnet with N at +z."""
    starts, dls = [], []
    for z in np.linspace(-length / 2, length / 2, loops):
        s, d = _loop_segments(z, a, n)
        starts.append(s)
        dls.append(d)
    s, d = np.concatenate(starts), np.concatenate(dls)
    return s + d / 2, d


def biot_savart(pieces, p):
    """The field at p (3-vector) of the pieces (midpoints, vectors) of wire with unit current, in units of mu0/4pi."""
    mid, dl = pieces
    r = np.asarray(p, float) - mid
    d = np.linalg.norm(r, axis=1)
    d = np.maximum(d, 1e-3)
    return np.sum(np.cross(dl, r) / d[:, None] ** 3, axis=0)


def trace(fB, start, h=0.03, nmax=1200, box=(-3, 3, -3, 3), sign=1.0, stop=None):
    """A field line in the plane (x, z) from start along sign*B, by RK4 steps of dr/ds = B/|B|. fB(x, z) gives
    (Bx, Bz). It stops outside the box, after nmax steps, or when stop(x, z) is true. Returns the points n x 2."""
    def u(p):
        b = np.asarray(fB(p[0], p[1]), float)
        nb = math.hypot(*b)
        return sign * b / nb if nb > 0 else np.zeros(2)

    p = np.asarray(start, float)
    pts = [p.copy()]
    for _ in range(nmax):
        k1 = u(p)
        k2 = u(p + 0.5 * h * k1)
        k3 = u(p + 0.5 * h * k2)
        k4 = u(p + h * k3)
        p = p + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        pts.append(p.copy())
        if not (box[0] <= p[0] <= box[1] and box[2] <= p[1] <= box[3]):
            break
        if stop and len(pts) > 10 and stop(p[0], p[1]):
            break
    return np.array(pts)


def line_arrow(c, pts, at=0.5, color="accent", size=0.12, width=style.VECTOR):
    """An arrowhead on the polyline pts at the fraction `at` of its length, pointing along it."""
    pts = np.asarray(pts, float)
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])
    target = at * s[-1]
    i = int(np.searchsorted(s, target)) - 1
    i = min(max(i, 0), len(pts) - 2)
    d = pts[i + 1] - pts[i]
    d = d / np.linalg.norm(d)
    p = pts[i] + (target - s[i]) * d
    c.arrow(p - size * d, p, color=color, width=width)


# ------------------------------------------------------------------------------------------ the Earth as a dipole
def dipole(x, z):
    """The field of a dipole along +z at the origin in the plane (x, z), up to a constant: (3xz, 3z^2 - r^2)/r^5."""
    r2 = x * x + z * z
    r5 = r2 ** 2.5
    return np.array([3 * x * z / r5, (3 * z * z - r2) / r5])


def dipole3(p):
    """The same field in space, for a moment along +z: B = (3 (m.r) r - m r^2)/r^5 with m = z."""
    p = np.asarray(p, float)
    r2 = p @ p
    return (3 * p[2] * p - np.array([0.0, 0.0, r2])) / r2 ** 2.5


def dipole_line(L, lat0=None, n=200):
    """The field line r = L cos^2(latitude) of a dipole in the plane (x, z), from the surface r = 1 in the south to
    the surface in the north."""
    lam_max = math.acos(math.sqrt(1 / L)) if lat0 is None else lat0
    lam = np.linspace(-lam_max, lam_max, n)
    r = L * np.cos(lam) ** 2
    return np.stack([r * np.cos(lam), r * np.sin(lam)], axis=1)


def accent_tint(k=0.85):
    return tint("accent", k)
