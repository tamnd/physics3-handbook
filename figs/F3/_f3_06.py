"""F3, Chapter 6: the shared fields and tools of the figures of Divergence and curl.

The flows of the chapter, each computed from the same formula as the text:

- the uniform flow, the source c r and the sink -c r of fig:dvc-source-sink and ex:dvc-cloud;
- the vortex of eq:dvc-vortex, v = Gamma/(2 pi r) along the circles, and the rigid rotation Omega x r of ex:dvc-rigid;
- the shear v_x = s y of fig:dvc-paddle-wheel and ex:dvc-shear;
- the round hill of Chapter 5, h = h0 exp(-r^2/w^2) with h0 = 120 m and w = 400 m (ex:dvc-hill);
- the OSCAR currents of 2 July 2012 in data/F3/ocean-currents, with their vorticity and divergence by the central
  differences of eq:dvc-central (ex:dvc-eddy).

The tools: arrows on a grid, a line with an arrow head, a small paddle wheel with a mark on one vane and an arrow of
its turning, a small dashed box, and a scalar field as contour lines by marching squares.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

from phb.figlib import style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
OSCAR_CSV = os.path.join(HERE, "..", "..", "data", "F3", "ocean-currents", "extract", "oscar-gulf-stream.csv")


# ------------------------------------------------------------------------------------------ the flows
def uniform(x, y, u=1.0, ang=0.0):
    return np.array([u * math.cos(ang), u * math.sin(ang)])


def source(x, y, c=1.0, x0=0.0, y0=0.0):
    return np.array([c * (x - x0), c * (y - y0)])


def vortex(x, y, gamma=2.0 * math.pi, x0=0.0, y0=0.0):
    """The vortex of eq:dvc-vortex: speed gamma/(2 pi r), counterclockwise."""
    dx, dy = x - x0, y - y0
    r2 = max(dx * dx + dy * dy, 1e-12)
    k = gamma / (2 * math.pi * r2)
    return np.array([-k * dy, k * dx])


def rigid(x, y, omega=1.0):
    return np.array([-omega * y, omega * x])


def shear(x, y, s=1.0):
    return np.array([s * y, 0.0])


def div2(field, x, y, h=1e-5):
    """The divergence of a plane field by central differences."""
    return ((field(x + h, y)[0] - field(x - h, y)[0]) + (field(x, y + h)[1] - field(x, y - h)[1])) / (2 * h)


def curl2(field, x, y, h=1e-5):
    """The z component of the curl of a plane field by central differences."""
    return ((field(x + h, y)[1] - field(x - h, y)[1]) - (field(x, y + h)[0] - field(x, y - h)[0])) / (2 * h)


assert abs(div2(lambda x, y: source(x, y, 0.5), 0.3, -0.2) - 1.0) < 1e-6
assert abs(curl2(rigid, 0.4, 0.1) - 2.0) < 1e-6 and abs(curl2(vortex, 0.7, 0.4)) < 1e-4
assert abs(curl2(shear, 0.2, 0.3) + 1.0) < 1e-6

H0, W = 120.0, 400.0                       # m, the round hill of Chapter 5


def hill(x, y):
    return H0 * math.exp(-(x * x + y * y) / W**2)


def hill_laplacian(r):
    """The Laplacian of the round hill at the distance r from its top, in 1/m: (4 h0/w^2)(r^2/w^2 - 1) exp(-r^2/w^2)."""
    return 4 * H0 / W**2 * (r * r / W**2 - 1) * math.exp(-r * r / W**2)


assert abs(hill_laplacian(0.0) + 3.000e-3) < 1e-9
assert abs(hill_laplacian(math.hypot(200.0, 300.0)) + 2.496e-4) < 5e-8


# ------------------------------------------------------------------------------------------ drawing tools
def arrow_grid(c, field, xs, ys, scale: float, cap: float, color: str = "ink", skip=lambda x, y: False,
               width: float = style.VECTOR, least: float = 0.0, centred: bool = True):
    """Arrows of the field at the grid points, with the length scale*|F| cut at cap, each centred on its point (or
    starting at it). An arrow shorter than `least` is left out (it would be only a head)."""
    for x in xs:
        for y in ys:
            if skip(x, y):
                continue
            e = np.asarray(field(x, y), float)
            n = math.hypot(*e)
            if n < 1e-12:
                continue
            L = min(scale * n, cap)
            if L < least:
                continue
            d = e / n * L
            p0 = np.array([x, y]) - (d / 2 if centred else 0)
            c.path([p0, p0 + d], color=color, width=width, arrow="->")


def line_with_arrow(c, pts, color: str = "accent", width: float = style.VECTOR, at: float = 0.5,
                    head: float = 0.04):
    """A line with an arrow head at the fraction `at` of its length."""
    pts = np.asarray(pts, float)
    if len(pts) < 2:
        return
    c.path(pts, color=color, width=width)
    if len(pts) > 4:
        s = np.cumsum(np.r_[0, np.hypot(*np.diff(pts, axis=0).T)])
        i = min(max(int(np.searchsorted(s, at * s[-1])), 1), len(pts) - 2)
        d = pts[i + 1] - pts[i - 1]
        d = d / max(math.hypot(*d), 1e-12) * head
        c.path([pts[i] - d, pts[i] + d], color=color, width=width, arrow="->")


def paddle(c, p, r: float, angle: float = 0.0, color: str = "ink", mark: str | None = "accent",
           width: float = style.VECTOR):
    """A small paddle wheel seen from above: four vanes of length r at right angles, turned by `angle` degrees, with
    a hub. The first vane (at `angle`) is drawn in the colour `mark` so that its turning can be followed."""
    p = np.asarray(p, float)
    for k in range(4):
        a = math.radians(angle + 90 * k)
        u = np.array([math.cos(a), math.sin(a)])
        n = np.array([-u[1], u[0]])
        col = mark if (k == 0 and mark) else color
        tip = p + r * u
        c.path([p, tip], color=col, width=width)
        c.path([tip - 0.28 * r * n, tip + 0.28 * r * n], color=col, width=style.CURVE)
    c.circle(p, 0.12 * r, color=color, width=style.AXIS, fill="white")


def turn(c, p, r: float, sense: int, a0: float = 30.0, span: float = 110.0, color: str = "accent",
         width: float = style.VECTOR):
    """An arc of radius r round p with an arrow head: counterclockwise for sense = +1, clockwise for -1."""
    p = np.asarray(p, float)
    a = np.radians(np.linspace(a0, a0 + span, 40))
    pts = np.stack([p[0] + r * np.cos(a), p[1] + r * np.sin(a)], axis=1)
    c.path(pts if sense > 0 else pts[::-1], color=color, width=width, arrow="->")


def box(c, centre, s: float, color: str = "ink", dash: str = "dashed", width: float = style.CTRL):
    """A small square box of side s, drawn dashed."""
    x, y = centre
    h = s / 2
    c.path([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], color=color, closed=True, dash=dash,
           width=width)


def contour_grid(xs, ys, F, level: float) -> list[np.ndarray]:
    """The curves F = level of a grid (F[j, i] at (xs[i], ys[j])) by marching squares, joined into polylines."""
    G = F - level
    segs = []

    def cross(pa, pb, fa, fb):
        t = fa / (fa - fb)
        return (pa[0] + t * (pb[0] - pa[0]), pa[1] + t * (pb[1] - pa[1]))

    neg = G < 0
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            s = neg[j, i] + neg[j, i + 1] + neg[j + 1, i + 1] + neg[j + 1, i]
            if s == 0 or s == 4:
                continue
            v = [G[j, i], G[j, i + 1], G[j + 1, i + 1], G[j + 1, i]]
            if any(np.isnan(v)):
                continue
            ps = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]
            hits = [cross(ps[k], ps[(k + 1) % 4], v[k], v[(k + 1) % 4]) for k in range(4)
                    if (v[k] < 0) != (v[(k + 1) % 4] < 0)]
            if len(hits) == 2:
                if math.dist(hits[0], hits[1]) > 1e-12:
                    segs.append((hits[0], hits[1]))
            elif len(hits) == 4:
                if ((sum(v) / 4) < 0) == (v[0] < 0):
                    segs += [(hits[0], hits[1]), (hits[2], hits[3])]
                else:
                    segs += [(hits[0], hits[3]), (hits[1], hits[2])]
    return ph._join(segs)


def trace(field, start, box, h: float = 0.01, nmax: int = 4000, sign: float = 1.0, stop=lambda p: False):
    """A field line of field(x, y) from start by RK4 steps of length h along F/|F|, until it leaves the box (x0, x1,
    y0, y1), meets stop(p), or reaches a point where the field is zero."""
    def f(p):
        e = np.asarray(field(p[0], p[1]), float)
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


# ------------------------------------------------------------------------------------------ the OSCAR currents
STEP = 1.0 / 3.0                            # degrees, the step of the OSCAR grid
R_MEAN = 6.3710087714e6                     # m, the mean radius of the Earth (R_E_mean of constants.yaml)
OMEGA = 7.2921e-5                           # rad/s, the turning of the Earth (ex:dvc-rigid)


def oscar():
    """The currents of data/F3/ocean-currents: lat (ascending), lon (ascending, degrees east, negative to the west),
    U and V [j, i] in m/s with NaN on land, the steps dx[j] and dy in metres, and the vorticity zeta and the
    divergence div [j, i] in 1/s by the central differences of eq:dvc-central (NaN on the edge and next to land)."""
    lats, lons, rows = set(), set(), []
    with open(OSCAR_CSV, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            la, lo = float(r["lat_deg"]), float(r["lon_deg"])
            lats.add(la)
            lons.add(lo)
            rows.append((la, lo, r["u_m_per_s"], r["v_m_per_s"]))
    lat, lon = np.array(sorted(lats)), np.array(sorted(lons))
    U = np.full((len(lat), len(lon)), np.nan)
    V = U.copy()
    jl = {round(v, 4): j for j, v in enumerate(lat)}
    il = {round(v, 4): i for i, v in enumerate(lon)}
    for la, lo, u, v in rows:
        if u.strip() and v.strip():
            U[jl[round(la, 4)], il[round(lo, 4)]] = float(u)
            V[jl[round(la, 4)], il[round(lo, 4)]] = float(v)
    d = math.radians(STEP)
    dy = R_MEAN * d
    dx = R_MEAN * np.cos(np.radians(lat)) * d
    zeta = np.full_like(U, np.nan)
    div = zeta.copy()
    zeta[1:-1, 1:-1] = ((V[1:-1, 2:] - V[1:-1, :-2]) / (2 * dx[1:-1, None])
                        - (U[2:, 1:-1] - U[:-2, 1:-1]) / (2 * dy))
    div[1:-1, 1:-1] = ((U[1:-1, 2:] - U[1:-1, :-2]) / (2 * dx[1:-1, None])
                       + (V[2:, 1:-1] - V[:-2, 1:-1]) / (2 * dy))
    return lat, lon, U, V, dx, dy, zeta, div


EDDY = (36.3333, -62.3333)                 # the centre of the eddy of ex:dvc-eddy
