"""E1, Chapter 9: the shared physics and drawings of the figures of magnetism in matter.

The fields are computed, not drawn by hand. A circular current loop of radius a has the flux function
psi(rho, z) = rho A_phi, where A_phi is its vector potential (Jackson, section 5.5), written with the complete
elliptic integrals K and E. The integrals come from the arithmetic-geometric mean, so that numpy is enough. The
lines psi = const are the field lines of B in a plane through the axis, and B = curl(A) gives
B_z = (1/rho) dpsi/drho and B_rho = -(1/rho) dpsi/dz. A uniformly magnetized cylinder is a sheet of bound current
K = M on its side, so its psi is the integral of the loop psi over the height (Gauss-Legendre). The units: mu_0 times
the current (or mu_0 M) is 1, so psi has the unit of a length squared times the field unit.

The house style of the volume (docs/plan/volumes/E1.md, section 3.7): B lines in the accent, a current into the page
is a cross in a circle and a current out of the page is a dot in a circle.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint

# Constants from constants.yaml (CODATA 2022)
MU0 = 1.25663706127e-6      # N/A^2
MU_B = 9.2740100657e-24     # J/T
KB = 1.380649e-23           # J/K
E_CH = 1.602176634e-19      # C
M_E = 9.1093837139e-31      # kg
A0 = 5.29177210544e-11      # m


# ------------------------------------------------------------------------------------------ the field of a loop
def ellipke(m):
    """The complete elliptic integrals K(m) and E(m), m = k^2 < 1, by the arithmetic-geometric mean."""
    m = np.asarray(m, float)
    a = np.ones_like(m)
    b = np.sqrt(1.0 - m)
    s = 0.5 * m
    w = 0.5
    for _ in range(14):
        c = 0.5 * (a - b)
        a, b = 0.5 * (a + b), np.sqrt(a * b)
        w *= 2.0
        s = s + w * c * c
    k = math.pi / (2.0 * a)
    return k, k * (1.0 - s)


def psi_loop(rho, z, a=1.0, z0=0.0):
    """rho A_phi of a loop of radius a in the plane z = z0, with mu_0 I = 1. rho >= 0."""
    rho = np.maximum(np.asarray(rho, float), 1e-12)
    zz = np.asarray(z, float) - z0
    m = 4 * a * rho / ((a + rho) ** 2 + zz**2)
    m = np.minimum(m, 1 - 1e-15)
    k = np.sqrt(m)
    kk, ee = ellipke(m)
    return np.sqrt(a * rho) / (math.pi * k) * ((1 - m / 2) * kk - ee)


def psi_dipole(rho, z, a=1.0):
    """rho A_phi of the point dipole with the moment of the loop, m = pi a^2 I: (a^2/4) rho^2/r^3."""
    r = np.hypot(rho, z)
    return a * a / 4 * rho**2 / np.maximum(r, 1e-9) ** 3


def psi_cyl(rho, z, a=1.0, h=1.0, n=48):
    """rho A_phi of a cylinder of radius a and height h, centred on the origin, magnetized along z, with mu_0 M = 1."""
    x, w = np.polynomial.legendre.leggauss(n)
    out = 0.0
    for xi, wi in zip(x, w):
        out = out + wi * (h / 2) * psi_loop(rho, z, a, xi * h / 2)
    return out


def b_of(psi, rho, z, d=1e-4):
    """(B_rho, B_z) from the flux function psi(rho, z), by central differences. rho > d."""
    br = -(psi(rho, z + d) - psi(rho, z - d)) / (2 * d) / rho
    bz = (psi(rho + d, z) - psi(rho - d, z)) / (2 * d) / rho
    return br, bz


def bz_axis_cyl(z, a=1.0, h=1.0):
    """B_z on the axis of the magnetized cylinder (mu_0 M = 1): the field of a finite solenoid."""
    u, v = z + h / 2, z - h / 2
    return 0.5 * (u / np.sqrt(u * u + a * a) - v / np.sqrt(v * v + a * a))


# ------------------------------------------------------------------------------------------ contours on a grid
def grid_contours(xs, ys, F, level):
    """The curves F = level of the values F[j, i] at (xs[i], ys[j]), by marching squares, joined into polylines."""
    G = F - level
    segs = []
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            v = (G[j, i], G[j, i + 1], G[j + 1, i + 1], G[j + 1, i])
            if not all(np.isfinite(v)):
                continue
            ps = ((xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1]))
            hits = []
            for k in range(4):
                p, q = v[k], v[(k + 1) % 4]
                if (p < 0) != (q < 0):
                    t = p / (p - q)
                    a, b = ps[k], ps[(k + 1) % 4]
                    hits.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
            if len(hits) == 2:
                segs.append((hits[0], hits[1]))
            elif len(hits) == 4:
                segs += [(hits[0], hits[1]), (hits[2], hits[3])]
    return _join(segs)


def _join(segs):
    def key(p):
        return (round(p[0], 9), round(p[1], 9))
    ends: dict = {}
    for k, (a, b) in enumerate(segs):
        ends.setdefault(key(a), []).append(k)
        ends.setdefault(key(b), []).append(k)
    used = [False] * len(segs)
    out = []
    for k in range(len(segs)):
        if used[k]:
            continue
        used[k] = True
        line = [segs[k][0], segs[k][1]]
        for front in (False, True):
            while True:
                p = line[0] if front else line[-1]
                nxt = next((j for j in ends.get(key(p), []) if not used[j]), None)
                if nxt is None:
                    break
                used[nxt] = True
                a, b = segs[nxt]
                q = b if key(a) == key(p) else a
                if front:
                    line.insert(0, q)
                else:
                    line.append(q)
        out.append(np.array(line))
    return out


def psi_lines(psi, levels, xr, yr, n=(150, 200)):
    """The field lines psi = level in the half plane rho in xr (xr[0] >= 0), z in yr, mirrored to rho < 0."""
    xs = np.linspace(max(xr[0], 1e-4), xr[1], n[0])
    ys = np.linspace(yr[0], yr[1], n[1])
    X, Y = np.meshgrid(xs, ys)
    F = psi(X, Y)
    out = []
    for lev in levels:
        for c in grid_contours(xs, ys, F, lev):
            if len(c) > 2:
                out.append(c)
                out.append(np.column_stack([-c[:, 0], c[:, 1]]))
    return out


def trace(fn, start, h=0.01, nmax=4000, keep=None):
    """A line of the field fn(x, y) -> (fx, fy) from start along the field, by RK4 steps of unit length h. It stops
    when keep(x, y) is False or the field is zero."""
    def u(x, y):
        fx, fy = fn(x, y)
        n = math.hypot(fx, fy)
        return None if n == 0 or not math.isfinite(n) else (fx / n, fy / n)
    x, y = float(start[0]), float(start[1])
    pts = [(x, y)]
    for _ in range(nmax):
        k1 = u(x, y)
        if k1 is None:
            break
        k2 = u(x + h / 2 * k1[0], y + h / 2 * k1[1])
        if k2 is None:
            break
        k3 = u(x + h / 2 * k2[0], y + h / 2 * k2[1])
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


# ------------------------------------------------------------------------------------------ drawings
def heads(c, pts, fracs=(0.5,), color="accent", width=style.VECTOR, size=0.06, flip=False):
    """Arrowheads on a polyline at the fractions of its length (pointing along the order of the points)."""
    pts = np.asarray(pts, float)
    if flip:
        pts = pts[::-1]
    seg = np.hypot(*np.diff(pts, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    for f in fracs:
        k = int(np.searchsorted(s, f * s[-1]))
        k = min(max(k, 1), len(pts) - 2)
        p, q = pts[k - 1], pts[k + 1]
        d = (q - p) / max(math.hypot(*(q - p)), 1e-12)
        m = pts[k]
        c.arrow(m - size * d, m + size * d, color=color, width=width)


def b_heads(c, pts, psi, fracs=(0.5,), color="accent", width=style.VECTOR, size=0.07, box=None):
    """Arrowheads along B on a field line of psi (drawn in the plane x = +-rho, y = z), at the fractions of the length
    of the line (of its part inside box, when given)."""
    pts = np.asarray(pts, float)
    if box is not None:
        parts = clip_box(pts, box)
        if not parts:
            return
        pts = max(parts, key=lambda v: float(np.hypot(*np.diff(v, axis=0).T).sum()))
    if len(pts) < 3:
        return
    seg = np.hypot(*np.diff(pts, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    for f in fracs:
        k = int(np.searchsorted(s, f * s[-1]))
        k = min(max(k, 1), len(pts) - 2)
        x, y = pts[k]
        br, bz = b_of(psi, max(abs(x), 2e-3), y)
        d = np.array([br * (1 if x >= 0 else -1), bz])
        n = math.hypot(*d)
        if n == 0:
            continue
        d = d / n
        c.arrow(pts[k] - size * d, pts[k] + size * d, color=color, width=width)


def clip_box(pts, box):
    """The pieces of a polyline inside the box (x0, x1, y0, y1)."""
    x0, x1, y0, y1 = box
    pts = np.asarray(pts, float)
    inside = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
    out, cur = [], []
    for p, ok in zip(pts, inside):
        if ok:
            cur.append(p)
        elif cur:
            if len(cur) > 1:
                out.append(np.array(cur))
            cur = []
    if len(cur) > 1:
        out.append(np.array(cur))
    return out


def clip_out(pts, inside):
    """The pieces of a polyline where inside(x, y) is False."""
    out, cur = [], []
    for p in np.asarray(pts, float):
        if not inside(p[0], p[1]):
            cur.append(p)
        elif cur:
            if len(cur) > 1:
                out.append(np.array(cur))
            cur = []
    if len(cur) > 1:
        out.append(np.array(cur))
    return out


def into(c, p, r=0.09, color="ink"):
    """A current into the page: a cross in a circle."""
    c.circle(p, r, color=color, width=style.CTRL, fill="white", layer=3)
    d = r * 0.62
    c.segment((p[0] - d, p[1] - d), (p[0] + d, p[1] + d), color=color, width=style.CTRL, layer=3)
    c.segment((p[0] - d, p[1] + d), (p[0] + d, p[1] - d), color=color, width=style.CTRL, layer=3)


def outof(c, p, r=0.09, color="ink"):
    """A current out of the page: a dot in a circle."""
    c.circle(p, r, color=color, width=style.CTRL, fill="white", layer=3)
    c.circle(p, r * 0.3, color=color, width=style.CTRL, fill=color, layer=3)


def magnet(c, x0, y0, x1, y1, north_up=True, labels=True, color="accent", k=0.55, layer=2):
    """A bar magnet seen from the side: the north half tinted in the accent, the south half white, with N and S."""
    ym = 0.5 * (y0 + y1)
    top, bot = (tint(color, k), "white") if north_up else ("white", tint(color, k))
    c.path([(x0, ym), (x1, ym), (x1, y1), (x0, y1)], color="ink", width=style.CTRL, closed=True, fill=top, layer=layer)
    c.path([(x0, y0), (x1, y0), (x1, ym), (x0, ym)], color="ink", width=style.CTRL, closed=True, fill=bot, layer=layer)
    if labels:
        c.label((0.5 * (x0 + x1), 0.5 * (ym + y1)), "N" if north_up else "S", pos="center", gap=0, math=False)
        c.label((0.5 * (x0 + x1), 0.5 * (ym + y0)), "S" if north_up else "N", pos="center", gap=0, math=False)


def magnet_h(c, x0, y0, x1, y1, north_right=True, labels=True, color="accent", k=0.55, layer=2):
    """A bar magnet lying along x: the north half tinted."""
    xm = 0.5 * (x0 + x1)
    right, left = (tint(color, k), "white") if north_right else ("white", tint(color, k))
    c.path([(xm, y0), (x1, y0), (x1, y1), (xm, y1)], color="ink", width=style.CTRL, closed=True, fill=right, layer=layer)
    c.path([(x0, y0), (xm, y0), (xm, y1), (x0, y1)], color="ink", width=style.CTRL, closed=True, fill=left, layer=layer)
    if labels:
        yy = 0.5 * (y0 + y1)
        c.label((0.5 * (xm + x1), yy), "N" if north_right else "S", pos="center", gap=0, math=False)
        c.label((0.5 * (x0 + xm), yy), "S" if north_right else "N", pos="center", gap=0, math=False)


def ellipse_pts(cx, cy, rx, ry, a0=0.0, a1=2 * math.pi, n=120):
    t = np.linspace(a0, a1, n)
    return np.column_stack([cx + rx * np.cos(t), cy + ry * np.sin(t)])


class FieldGrid:
    """B = (B_rho, B_z) of a flux function on a grid of the half plane, with bilinear interpolation, mirrored to
    x = -rho. inside(x, y) -> bool and mz give the magnetization (mu_0 M = mz inside) for H = B - mu_0 M."""

    def __init__(self, psi, rmax, zr, dr=0.01, inside=None, mz=1.0):
        self.rs = np.arange(dr / 2, rmax + dr, dr)
        self.zs = np.arange(zr[0], zr[1] + dr, dr)
        R, Z = np.meshgrid(self.rs, self.zs)
        self.br, self.bz = b_of(psi, R, Z, d=dr / 4)
        self.dr = dr
        self.inside = inside
        self.mz = mz

    def b(self, x, y):
        r = abs(x)
        i = (r - self.rs[0]) / self.dr
        j = (y - self.zs[0]) / self.dr
        if not (0 <= i < len(self.rs) - 1 and 0 <= j < len(self.zs) - 1):
            return float("nan"), float("nan")
        i0, j0 = int(i), int(j)
        fi, fj = i - i0, j - j0

        def lerp(A):
            return ((1 - fi) * (1 - fj) * A[j0, i0] + fi * (1 - fj) * A[j0, i0 + 1] + (1 - fi) * fj * A[j0 + 1, i0]
                    + fi * fj * A[j0 + 1, i0 + 1])
        return float(lerp(self.br)) * (1 if x >= 0 else -1), float(lerp(self.bz))

    def h(self, x, y):
        bx, bz = self.b(x, y)
        if self.inside is not None and self.inside(x, y):
            bz -= self.mz
        return bx, bz
