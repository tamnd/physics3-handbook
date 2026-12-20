"""E1, Chapter 10: the shared numbers and drawing tools of the figures of Faraday's law.

The magnetic fields are computed here, not drawn by hand. A circular loop of current has the flux function
Psi(rho, z), the flux through the circle of radius rho at the height z on its axis, in closed form with the complete
elliptic integrals K and E (computed by the arithmetic-geometric mean). A magnet is a cylinder with a uniform
magnetization M, which has the field of a current sheet of M per unit length on its side: a stack of loops. The B lines
of an axially symmetric field are the curves Psi = constant, and equal steps of Psi put the lines close together where
the field is strong. `contour` of the physics kit traces them.

The other tools: the marks of a field into and out of the page, a bar magnet, a loop of wire and a coil seen at a
slant, and the simple models of the chapter (the flux of a small magnet through a loop, the rod on rails, the induced
field of a solenoid, the drag on a magnet in a pipe).

The house style of the volume (docs/plan/volumes/E1.md, section 3.7): B lines in the accent, E lines in ink with
arrowheads, a current into the page as a cross in a circle and out of the page as a dot in a circle. In this chapter
the induced currents are ink arrows labelled I, so that they stand apart from the B lines.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint

# The constants of the chapter, from constants.yaml (CODATA 2022) and the tables of the chapter
MU0 = 1.25663706127e-6        # N/A^2
G = 9.81                      # m/s^2
SIGMA_CU = 5.96e7             # S/m, pure copper at 20 C
SIGMA_AL = 3.77e7             # S/m, pure aluminium at 20 C


# ------------------------------------------------------------------------------------------ elliptic integrals
def ellipke(m):
    """The complete elliptic integrals K(m) and E(m) of the parameter m = k^2, 0 <= m < 1, for numbers or arrays,
    by the arithmetic-geometric mean: K = pi / (2 AGM(1, sqrt(1 - m))), E = K (1 - sum 2^(n-1) c_n^2)."""
    m = np.asarray(m, dtype=float)
    a = np.ones_like(m)
    b = np.sqrt(1.0 - m)
    s = 0.5 * m
    p = 1.0
    for _ in range(14):
        a, b, c = 0.5 * (a + b), np.sqrt(a * b), 0.5 * (a - b)
        p *= 2.0
        s = s + 0.5 * p * c * c
    k = np.pi / (2.0 * a)
    return k, k * (1.0 - s)


# ------------------------------------------------------------------------------------------ fields of loops
def loop_flux(a, rho, z, current=1.0, mu0=1.0):
    """The flux of the field of a circular loop of radius a and current I, through the circle of radius rho
    that is coaxial with it at the distance z along the axis: mu0 I sqrt(D) [(1 - m/2) K(m) - E(m)], with
    D = (a + rho)^2 + z^2 and m = 4 a rho / D. It is the flux function Psi = 2 pi rho A_phi."""
    rho = np.abs(np.asarray(rho, dtype=float))
    d = (a + rho) ** 2 + np.asarray(z, dtype=float) ** 2
    m = np.minimum(4.0 * a * rho / d, 1.0 - 1e-12)
    k, e = ellipke(m)
    return mu0 * current * np.sqrt(d) * ((1.0 - 0.5 * m) * k - e)


def magnet_flux(x, y, radius=0.5, length=1.0, n=40, center=(0.0, 0.0)):
    """The flux function of a cylindrical magnet with its axis along x, centred at `center`, with mu0 M = 1: the
    flux through the circle of radius |y - yc| about the axis, at x. The side of the magnet carries the current M
    per unit length, here n loops of the current length / n. The north pole is at the +x end. Use the curves of
    constant value as the B lines: contour(lambda x, y: magnet_flux(x, y), box, level)."""
    xc, yc = center
    zs = (np.arange(n) + 0.5) / n * length - 0.5 * length
    return float(np.sum(loop_flux(radius, y - yc, (x - xc) - zs, current=length / n)))


def magnet_flux_max(radius=0.5, length=1.0, n=40):
    """The flux through the middle of the magnet itself, the largest value of magnet_flux: the top level of the
    B lines."""
    return magnet_flux(0.0, radius * 0.999, radius, length, n)


def dipole_loop_flux(m, a, z, mu0=MU0):
    """The flux of a small magnet of moment m (A m^2) on the axis of a loop of radius a, at the distance z from its
    plane: mu0 m a^2 / (2 (a^2 + z^2)^(3/2)), in Wb."""
    return mu0 * m * a * a / (2.0 * (a * a + z * z) ** 1.5)


# ------------------------------------------------------------------------------------------ the models of the chapter
def rod_speed(t, v0, tau):
    """The speed of a rod that coasts on rails through a resistor: v0 exp(-t/tau), tau = m R / (B^2 l^2)."""
    return v0 * np.exp(-np.asarray(t, dtype=float) / tau)


def solenoid_e(r, radius, dbdt):
    """The induced field at the distance r from the axis of a long solenoid of the given radius whose field inside
    changes at dB/dt: (r/2) dB/dt inside, radius^2 dB/dt / (2 r) outside (magnitude, V/m)."""
    r = np.asarray(r, dtype=float)
    return np.where(r <= radius, 0.5 * r * dbdt, 0.5 * radius * radius * dbdt / np.maximum(r, 1e-300))


def pipe_drag(m, a, w, sigma, mu0=MU0):
    """The drag force per unit speed (N s/m) on a small magnet of moment m that moves along the axis of a long
    pipe of mean radius a and thin wall w, of conductivity sigma: 45 mu0^2 m^2 sigma w / (1024 a^4)
    [levin2006]."""
    return 45.0 * mu0 * mu0 * m * m * sigma * w / (1024.0 * a**4)


# ------------------------------------------------------------------------------------------ marks and objects
def into_page(c, p, r=0.08, color="accent", width=style.VECTOR):
    """A field or a current into the page: a cross in a circle of radius r (units of the canvas)."""
    x, y = p
    c.circle((x, y), r, color=color, width=width)
    d = 0.62 * r
    c.segment((x - d, y - d), (x + d, y + d), color=color, width=width)
    c.segment((x - d, y + d), (x + d, y - d), color=color, width=width)


def out_of_page(c, p, r=0.08, color="accent", width=style.VECTOR):
    """A field or a current out of the page: a dot in a circle of radius r."""
    c.circle(p, r, color=color, width=width)
    c.point(p, color=color, r=1.3)


def b_grid(c, x0, x1, y0, y1, step, sign=-1, r=0.08, color="accent", skip=None):
    """A field across the page on a grid: crosses (sign < 0, into the page) or dots (sign > 0, out of the page)
    at the points x0 + i step, y0 + j step inside the box. skip(x, y) returns True for a place to leave empty."""
    mark = into_page if sign < 0 else out_of_page
    nx = int(round((x1 - x0) / step))
    ny = int(round((y1 - y0) / step))
    for i in range(nx + 1):
        for j in range(ny + 1):
            x, y = x0 + i * step, y0 + j * step
            if skip is None or not skip(x, y):
                mark(c, (x, y), r=r, color=color)


def _rot(p, center, angle):
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    x, y = p
    return (center[0] + ca * x - sa * y, center[1] + sa * x + ca * y)


def magnet(c, center=(0.0, 0.0), length=1.0, width=0.35, angle=0.0, letters=True, k=style.REGION):
    """A bar magnet of the given length and width, turned by `angle` degrees. At angle 0 the north pole is the
    right half: it is tinted in the accent and marked N; the south pole is white and marked S."""
    h, w = 0.5 * length, 0.5 * width
    north = [_rot(q, center, angle) for q in ((0, -w), (h, -w), (h, w), (0, w))]
    south = [_rot(q, center, angle) for q in ((-h, -w), (0, -w), (0, w), (-h, w))]
    c.path(north, color="ink", width=style.VECTOR, closed=True, fill=tint("accent", k))
    c.path(south, color="ink", width=style.VECTOR, closed=True, fill="white")
    if letters:
        c.text(_rot((0.5 * h, 0), center, angle), "N", size="small")
        c.text(_rot((-0.5 * h, 0), center, angle), "S", size="small")


def ring_points(center, radius, axis="y", tilt=0.25, n=120):
    """The points of a circular loop seen at a slant, with the parameter t and the depth (> 0 near the reader).
    axis "y": the loop lies flat and its axis is vertical; the near half is the lower half. axis "x": the axis is
    horizontal; the near half is the left half."""
    t = np.linspace(0.0, 2.0 * math.pi, n + 1)
    cx, cy = center
    if axis == "y":
        pts = np.stack([cx + radius * np.cos(t), cy - tilt * radius * np.sin(t)], axis=1)
    else:
        pts = np.stack([cx - tilt * radius * np.sin(t), cy + radius * np.cos(t)], axis=1)
    return t, pts, np.sin(t)


def ring(c, center, radius, axis="y", tilt=0.25, sense=0, color="ink", width=style.CURVE, back="solid",
         label=None, pos="auto", at=0.5 * math.pi):
    """A loop of wire seen at a slant (see ring_points). sense = +1 marks a current that goes round
    counterclockwise seen from the + end of the axis (its own field points along +axis), -1 the other way, and 0
    no current. The arrow sits on the near half at the parameter `at` (pi/2 is the point nearest the reader).
    back = "solid", "dashed" or "none" draws the far half."""
    t, pts, depth = ring_points(center, radius, axis, tilt)
    near = depth >= 0
    c.path(pts[near], color=color, width=width)
    if back != "none":
        c.path(pts[~near], color=color, width=0.7 * width, dash=back)
    if sense:
        i = int(np.argmin(np.abs(t - at)))
        d = 3 if sense > 0 else -3
        if axis == "y":
            d = -d          # about +y the current goes round with decreasing t
        p, q = pts[i - d], pts[i + d]
        c.arrow(p, q, color=color, width=width, label=label, pos=pos)
    elif label:
        c.label(pts[int(np.argmin(np.abs(t - at)))], label, pos=pos, color=color)


def coil(c, x0, x1, y, radius, turns, tilt=0.25, color="ink", width=style.CURVE):
    """A coil along the x axis from x0 to x1 at the height y, seen at a slant: a helix whose near half is a solid
    line and whose far half is thin and grey."""
    n = 60 * turns
    t = np.linspace(0.0, 2.0 * math.pi * turns, n + 1)
    x = x0 + (x1 - x0) * t / t[-1] - tilt * radius * np.sin(t)
    pts = np.stack([x, y + radius * np.cos(t)], axis=1)
    near = np.sin(t) >= 0
    start = 0
    for i in range(1, n + 2):
        if i == n + 1 or near[i] != near[start]:
            seg = pts[start:min(i + 1, n + 1)]
            if near[start]:
                c.path(seg, color=color, width=width)
            else:
                c.path(seg, color="muted", width=style.CONSTR)
            start = i
