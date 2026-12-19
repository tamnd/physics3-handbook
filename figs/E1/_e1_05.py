"""E1, Chapter 5: the shared physics of the figures of Conductors, capacitors and dielectrics.

The fields of the conductors are computed here, not drawn by hand, in three ways.

- Bodies of revolution (a body with a narrow end, a lightning rod): the charge simulation method. Rings of charge
  sit a little inside the surface; their sizes are chosen so that the potential is the same at as many points of the
  surface. The potential of a ring comes from the complete elliptic integral K, computed by the arithmetic-geometric
  mean.
- Two plates in a plane across them: the potential on a grid, by relaxation (red-black over-relaxation), as in
  Chapter 4.
- Two long strips: the method of moments. Each strip is cut into segments of uniform charge, finer near the edges,
  and the charges are chosen so that each strip has one potential.

The units are those of the drawing, with k = 1/(4 pi eps0) = 1. House style (docs/plan/volumes/E1.md, section 3.7):
a positive charge in the accent with "+", a negative one in ink with "-", field lines in ink with arrowheads,
equipotentials dashed and grey.
"""

from __future__ import annotations

import math

import numpy as np

EPS0 = 8.8541878188e-12        # F/m, CODATA 2022
K = 1 / (4 * math.pi * EPS0)  # N m^2/C^2


# ------------------------------------------------------------------------------------------ rings of charge
def ellipk(m):
    """The complete elliptic integral of the first kind K(m), m = k^2, by the arithmetic-geometric mean."""
    a = np.ones_like(np.asarray(m, float))
    b = np.sqrt(1 - np.asarray(m, float))
    for _ in range(16):
        a, b = (a + b) / 2, np.sqrt(a * b)
    return np.pi / (2 * a)


def ring_v(r, z, rho, z0):
    """The potential at (r, z) of a ring of unit charge with radius rho in the plane z = z0, about the z axis
    (k = 1). With rho = 0 it is a point charge."""
    d = (r + rho) ** 2 + (z - z0) ** 2
    m = np.clip(4 * r * rho / d, 0.0, 1 - 1e-15)
    return 2 / np.pi * ellipk(m) / np.sqrt(d)


def resample(pts, spacing):
    """Points along the polyline pts (z, r) with the spacing spacing(z, r) between neighbours."""
    pts = np.asarray(pts, float)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    out, cur = [pts[0]], 0.0
    while True:
        cur += spacing(*out[-1])
        if cur >= s[-1] - 0.3 * spacing(*pts[-1]):
            break
        out.append(np.array([np.interp(cur, s, pts[:, 0]), np.interp(cur, s, pts[:, 1])]))
    out.append(pts[-1])
    return np.array(out)


class Rings:
    """Rings of charge q_j at (rho_j, z_j), and optionally their images -q_j at (rho_j, -z_j) in a grounded plane
    z = 0. solve() picks the q_j that give the potential `target(z, r)` at the points of the surface."""

    def __init__(self, surface, spacing, depth=1.0, images=False):
        col = resample(surface, spacing)
        t = np.gradient(col, axis=0)
        t /= np.hypot(*t.T)[:, None]
        inward = np.stack([t[:, 1], -t[:, 0]], axis=1)   # the surface runs with the inside on its right
        h = np.array([spacing(*p) for p in col])
        src = col + depth * h[:, None] * inward
        src[:, 1] = np.maximum(src[:, 1], 0.0)
        self.col, self.src, self.images = col, src, images
        self.q = np.zeros(len(src))

    def v_unit(self, z, r):
        """The matrix of the potentials at the points (z, r) of each ring of unit charge (with its image)."""
        z, r = np.asarray(z, float)[:, None], np.asarray(r, float)[:, None]
        zs, rs = self.src[None, :, 0], self.src[None, :, 1]
        m = ring_v(r, z, rs, zs)
        if self.images:
            m = m - ring_v(r, z, rs, -zs)
        return m

    def solve(self, target):
        m = self.v_unit(self.col[:, 0], self.col[:, 1])
        self.q = np.linalg.solve(m, np.array([target(z, r) for z, r in self.col]))
        mid = (self.col[:-1] + self.col[1:]) / 2
        want = np.array([target(z, r) for z, r in mid])
        self.error = float(np.max(np.abs(self.v_unit(mid[:, 0], mid[:, 1]) @ self.q - want)))
        return self

    def v(self, z, r):
        """The potential of the rings at the points (z, r) (arrays)."""
        z, r = np.atleast_1d(z), np.abs(np.atleast_1d(r))
        return self.v_unit(z.ravel(), r.ravel()) @ self.q

    def field(self, z, r, h=1e-5):
        """The field (E_z, E_r) at one point, by central differences of the potential."""
        r = abs(r)
        vz = self.v(np.array([z + h, z - h]), np.array([r, r]))
        vr = self.v(np.array([z, z]), np.array([r + h, max(r - h, 0.0)]))
        dr = (r + h) - max(r - h, 0.0)
        return -(vz[0] - vz[1]) / (2 * h), -(vr[0] - vr[1]) / dr


# ------------------------------------------------------------------------------------------ field lines
def trace(efield, start, sign=1.0, box=(-5, 5, -5, 5), h=0.02, nmax=3000, stop=None):
    """A field line from start along E (sign 1) or against it (sign -1): RK4 steps of dr/ds = E/|E|. It ends when it
    leaves the box, when stop(x, y) is true, or after nmax steps."""
    def f(p):
        e = np.asarray(efield(p[0], p[1]), float)
        n = math.hypot(*e)
        return sign * e / n if n > 0 else np.zeros(2)
    x = np.asarray(start, float)
    pts = [x]
    x0, x1, y0, y1 = box
    for _ in range(nmax):
        k1 = f(x)
        k2 = f(x + h / 2 * k1)
        k3 = f(x + h / 2 * k2)
        k4 = f(x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(x)
        if not (x0 <= x[0] <= x1 and y0 <= x[1] <= y1):
            break
        if stop is not None and stop(x[0], x[1]):
            break
    return np.array(pts)


def clip(pts, box):
    """The points of a line inside the box."""
    x0, x1, y0, y1 = box
    pts = np.asarray(pts, float)
    ok = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
    return pts[ok]


def thin(pts, step=0.03):
    """The points of a line at least `step` apart, so that the picture stays small."""
    out = [pts[0]]
    for p in pts[1:-1]:
        if math.dist(p, out[-1]) >= step:
            out.append(p)
    out.append(pts[-1])
    return np.array(out)


def draw_line(c, pts, color="ink", width=0.6, head=0.5, dash="solid", reverse=False):
    """A field line with an arrowhead at the fraction `head` of its length, pointing along the order of the points
    (or against it with reverse=True)."""
    pts = np.asarray(pts, float)
    if len(pts) < 3:
        return
    c.path(thin(pts), color=color, width=width, dash=dash)
    if head is None:
        return
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    k = min(max(int(np.searchsorted(s, head * s[-1])), 1), len(pts) - 2)
    d = pts[k + 1] - pts[k - 1]
    d = d / max(math.hypot(*d), 1e-12) * (-1 if reverse else 1)
    c.arrow(pts[k] - 0.05 * d, pts[k] + 0.05 * d, color=color, width=width)


def grid_contours(values, xs, ys, level):
    """The curves values = level of a grid values[j, i] at (xs[i], ys[j]), by marching squares, joined into
    polylines."""
    from phb.figlib.physics import contour
    x0, x1, y0, y1 = xs[0], xs[-1], ys[0], ys[-1]
    n = len(xs) - 1
    assert len(ys) - 1 == n

    def f(x, y):
        i = int(round((x - x0) / (x1 - x0) * n))
        j = int(round((y - y0) / (y1 - y0) * n))
        return values[j, i]
    return contour(f, (x0, x1, y0, y1), level, n=n)


# ------------------------------------------------------------------------------------------ relaxation on a grid
def relax(fixed, values, omega=1.9, sweeps=3000, tol=1e-6):
    """The solution of Laplace's equation on a grid by red-black over-relaxation: the cells where fixed is True keep
    their values (the conductors and the edge of the grid); each other cell moves to the mean of its four
    neighbours. Returns the grid of the potential."""
    v = values.copy()
    ny, nx = v.shape
    jj, ii = np.indices((ny, nx))
    free = ~fixed
    free[0, :] = free[-1, :] = free[:, 0] = free[:, -1] = False
    masks = [free & ((ii + jj) % 2 == p) for p in (0, 1)]
    for _ in range(sweeps):
        change = 0.0
        for m in masks:
            avg = np.zeros_like(v)
            avg[1:-1, 1:-1] = (v[2:, 1:-1] + v[:-2, 1:-1] + v[1:-1, 2:] + v[1:-1, :-2]) / 4
            d = (avg - v) * m
            v += omega * d
            change = max(change, float(np.abs(d).max()))
        if change < tol:
            break
    return v


def bilinear(values, xs, ys, x, y):
    """The value of a grid at (x, y), by bilinear interpolation."""
    hx, hy = xs[1] - xs[0], ys[1] - ys[0]
    fi, fj = (x - xs[0]) / hx, (y - ys[0]) / hy
    i, j = int(min(max(math.floor(fi), 0), len(xs) - 2)), int(min(max(math.floor(fj), 0), len(ys) - 2))
    tx, ty = fi - i, fj - j
    return ((1 - tx) * (1 - ty) * values[j, i] + tx * (1 - ty) * values[j, i + 1]
            + (1 - tx) * ty * values[j + 1, i] + tx * ty * values[j + 1, i + 1])


# ------------------------------------------------------------------------------------------ two long strips
def _seg_log(x, y, x1, x2):
    """The integral of ln sqrt((x - x')^2 + y^2) dx' for x' from x1 to x2."""
    def f(u):
        return u * np.log(u * u + y * y) / 2 - u + y * np.arctan2(u, y)
    return f(x - x1) - f(x - x2)


def strip_ratio(w_over_d, n=400):
    """The capacitance of two long parallel strips of width w at the distance d, for each unit of length, divided by
    eps0 w/d: the method of moments with n segments on each strip, closer together near the edges."""
    w, d = float(w_over_d), 1.0
    xe = -w / 2 * np.cos(np.linspace(0, np.pi, n + 1))
    xc = (xe[:-1] + xe[1:]) / 2
    m = np.zeros((n, n))
    for j in range(n):
        m[:, j] = -(_seg_log(xc, 0.0, xe[j], xe[j + 1]) - _seg_log(xc, d, xe[j], xe[j + 1])) / (2 * math.pi)
    s = np.linalg.solve(m, np.full(n, 0.5))    # eps0 = 1: the top strip at +1/2, the bottom one at -1/2
    return float(np.sum(s * np.diff(xe)) / (w / d))
