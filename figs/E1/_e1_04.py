"""E1, Chapter 4: the shared numbers and tools of the figures of Potential and energy.

The fields and the potentials of point charges come from the physics kit (phb.figlib.physics: field_at,
potential_at, field_lines, equipotentials, contour). This module adds what the kit does not have: a solver of
Laplace's equation on a grid by over-relaxation (for the tray of salt water), the potential of a long flat strip of
charge (for the plates), a tracer of field lines in any field given as a function, a grid of field arrows, a log
scale, and a surface z = f(x, y) seen in space with its hidden parts covered (the painter's method: the cells are
drawn from back to front, each filled with white).
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style

# The constants of the chapter, from constants.yaml (CODATA 2022)
EPS0 = 8.8541878188e-12        # F/m
K = 1 / (4 * math.pi * EPS0)   # N m^2/C^2, 8.988e9
E_CHARGE = 1.602176634e-19     # C, exact
M_E = 9.1093837139e-31         # kg
M_P = 1.67262192595e-27        # kg
A0 = 5.29177210544e-11         # m, the Bohr radius
C_LIGHT = 299792458.0          # m/s
K_B = 1.380649e-23             # J/K
EB = 3e6                       # V/m, the breakdown field of dry air at sea level [purcell2013]


# ------------------------------------------------------------------------------------------ Laplace on a grid
def relax(fixed: np.ndarray, value: np.ndarray, omega: float = 1.9, tol: float = 1e-6, nmax: int = 20000):
    """Solve Laplace's equation on a square grid by red-black successive over-relaxation. fixed is a boolean array of
    the nodes held at `value` (the electrodes); the outer edge is an insulating wall (no current across it, so the
    normal derivative of V is zero there: the node beyond the edge mirrors the node inside). Returns V and the
    number of sweeps."""
    v = np.where(fixed, value, 0.5 * (value[fixed].max() + value[fixed].min())).astype(float)
    ny, nx = v.shape
    jj, ii = np.mgrid[0:ny, 0:nx]
    red = ((ii + jj) % 2 == 0) & ~fixed
    black = ((ii + jj) % 2 == 1) & ~fixed
    for n in range(nmax):
        change = 0.0
        for mask in (red, black):
            p = np.pad(v, 1, mode="reflect")       # a mirror node across each wall
            avg = 0.25 * (p[1:-1, :-2] + p[1:-1, 2:] + p[:-2, 1:-1] + p[2:, 1:-1])
            new = v + omega * (avg - v)
            change = max(change, float(np.abs(new - v)[mask].max()))
            v = np.where(mask, new, v)
        if change < tol:
            return v, n + 1
    raise RuntimeError("the relaxation did not converge")


def bilinear(grid: np.ndarray, box):
    """The function f(x, y) that interpolates the grid (rows along y) over the box (x0, x1, y0, y1)."""
    x0, x1, y0, y1 = box
    ny, nx = grid.shape

    def f(x, y):
        u = (x - x0) / (x1 - x0) * (nx - 1)
        w = (y - y0) / (y1 - y0) * (ny - 1)
        if not (0 <= u <= nx - 1 and 0 <= w <= ny - 1):
            return float("nan")
        i = min(int(u), nx - 2)
        j = min(int(w), ny - 2)
        a, b = u - i, w - j
        return float((1 - a) * (1 - b) * grid[j, i] + a * (1 - b) * grid[j, i + 1]
                     + (1 - a) * b * grid[j + 1, i] + a * b * grid[j + 1, i + 1])
    return f


# ------------------------------------------------------------------------------------------ strips of charge
def strip_potential(x, y, a: float, b: float, y0: float, sigma: float = 1.0) -> float:
    """The potential at (x, y) of a long flat strip of charge across x in [a, b] at the height y0, with the charge
    sigma per unit area, in units with 2k = 1 (a line charge lambda gives V = -lambda ln r). The integral of
    -ln r over the strip is done in closed form: the antiderivative of ln sqrt(u^2 + h^2) in u is
    u ln sqrt(u^2 + h^2) - u + h atan(u/h)."""
    h = y - y0

    def F(u):
        r2 = u * u + h * h
        out = 0.5 * u * math.log(r2) - u if r2 > 0 else -u
        if h != 0:
            out += h * math.atan(u / h)
        return out
    return -sigma * (F(x - a) - F(x - b))


def grad(f, x: float, y: float, h: float = 1e-5) -> np.ndarray:
    """The gradient of f at (x, y) by central differences."""
    return np.array([(f(x + h, y) - f(x - h, y)) / (2 * h), (f(x, y + h) - f(x, y - h)) / (2 * h)])


def trace(efield, start, box, stop=lambda p: False, h: float = 0.01, nmax: int = 4000, sign: float = 1.0):
    """A field line of the field efield(x, y) -> (Ex, Ey) from start, along the field (sign 1) or against it, by RK4
    steps of length h along E/|E|. It ends outside the box, where stop(p) is true, or where E = 0."""
    def f(p):
        e = np.asarray(efield(p[0], p[1]), float)
        n = math.hypot(*e)
        return None if n < 1e-12 else sign * e / n
    x0, x1, y0, y1 = box
    p = np.asarray(start, float)
    pts = [p]
    for _ in range(nmax):
        k1 = f(p)
        if k1 is None:
            break
        k2 = f(p + h / 2 * k1)
        k3 = f(p + h / 2 * k2) if k2 is not None else None
        k4 = f(p + h * k3) if k3 is not None else None
        if k4 is None:
            break
        p = p + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1):
            break
        pts.append(p)
        if stop(p):
            break
    return np.array(pts)


def line_with_arrow(c, pts, color: str = "ink", width: float = style.VECTOR, at: float = 0.5):
    """A field line with an arrow head at the fraction `at` of its length."""
    if len(pts) < 2:
        return
    c.path(pts, color=color, width=width)
    if len(pts) > 4:
        s = np.cumsum(np.r_[0, np.hypot(*np.diff(pts, axis=0).T)])
        i = min(max(int(np.searchsorted(s, at * s[-1])), 1), len(pts) - 2)
        d = pts[i + 1] - pts[i - 1]
        d = d / max(math.hypot(*d), 1e-12) * 0.04      # long enough that the rounding of the TikZ coordinates keeps its direction
        c.path([pts[i] - d, pts[i] + d], color=color, width=width, arrow="->")


def arrow_grid(c, efield, xs, ys, scale: float, cap: float, color: str = "accent", skip=lambda x, y: False,
               width: float = style.VECTOR, least: float = 0.0):
    """Arrows of the field at the grid points, each centred on its point, with the length scale*|E| cut at cap.
    An arrow shorter than `least` is left out (it would be only a head)."""
    for x in xs:
        for y in ys:
            if skip(x, y):
                continue
            e = np.asarray(efield(x, y), float)
            n = math.hypot(*e)
            if n < 1e-12:
                continue
            L = min(scale * n, cap)
            if L < least:
                continue
            d = e / n * L / 2
            c.path([(x - d[0], y - d[1]), (x + d[0], y + d[1])], color=color, width=width, arrow="->")


# ------------------------------------------------------------------------------------------ a log scale
def pow10(k: int) -> str:
    return "1" if k == 0 else ("10" if k == 1 else f"10^{{{k}}}")


def log_scale(c, lo: int, hi: int, length: float, items, unit: str, step: int = 1, y_above=0.42, y_below=-0.9):
    """A horizontal scale of powers of ten from 10^lo to 10^hi over `length` units of the drawing, with the
    items [(value, words, "above" | "below"), ...] marked by dots and leader lines, and the unit at the end. A fourth
    element of an item sets the height of its words, for items close together."""
    def X(v):
        return (math.log10(v) - lo) / (hi - lo) * length
    c.path([(0, 0), (length + 0.35, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((length + 0.35, 0), unit, pos="right", gap=2)
    for item in items:
        v, words, pos = item[:3]
        x = X(v)
        c.point((x, 0), color="accent", r=2.2)
        y = item[3] if len(item) > 3 else (y_above if pos == "above" else y_below)
        # a leader below the axis starts under the row of tick numbers, so that it does not cross them
        c.segment((x, 0) if pos == "above" else (x, -0.5), (x, y), color="muted", width=style.CONSTR)
        c.text((x, y + (0.04 if pos == "above" else -0.04)), words, pos=pos, gap=1)
    for k in range(lo, hi + 1, step):
        c.tick((X(10.0**k), 0), (0, 1))
        c.label((X(10.0**k), 0), pow10(k), pos="below", gap=2.6, tick=True, halo=True)
    return X


# ------------------------------------------------------------------------------------------ surfaces in space
def surface(c, cells, line: str = "ink", width: float = 0.35, fill: str = "white"):
    """Draw the quadrilateral cells [[p0, p1, p2, p3], ...] of a surface in space (3D points) from back to front, each
    filled so that it covers what lies behind it. c must have a camera (figure(..., view=...))."""
    cam = c.camera
    order = sorted(cells, key=lambda q: float(np.mean([cam.depth(p) for p in q])))
    for q in order:
        c.path(q, color=line, width=width, closed=True, fill=fill)
