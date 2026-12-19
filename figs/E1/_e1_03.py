"""E1, Chapter 3: the shared physics and drawings of the figures of Gauss's law.

The fields are computed here, not drawn by hand. `field` adds the Coulomb fields of point charges in the plane of the
drawing, and `trace` follows a field line with fourth-order Runge-Kutta steps along E/|E|, as the program
`fieldlines` of the volume plan does. The lines leave each charge in a number in proportion to its size, so that a
count of lines through a closed curve is a count of flux. `crossings` counts the lines that cross a closed curve
outward and inward. `field3` adds the Coulomb fields of point charges in space, for the sums over many charges that
test the shell theorem. The graph box `Frame` follows the helper of Chapter 2.

The house style of the volume (docs/plan/volumes/E1.md, section 3.7): a positive charge in the accent with a "+", a
negative charge in ink with a "-", field lines in ink with arrowheads, a Gaussian surface dashed in the accent.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

from phb.figlib import style, tint

# The constants of the chapter, from constants.yaml (CODATA 2022)
EPS0 = 8.8541878188e-12        # F/m
K = 1 / (4 * math.pi * EPS0)  # N m^2/C^2, 8.988e9
GRAV = 6.67430e-11            # m^3 kg^-1 s^-2

# The Carnegie curve (refs/harrison2013.yaml): data/E1/carnegie-curve/extract/hourly.csv, written by fetch.py there.
_HERE = os.path.dirname(os.path.abspath(__file__))
CARNEGIE_FILE = os.path.join(_HERE, "..", "..", "data", "E1", "carnegie-curve", "extract", "hourly.csv")


def carnegie():
    """The hourly fair-weather field over the oceans (V/m): columns ut, table 5, annual fit, season min, season max."""
    with open(CARNEGIE_FILE) as f:
        rows = list(csv.reader(f))[1:]
    return np.array([[float(v) for v in r] for r in rows])


# ------------------------------------------------------------------------------------------ fields in the plane
def field(charges, p) -> np.ndarray:
    """The field at p of the point charges [(q, (x, y)), ...] in the plane, with k = 1 (the units of the drawing)."""
    p = np.asarray(p, float)
    e = np.zeros(2)
    for q, s in charges:
        r = p - np.asarray(s, float)
        d = math.hypot(*r)
        e += q * r / d**3
    return e


def _unit(cs, x, y, sign):
    ex = ey = 0.0
    for q, sx, sy in cs:
        dx, dy = x - sx, y - sy
        d2 = dx * dx + dy * dy
        f = q / (d2 * math.sqrt(d2))
        ex += f * dx
        ey += f * dy
    n = math.hypot(ex, ey)
    if n == 0:
        return None
    return sign * ex / n, sign * ey / n


def trace(charges, start, sign=1.0, box=(-5, 5, -5, 5), h=0.02, nmax=4000, stop=0.12):
    """A field line from start, along E (sign=1) or against it (sign=-1), by RK4 steps of dr/ds = E/|E|. It stops
    near another charge, outside the box, or after nmax steps. Returns the points and the index of the charge where
    it ended (or None)."""
    cs = [(float(q), float(s[0]), float(s[1])) for q, s in charges]
    x, y = float(start[0]), float(start[1])
    pts = [(x, y)]
    x0, x1, y0, y1 = box
    for n in range(nmax):
        dmin = min(math.hypot(x - sx, y - sy) for _, sx, sy in cs)
        hh = h * max(1.0, dmin)
        k1 = _unit(cs, x, y, sign)
        if k1 is None:
            break
        k2 = _unit(cs, x + 0.5 * hh * k1[0], y + 0.5 * hh * k1[1], sign)
        if k2 is None:
            break
        k3 = _unit(cs, x + 0.5 * hh * k2[0], y + 0.5 * hh * k2[1], sign)
        if k3 is None:
            break
        k4 = _unit(cs, x + hh * k3[0], y + hh * k3[1], sign)
        if k4 is None:
            break
        x += hh * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += hh * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        pts.append((x, y))
        if n > 2:
            for i, (q, sx, sy) in enumerate(cs):
                d = math.hypot(x - sx, y - sy)
                if d < stop:
                    pts.append((sx + 0.7 * stop * (x - sx) / d, sy + 0.7 * stop * (y - sy) / d))
                    return np.array(pts), i
        if not (x0 <= x <= x1 and y0 <= y <= y1):
            return np.array(pts), None
    return np.array(pts), None


def lines(charges, per_unit=8, box=(-5, 5, -5, 5), r0=0.12, h=0.02, offset=0.0, from_negative=None, nmax=4000):
    """The field lines of the charges: per_unit lines for each unit of |q|, from the positive charges along E. When
    the net charge is negative (or from_negative=True), the negative charges send lines back against E in the
    directions that no line from a positive charge reached. Returns a list of point arrays, each oriented along E."""
    out = []
    qpos = sum(q for q, _ in charges if q > 0)
    qneg = -sum(q for q, _ in charges if q < 0)
    arrived = {i: [] for i in range(len(charges))}
    for i, (q, s) in enumerate(charges):
        if q <= 0:
            continue
        n = int(round(per_unit * q))
        for j in range(n):
            a = 2 * math.pi * (j + 0.5 + offset) / n
            st = np.asarray(s, float) + r0 * np.array([math.cos(a), math.sin(a)])
            pts, end = trace(charges, st, 1.0, box, h, nmax, stop=r0)
            out.append(pts)
            if end is not None:
                arrived[end].append(pts[-2])
    if from_negative is None:
        from_negative = qneg > qpos + 1e-9 or qpos == 0
    if from_negative:
        for i, (q, s) in enumerate(charges):
            if q >= 0:
                continue
            n = int(round(per_unit * -q))
            got = [math.atan2(p[1] - s[1], p[0] - s[0]) for p in arrived[i]]
            for j in range(n):
                a = 2 * math.pi * (j + 0.5 + offset) / n
                if got and min(abs((a - g + math.pi) % (2 * math.pi) - math.pi) for g in got) < math.pi / n:
                    continue
                st = np.asarray(s, float) + r0 * np.array([math.cos(a), math.sin(a)])
                pts, _ = trace(charges, st, -1.0, box, h, nmax, stop=r0)
                out.append(pts[::-1])
    return out


def radial(center, n, r0, r1, offset=0.5):
    """The n straight field lines of one point charge from radius r0 to r1 (the lines of a single charge are rays)."""
    cx, cy = center
    out = []
    for j in range(n):
        a = 2 * math.pi * (j + offset) / n
        rr = np.linspace(r0, r1, max(2, int((r1 - r0) / 0.02)))
        out.append(np.stack([cx + rr * math.cos(a), cy + rr * math.sin(a)], axis=1))
    return out


def thin(pts, clip=None, step=0.03, margin=0.3):
    """The parts of a computed line inside the box clip (widened by margin), with points at least `step` apart."""
    pts = np.asarray(pts, float)
    inside = np.ones(len(pts), bool)
    if clip:
        x0, x1, y0, y1 = clip
        inside = ((pts[:, 0] > x0 - margin) & (pts[:, 0] < x1 + margin) & (pts[:, 1] > y0 - margin)
                  & (pts[:, 1] < y1 + margin))
    pieces, cur, last = [], [], None
    for i, p in enumerate(pts):
        if not inside[i]:
            if len(cur) > 1:
                pieces.append(np.array(cur))
            cur, last = [], None
            continue
        if last is None or math.dist(p, last) >= step or i == len(pts) - 1:
            cur.append(p)
            last = p
    if len(cur) > 1:
        pieces.append(np.array(cur))
    return pieces


def draw_lines(c, paths, color="ink", width=0.6, heads=(0.5,), clip=None):
    """Field lines, with an arrowhead at each fraction of `heads` of the length of the part inside the box clip."""
    for pts in paths:
        if len(pts) < 2:
            continue
        for piece in thin(pts, clip):
            c.path(piece, color=color, width=width)
        vis = thin(pts, clip, step=0.0, margin=0.0) if clip else [np.asarray(pts, float)]
        if not vis:
            continue
        part = max(vis, key=lambda v: float(np.hypot(*np.diff(v, axis=0).T).sum()))
        if len(part) < 2:
            continue
        if len(part) == 2:
            part = np.array([part[0] + f * (part[1] - part[0]) for f in np.linspace(0, 1, 11)])
        seg = np.hypot(*np.diff(part, axis=0).T)
        s = np.concatenate([[0], np.cumsum(seg)])
        total = s[-1]
        for f in heads:
            k = int(np.searchsorted(s, f * total))
            k = min(max(k, 1), len(part) - 2)
            p, q = part[k - 1], part[k + 1]
            m = part[k]
            d = (q - p) / max(math.hypot(*(q - p)), 1e-12)
            c.arrow(m - 0.06 * d, m + 0.06 * d, color=color, width=width)


def charge(c, p, q, r=0.14, label=None, pos="above right"):
    """A point charge: accent disc with + for q > 0, white disc with an ink - for q < 0; label is its name."""
    if q > 0:
        c.circle(p, r, color="accent", width=style.VECTOR, fill="accent", layer=3)
        c.label(p, "+", pos="center", color="white", gap=0)
    else:
        c.circle(p, r, color="ink", width=style.VECTOR, fill="white", layer=3)
        c.label(p, "-", pos="center", color="ink", gap=0)
    if label:
        c.label(p, label, pos=pos, gap=r * 28 + 2, halo=True)


# ------------------------------------------------------------------------------------------ closed curves and counts
def blob(center, r, bumps=(), n=360):
    """A closed curve r(a) = r (1 + sum of b cos(k a + phase)) round center, counterclockwise, as an (n, 2) array.
    bumps is a list of (b, k, phase)."""
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    rr = r * (1 + sum(b * np.cos(k * a + ph) for b, k, ph in bumps))
    return np.stack([center[0] + rr * np.cos(a), center[1] + rr * np.sin(a)], axis=1)


def _seg_cross(p, q, a, b):
    """The parameter t on pq where it crosses the segment ab, or None."""
    d1, d2 = q - p, b - a
    den = d1[0] * d2[1] - d1[1] * d2[0]
    if abs(den) < 1e-14:
        return None
    w = a - p
    t = (w[0] * d2[1] - w[1] * d2[0]) / den
    u = (w[0] * d1[1] - w[1] * d1[0]) / den
    if 0 <= t < 1 and 0 <= u < 1:
        return t
    return None


def crossings(paths, curve):
    """The number of crossings of the field lines (each oriented along E) through the closed counterclockwise curve:
    (out, in), and the points where they cross. A line that crosses outward counts in `out`."""
    curve = np.asarray(curve, float)
    m = len(curve)
    out, inn, pts_out, pts_in = 0, 0, [], []
    lo, hi = curve.min(axis=0), curve.max(axis=0)
    for path in paths:
        path = np.asarray(path, float)
        for i in range(len(path) - 1):
            p, q = path[i], path[i + 1]
            if max(p[0], q[0]) < lo[0] or min(p[0], q[0]) > hi[0] or max(p[1], q[1]) < lo[1] or \
                    min(p[1], q[1]) > hi[1]:
                continue
            for j in range(m):
                a, b = curve[j], curve[(j + 1) % m]
                t = _seg_cross(p, q, a, b)
                if t is None:
                    continue
                d = q - p
                tng = b - a
                outward = np.array([tng[1], -tng[0]])     # the right of a counterclockwise curve is outside
                x = p + t * d
                if d @ outward > 0:
                    out += 1
                    pts_out.append(x)
                else:
                    inn += 1
                    pts_in.append(x)
    return out, inn, pts_out, pts_in


def gauss_curve(c, pts, label=None, at=None, pos="above", color="accent", dash="dashed", width=style.VECTOR):
    """A closed Gaussian curve: dashed in the accent, with its name."""
    c.path(np.asarray(pts, float), color=color, width=width, dash=dash, closed=True)
    if label:
        c.label(at if at is not None else pts[0], label, pos=pos, color=color, halo=True)


# ------------------------------------------------------------------------------------------ fields in space
def fib_sphere(n, r=1.0):
    """n points spread evenly over the sphere of radius r (the Fibonacci lattice)."""
    i = np.arange(n) + 0.5
    z = 1 - 2 * i / n
    phi = math.pi * (1 + math.sqrt(5)) * i
    s = np.sqrt(1 - z * z)
    return r * np.stack([s * np.cos(phi), s * np.sin(phi), z], axis=1)


def field3(src, q, p):
    """The field at p (k = 1) of the point charges q (an array) at the points src (n, 3)."""
    d = np.asarray(p, float) - src
    r = np.sqrt((d * d).sum(axis=1))
    return ((q / r**3)[:, None] * d).sum(axis=0)


def shell_inside(z, eps, n=20000):
    """The field on the axis at height z (|z| < 1) inside a uniform shell of radius 1 and total charge 1, for a force
    of the form 1/r^(2 + eps) (k = 1): the integral over rings of the shell by the midpoint rule in cos(theta).
    For eps = 0 it is zero."""
    u = (np.arange(n) + 0.5) / n * 2 - 1     # cos(theta) of the rings, equal areas
    dq = 1.0 / n
    dz = z - u
    rho2 = 1 - u * u
    d = np.sqrt(dz * dz + rho2)
    return float((dq * dz / d ** (3 + eps)).sum())


# ------------------------------------------------------------------------------------------ space drawings
def circle3(center, r, normal, n=120):
    """The points of a circle in space round center, of radius r, in the plane with the given normal."""
    nrm = np.asarray(normal, float)
    nrm = nrm / np.linalg.norm(nrm)
    a = np.array([1.0, 0, 0]) if abs(nrm[0]) < 0.9 else np.array([0, 1.0, 0])
    u = np.cross(nrm, a)
    u /= np.linalg.norm(u)
    v = np.cross(nrm, u)
    t = np.linspace(0, 2 * math.pi, n + 1)
    return np.asarray(center, float) + r * (np.outer(np.cos(t), u) + np.outer(np.sin(t), v))


def draw3(c, pts, ref, color="ink", width=style.VECTOR, back="hidden", front="solid"):
    """A curve in space: the parts nearer the eye than the point ref solid, the parts behind it dashed (hidden)."""
    pts = np.asarray(pts, float)
    dref = float(c.camera.depth(np.asarray(ref, float)))
    near = c.camera.depth(pts) >= dref - 1e-9
    start = 0
    for i in range(1, len(pts) + 1):
        if i == len(pts) or near[i] != near[start]:
            piece = pts[start:min(i + 1, len(pts))]
            if len(piece) > 1:
                c.path(piece, color=color, width=width, dash=front if near[start] else back)
            start = i
    return pts


def sphere3(c, center, r, color="ink", width=style.VECTOR, dash="solid", equator=True):
    """A sphere: its outline (a circle on the page, the camera is orthographic) and its equator, the back half of
    the equator hidden."""
    p = c.P(np.asarray(center, float))
    c.circle(p, r, color=color, width=width, dash=dash)
    if equator:
        draw3(c, circle3(center, r, (0, 0, 1)), center, color=color, width=style.CTRL,
              back="hidden", front=dash if dash != "solid" else "solid")


def box3(lo, hi):
    """The six faces of the box lo..hi as lists of 4 corners, in the order -x, +x, -y, +y, -z, +z."""
    x0, y0, z0 = lo
    x1, y1, z1 = hi
    return [
        [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)],
        [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
        [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)],
        [(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)],
        [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)],
        [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
    ]


def box_edges(c, lo, hi, color="ink", width=style.VECTOR):
    """The twelve edges of a box, the edges hidden behind the box dashed."""
    x0, y0, z0 = lo
    x1, y1, z1 = hi
    corners = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    eye = c.camera.eye
    ctr = np.array([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    faces = box3(lo, hi)
    normals = [(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)]
    seen = [np.dot(n, eye) > 0 for n in normals]
    for a in corners:
        for b in corners:
            if a < b and sum(1 for i in range(3) if a[i] != b[i]) == 1:
                vis = False
                for f, s in zip(faces, seen):
                    if s and a in f and b in f:
                        vis = True
                c.path([a, b], color=color, width=width, dash="solid" if vis else "hidden")
    return ctr


# ------------------------------------------------------------------------------------------ graphs
def num(v: float, nd: int = 2) -> str:
    """A tick number with at most nd decimals, without trailing zeros."""
    t = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


class Frame:
    """A graph on a canvas: the data range xr x yr goes into the box (bx0, by0, bx1, by1) of the drawing."""

    def __init__(self, c, xr, yr, box):
        self.c, self.xr, self.yr, self.box = c, xr, yr, box
        self.kx = (box[2] - box[0]) / (xr[1] - xr[0])
        self.ky = (box[3] - box[1]) / (yr[1] - yr[0])

    def __call__(self, x, y):
        return (self.box[0] + (x - self.xr[0]) * self.kx, self.box[1] + (y - self.yr[0]) * self.ky)

    def pts(self, xs, ys):
        return [self(float(x), float(y)) for x, y in zip(xs, ys)]

    def curve(self, xs, ys, **kw):
        return self.c.curve(self.pts(xs, ys), **kw)

    def hline(self, y, color="light", width=style.GRID, dash="solid", x0=None, x1=None):
        x0 = self.xr[0] if x0 is None else x0
        x1 = self.xr[1] if x1 is None else x1
        self.c.path([self(x0, y), self(x1, y)], color=color, width=width, dash=dash, layer=0)

    def vline(self, x, color="light", width=style.GRID, dash="solid", y0=None, y1=None):
        y0 = self.yr[0] if y0 is None else y0
        y1 = self.yr[1] if y1 is None else y1
        self.c.path([self(x, y0), self(x, y1)], color=color, width=width, dash=dash, layer=0)

    def axes(self, xlabel="", ylabel="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, grid=True,
             over=0.4, nd=2, xaxis_at=None):
        c = self.c
        if grid:
            for x in xticks:
                self.vline(x)
            for y in yticks:
                self.hline(y)
        ya = self.yr[0] if xaxis_at is None else xaxis_at
        a, b = self(self.xr[0], ya), self(self.xr[1], ya)
        c.path([a, (b[0] + over, b[1])], color="ink", width=style.AXIS, arrow="->", layer=0)
        a, b = self(self.xr[0], self.yr[0]), self(self.xr[0], self.yr[1])
        c.path([a, (b[0], b[1] + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        for i, x in enumerate(xticks):
            p = self(x, ya)
            c.tick(p, (0, 1))
            lab = xticklabels[i] if xticklabels is not None else num(x, nd)
            if lab != "":
                c.label(p, lab, pos="below", gap=2.6, tick=True)
        for i, y in enumerate(yticks):
            p = self(self.xr[0], y)
            c.tick(p, (1, 0))
            lab = yticklabels[i] if yticklabels is not None else num(y, nd)
            if lab != "":
                c.label(p, lab, pos="left", gap=2.6, tick=True)
        if xlabel:
            p = self(self.xr[1], ya)
            c.label((p[0] + over, p[1]), xlabel, pos="right", gap=2)
        if ylabel:
            p = self(self.xr[0], self.yr[1])
            c.label((p[0], p[1] + over), ylabel, pos="right", gap=3)

    def mark(self, x, y, color="ink", hollow=False, r=1.8):
        self.c.point(self(x, y), color=color, r=r, hollow=hollow)

    def errbar(self, x, y, sy=0.0, color="ink", cap=2.2):
        c = self.c
        p, q = self(x, y - sy), self(x, y + sy)
        c.segment(p, q, color=color, width=style.CTRL)
        c.tick(p, (1, 0), length=cap, color=color)
        c.tick(q, (1, 0), length=cap, color=color)


def region_tint(k=0.85):
    return tint("accent", k)
