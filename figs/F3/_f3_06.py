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


# ------------------------------------------------------------------------------------------ the magnet-map lab
# lab:dvc-magnet-map, simulated readings. A disc magnet with m = 0.50 A m^2 (ex:dvc-dipole) lies on its edge with
# its north face to +x, centre at the origin. The sensor of the phone is moved over a grid of step 2 cm, x = 8 to
# 16 cm and y = -4 to 4 cm, in the plane of the centre of the magnet (layer "table", z = 0) and, with the magnet
# lifted on a block 2.0 cm high, 2.0 cm below its centre (layer "block", z = -2 cm). Each reading is the dipole
# field plus the field of the Earth, with the phone placed with a random error of 1.0 mm in x and y, turned by a
# random error of 0.5 degrees about z, and the noise 0.3 uT of the mean of each component; rounded to 0.1 uT. The
# Earth is the mean of four readings with no magnet, taken away from each reading.
LAB_K = 1e-7 * 0.50                          # T m^3, mu0 m/(4 pi)
LAB_H = 2.0                                  # cm, the step of the grid and the height of the block
LAB_XS = np.array([8.0, 10.0, 12.0, 14.0, 16.0])      # cm
LAB_YS = np.array([-4.0, -2.0, 0.0, 2.0, 4.0])        # cm
LAB_Z = {"table": 0.0, "block": -2.0}                 # cm, the sensor below the centre of the magnet
LAB_EARTH = np.array([18.4, -6.2, -43.7])             # uT, the field of the Earth in the axes of the phone
LAB_SN, LAB_SP, LAB_SA = 0.3, 0.10, math.radians(0.5)  # uT, cm, rad


def lab_dipole(x, y, z):
    """The field of the magnet in uT at (x, y, z) in cm, by eq:dvc-dipole with the moment along x."""
    x, y, z = x / 100, y / 100, z / 100
    r2 = x * x + y * y + z * z
    r5 = r2 * r2 * math.sqrt(r2)
    return 1e6 * LAB_K * np.array([3 * x * x - r2, 3 * x * y, 3 * x * z]) / r5


def magnet_lab(noise: bool = True):
    """The readings of the lab with the Earth taken away, {layer: B[j, i, component]} in uT (rounded to 0.1 uT),
    and the measured Earth. With noise=False, the exact dipole field at the grid points (not rounded)."""
    if not noise:
        return {L: np.array([[lab_dipole(x, y, z) for x in LAB_XS] for y in LAB_YS]) for L, z in LAB_Z.items()}, \
            LAB_EARTH.copy()
    rng = np.random.default_rng(6)

    def turn(b, a):
        c, s = math.cos(a), math.sin(a)
        return np.array([c * b[0] + s * b[1], -s * b[0] + c * b[1], b[2]])

    def read(x, y, z, magnet=True):
        dx, dy = rng.normal(0, LAB_SP, 2)
        a = rng.normal(0, LAB_SA)
        b = (lab_dipole(x + dx, y + dy, z) if magnet else 0) + LAB_EARTH
        return np.round(turn(b, a) + rng.normal(0, LAB_SN, 3), 1)

    raw = {L: np.array([[read(x, y, z) for x in LAB_XS] for y in LAB_YS]) for L, z in LAB_Z.items()}
    earth = np.round(np.mean([read(0, 0, 0, magnet=False) for _ in range(4)], axis=0), 1)
    return {L: np.round(raw[L] - earth, 1) for L in raw}, earth


def lab_estimates(G, h: float = LAB_H):
    """The three terms, the divergence and the curl (z) at the mid height z = -1 cm, at the 3 x 3 inner points
    [j, i] (y = -2, 0, 2; x = 10, 12, 14), in uT/cm: each in-plane term the mean of the two layers, dBz/dz from the
    two layers, and the curl the mean of the two layers."""
    T, B_ = G["table"], G["block"]

    def dx(g, c):
        return (g[1:-1, 2:, c] - g[1:-1, :-2, c]) / (2 * h)

    def dy(g, c):
        return (g[2:, 1:-1, c] - g[:-2, 1:-1, c]) / (2 * h)

    dxx = (dx(T, 0) + dx(B_, 0)) / 2
    dyy = (dy(T, 1) + dy(B_, 1)) / 2
    dzz = (T[1:-1, 1:-1, 2] - B_[1:-1, 1:-1, 2]) / h
    curl = (dx(T, 1) - dy(T, 0) + dx(B_, 1) - dy(B_, 0)) / 2
    return dxx, dyy, dzz, dxx + dyy + dzz, curl


def lab_sigma(G, h: float = LAB_H):
    """The error of one reading at each inner point, sqrt(0.3^2 + (0.1 cm |dBx/dx|)^2 + (0.0087 |B_h|)^2) in uT, with
    the noise, the placing to 0.1 cm along the largest gradient, and the turn of the phone by 0.5 degrees about z,
    which moves the horizontal part B_h of the whole reading, the Earth included (table layer), and
    the errors of the divergence, sqrt(5/2) sigma/h (eight readings with the factor 1/(4h) and two with 1/h), and of
    the curl, sigma/(sqrt(2) h) (eight readings with the factor 1/(4h)), in uT/cm."""
    dxx = lab_estimates(G, h)[0]
    b = np.linalg.norm(G["table"][1:-1, 1:-1, :2] + LAB_EARTH[:2], axis=2)
    s = np.sqrt(LAB_SN**2 + (LAB_SP * dxx) ** 2 + (LAB_SA * b) ** 2)
    return s, math.sqrt(2.5) * s / h, s / (math.sqrt(2) * h)


def lab_model(x: float, y: float, h: float = LAB_H):
    """The divergence and the curl (z) that the stencil of lab_estimates gives for the exact dipole field at (x, y)
    in cm, with the step h and the two layers at z = -1 - h/2 and -1 + h/2 cm, in uT/cm: the error of the grid,
    since the field has no divergence and no curl."""
    zt, zb = -1 + h / 2, -1 - h / 2
    f = lab_dipole
    dxx = sum(f(x + h, y, z)[0] - f(x - h, y, z)[0] for z in (zt, zb)) / (4 * h)
    dyy = sum(f(x, y + h, z)[1] - f(x, y - h, z)[1] for z in (zt, zb)) / (4 * h)
    dzz = (f(x, y, zt)[2] - f(x, y, zb)[2]) / h
    curl = sum(f(x + h, y, z)[1] - f(x - h, y, z)[1] - f(x, y + h, z)[0] + f(x, y - h, z)[0]
               for z in (zt, zb)) / (4 * h)
    return dxx + dyy + dzz, curl


assert abs(lab_model(12.0, 0.0)[0] + 1.47) < 0.005 and abs(lab_model(12.0, 0.0, 1.0)[0] + 0.376) < 0.0005
