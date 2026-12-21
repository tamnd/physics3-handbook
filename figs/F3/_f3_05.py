"""F3, Chapter 5: the shared fields and tools of the figures of Fields and the gradient.

The fields of the chapter, each computed from the same formula as the text:

- the room of the opening (fig:grd-opening), 5.0 m by 4.0 m, with a heater at the left wall and a window in the
  middle of the right wall: T = 19 - 0.8 (x - 2.5) + 6.2 exp(-((x - 0.15)^2 + (y - 2)^2)/1.0)
  - 4 exp(-((x - 5)^2/0.6 + (y - 2)^2/2.0)) in degrees C; about 27 C at the heater, 13 C at the window and 19 C in the middle (asserted);
- the round hill of ex:grd-hill-slopes and ex:grd-steepest-climb, h = h0 exp(-(x^2 + y^2)/w^2) with h0 = 120 m and
  w = 400 m, and its point P = (200 m, 300 m): h = 53.25 m, grad h = (-0.1331, -0.1997) (asserted);
- the hill of the Predict (fig:grd-predict and exr:grd-predict-check), h = 100 exp(-(x^2/600^2 + y^2/300^2)) m, with
  A = (0, 250), B = (500, 0) and C = (60, 30) m;
- a long hill with two tops (fig:grd-gradient-map and fig:grd-fall-lines).

The tools: a scalar field as grey bands (darker is larger) with contour lines, never a rainbow; the gradient by central
differences; a field line by RK4; an arrow grid; a surface in space by the painter's method; and the SRTM heights of
data/F3/elevation-hill.
"""

from __future__ import annotations

import math
import os

import numpy as np

from phb.figlib import BACK, style, tint
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
HILL_CSV = os.path.join(HERE, "..", "..", "data", "F3", "elevation-hill", "extract", "hill.csv")


# ------------------------------------------------------------------------------------------ the fields
def room(x, y):
    """The temperature of the room of the opening, in degrees C, x and y in metres."""
    return (19 - 0.8 * (x - 2.5) + 6.2 * math.exp(-((x - 0.15) ** 2 + (y - 2) ** 2) / 1.0)
            - 4 * math.exp(-((x - 5) ** 2 / 0.6 + (y - 2) ** 2 / 2.0)))


ROOM_BOX = (0.0, 5.0, 0.0, 4.0)
assert round(room(0.0, 2.0)) == 27 and round(room(5.0, 2.0)) == 13 and round(room(2.5, 2.0)) == 19

H0, W = 120.0, 400.0                       # m, the round hill
P_HILL = (200.0, 300.0)                    # m, the point P of the examples


def hill(x, y):
    return H0 * math.exp(-(x * x + y * y) / W**2)


def hill_grad(x, y):
    h = hill(x, y)
    return np.array([-2 * x / W**2 * h, -2 * y / W**2 * h])


assert abs(hill(*P_HILL) - 53.25) < 0.005
assert np.allclose(hill_grad(*P_HILL), (-0.1331, -0.1997), atol=5e-5)

PA, PB = 600.0, 300.0                      # m, the half widths of the hill of the Predict along x and y
PRED = {"A": (0.0, 250.0), "B": (500.0, 0.0), "C": (60.0, 30.0)}


def predict(x, y):
    return 100.0 * math.exp(-(x * x / PA**2 + y * y / PB**2))


def two_tops(x, y):
    """A long hill with two tops, in metres: a high top at (250, 50) and a lower one at (-330, -60)."""
    return (100 * math.exp(-((x - 250) ** 2 + (y - 50) ** 2) / 320**2)
            + 75 * math.exp(-((x + 330) ** 2 / 300**2 + (y + 60) ** 2 / 240**2)))


# ------------------------------------------------------------------------------------------ calculus
def grad(f, x: float, y: float, h: float = 1e-4) -> np.ndarray:
    """The gradient of f at (x, y) by central differences (h relative to the size of the numbers)."""
    hx = h * max(1.0, abs(x))
    hy = h * max(1.0, abs(y))
    return np.array([(f(x + hx, y) - f(x - hx, y)) / (2 * hx), (f(x, y + hy) - f(x, y - hy)) / (2 * hy)])


def trace(field, start, box, stop=lambda p: False, h: float = 0.01, nmax: int = 4000, sign: float = 1.0,
          least: float = 1e-9):
    """A field line of field(x, y) -> (Fx, Fy) from start, along the field (sign 1) or against it, by RK4 steps of
    length h along F/|F|. It ends outside the box, where stop(p) is true, or where |F| < least."""
    def f(p):
        e = np.asarray(field(p[0], p[1]), float)
        n = math.hypot(*e)
        return None if n < least else sign * e / n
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


def line_with_arrow(c, pts, color: str = "accent", width: float = style.VECTOR, at: float = 0.5,
                    head: float = 0.04):
    """A line with an arrow head at the fraction `at` of its length; head is the half length of the short piece that
    carries the head, in the units of the drawing."""
    if len(pts) < 2:
        return
    c.path(pts, color=color, width=width)
    if len(pts) > 4:
        s = np.cumsum(np.r_[0, np.hypot(*np.diff(pts, axis=0).T)])
        i = min(max(int(np.searchsorted(s, at * s[-1])), 1), len(pts) - 2)
        d = pts[i + 1] - pts[i - 1]
        d = d / max(math.hypot(*d), 1e-12) * head
        c.path([pts[i] - d, pts[i] + d], color=color, width=width, arrow="->")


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


# ------------------------------------------------------------------------------------------ maps in grey
def sample(f, box, n: int = 120):
    """The values of f on a grid of (n + 1) x (n + 1) points over the box: xs, ys and F[j, i] = f(xs[i], ys[j])."""
    x0, x1, y0, y1 = box
    xs = np.linspace(x0, x1, n + 1)
    ys = np.linspace(y0, y1, n + 1)
    return xs, ys, np.array([[f(x, y) for x in xs] for y in ys], float)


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


def _value(xs, ys, F, p) -> float:
    """F at the point p by bilinear interpolation, with p moved into the grid."""
    u = np.clip((p[0] - xs[0]) / (xs[1] - xs[0]), 0, len(xs) - 1.000001)
    w = np.clip((p[1] - ys[0]) / (ys[1] - ys[0]), 0, len(ys) - 1.000001)
    i, j = int(u), int(w)
    a, b = u - i, w - j
    return float((1 - a) * (1 - b) * F[j, i] + a * (1 - b) * F[j, i + 1] + (1 - a) * b * F[j + 1, i]
                 + a * b * F[j + 1, i + 1])


def band_tints(n: int, light: float = 0.95, dark: float = 0.55) -> list[str]:
    """The n + 1 grey tints of the bands below, between and above n levels, from light to dark."""
    return [tint("ink", light + (dark - light) * k / n) for k in range(n + 1)]


def shade(c, grid, levels, light: float = 0.95, dark: float = 0.55, lines: bool = True,
          line: str = "muted", width: float = style.CTRL, dash: str = "solid"):
    """A scalar field as grey bands between the levels (darker is larger), with its contour lines on top.

    grid is (xs, ys, F) from sample(). Each band {F >= level} is filled as closed loops: the grid gets a ring of very
    low values one step outside, so that each loop closes along the edge of the box. A loop that has the low values
    on its inside is a hole (a pit of the field) and is filled with the tint of the band below. Gives back the
    contour lines of each level."""
    xs, ys, F = grid
    levels = sorted(levels)
    tints = band_tints(len(levels), light, dark)
    x0, x1, y0, y1 = xs[0], xs[-1], ys[0], ys[-1]
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, closed=True, fill=tints[0], layer=BACK)
    dx, dy = xs[1] - xs[0], ys[1] - ys[0]
    xp = np.r_[x0 - dx, xs, x1 + dx]
    yp = np.r_[y0 - dy, ys, y1 + dy]
    low = float(np.nanmin(F)) - 1e6
    Fp = np.full((len(yp), len(xp)), low)
    Fp[1:-1, 1:-1] = F
    out = {}
    for k, lev in enumerate(levels):
        for loop in contour_grid(xp, yp, Fp, lev):
            loop = np.column_stack([np.clip(loop[:, 0], x0, x1), np.clip(loop[:, 1], y0, y1)])
            if len(loop) < 4:
                continue
            area = 0.5 * float(np.sum(loop[:-1, 0] * loop[1:, 1] - loop[1:, 0] * loop[:-1, 1]))
            if abs(area) < 1e-12 * (x1 - x0) * (y1 - y0):
                continue
            # the side of the loop with the higher values: test a point a little to the left of its longest edge
            seg = np.diff(loop, axis=0)
            m = int(np.argmax(np.hypot(seg[:, 0], seg[:, 1])))
            t = seg[m] / max(math.hypot(*seg[m]), 1e-300)
            left = np.array([-t[1], t[0]])
            inside = left if area > 0 else -left
            q = 0.5 * (loop[m] + loop[m + 1]) + inside * 0.25 * min(dx, dy)
            hole = _value(xs, ys, F, q) < lev
            c.path(loop, color=None, closed=True, fill=tints[k] if hole else tints[k + 1], layer=BACK)
        out[lev] = contour_grid(xs, ys, F, lev)
        if lines:
            for pts in out[lev]:
                if len(pts) > 1:
                    c.path(pts, color=line, width=width, dash=dash)
    return out


def contours(c, grid, levels, color: str = "muted", width: float = style.CTRL, dash: str = "solid"):
    """The contour lines of a grid at the levels, with no shading. Gives back the lines of each level."""
    xs, ys, F = grid
    out = {}
    for lev in levels:
        out[lev] = contour_grid(xs, ys, F, lev)
        for pts in out[lev]:
            if len(pts) > 1:
                c.path(pts, color=color, width=width, dash=dash)
    return out


def level_label(c, lines, text: str, near, size: str = "scriptsize", color: str = "mutedtext"):
    """The value of a contour line, on a halo at the point of the line nearest to `near`."""
    best = None
    for pts in lines:
        d = np.hypot(pts[:, 0] - near[0], pts[:, 1] - near[1])
        i = int(np.argmin(d))
        if best is None or d[i] < best[0]:
            best = (d[i], pts[i])
    if best is not None:
        c.label(best[1], text, pos="center", size=size, color=color, halo=True)


# ------------------------------------------------------------------------------------------ surfaces in space
def surface(c, cells, line: str = "ink", width: float = 0.35, fill: str = "white"):
    """Draw the quadrilateral cells [[p0, p1, p2, p3], ...] of a surface in space (3D points) from back to front, each
    filled so that it covers what lies behind it. c must have a camera (figure(..., view=...))."""
    cam = c.camera
    order = sorted(cells, key=lambda q: float(np.mean([cam.depth(p) for p in q])))
    for q in order:
        c.path(q, color=line, width=width, closed=True, fill=fill)


# ------------------------------------------------------------------------------------------ the SRTM hill
DX, DY = 30.280, 30.887                    # m, the steps of the grid from west to east and from south to north


def srtm():
    """The heights of data/F3/elevation-hill as an array H[j, i] with row j = 0 at the SOUTH edge (so that y grows
    with j), and the coordinates xs, ys in metres from the top of the hill (x to the east, y to the north)."""
    rows = []
    with open(HILL_CSV, encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("#") and line.strip():
                rows.append([int(v) for v in line.split(",")])
    H = np.array(rows[::-1], float)
    j0, i0 = np.unravel_index(int(np.argmax(H)), H.shape)
    xs = (np.arange(H.shape[1]) - i0) * DX
    ys = (np.arange(H.shape[0]) - j0) * DY
    return xs, ys, H


def central(H, j: int, i: int, k: int = 1) -> np.ndarray:
    """The gradient of the grid (row j from the south) at (j, i) by central differences with a step of k points."""
    return np.array([(H[j, i + k] - H[j, i - k]) / (2 * k * DX), (H[j + k, i] - H[j - k, i]) / (2 * k * DY)])
