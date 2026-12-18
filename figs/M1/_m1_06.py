"""M1, Chapter 6: the data and the shared drawings of the figures of Work and energy.

The data sets are printed here with their sources, so that each figure and the text use the same numbers. The graph
box `Frame` and the error bars follow the helper of Chapter 1 (_m1_01.py).
"""

import csv
import math
import os

from phb.figlib import style, tint

G = 9.81  # m/s^2, the value of g in the text and the figures of the chapter

# The first drop h (m) and the top speed v (km/h) of 14 steel roller coasters with a chain or cable lift, quoted from
# the Roller Coaster DataBase (refs/rcdb2026.yaml), page rcdb.com/<id>.htm, on 2026-12-17. `unit` is the unit in which
# RCDB stores the speed: the value in it is rounded to 1 mph or 1 km/h (0.1 mph for Hyperion), and the drop to 1 ft or
# 0.1 m. Coasters without a drop in RCDB (Behemoth, Expedition GeForce) are left out.
COASTERS = [
    # name, RCDB id, drop m, speed km/h, unit of the speed
    ("Fury 325", 12273, 97.5, 152.9, "mph"),
    ("Leviathan", 10108, 93.3, 148.1, "mph"),
    ("Steel Dragon 2000", 1173, 93.5, 152.9, "mph"),
    ("Millennium Force", 594, 91.4, 149.7, "mph"),
    ("Pantherian", 4520, 91.4, 144.8, "mph"),
    ("Orion", 11437, 91.4, 146.5, "mph"),
    ("Hyperion", 14462, 82.0, 142.0, "km/h"),
    ("Shambhala", 10239, 78.0, 134.0, "km/h"),
    ("Goliath", 615, 77.7, 136.8, "mph"),
    ("Silver Star", 1414, 67.0, 127.0, "km/h"),
    ("Thunder Dolphin", 1845, 66.5, 130.0, "km/h"),
    ("Big One", 775, 62.5, 119.1, "mph"),
    ("Steel Force", 276, 62.5, 120.7, "mph"),
    ("Magnum XL-200", 11, 59.3, 115.9, "mph"),
]


def coasters():
    """(h, sigma_h, v^2, sigma_v2) in m and m^2/s^2. The uncertainty is the rounding of RCDB: half a unit of the
    stored value, taken as a uniform interval (standard uncertainty = half width / sqrt 3)."""
    out = []
    for _, _, h, vk, unit in COASTERS:
        v = vk / 3.6
        half = (0.5 * 0.44704) if unit == "mph" else (0.5 / 3.6)
        sv = half / math.sqrt(3)
        sh = (0.5 * 0.3048) / math.sqrt(3)
        out.append((h, sh, v * v, 2 * v * sv))
    return out


# The crash pulse of NHTSA test 10146 (refs/nhtsa10146.yaml): data/M1/nhtsa-crash-pulse/extract/pulse.csv, four
# accelerometers on the rear seat cross member, CFC 60, 1 ms steps. Test mass 1719 kg, closing speed 57.09 km/h.
CRASH_MASS = 1719.0
CRASH_V0 = 57.09 / 3.6
_HERE = os.path.dirname(os.path.abspath(__file__))
CRASH_FILE = os.path.join(_HERE, "..", "..", "data", "M1", "nhtsa-crash-pulse", "extract", "pulse.csv")


def crash():
    """t (s) and the four channels a (m/s^2), as lists."""
    with open(CRASH_FILE) as f:
        rows = list(csv.reader(f))[1:]
    t = [float(r[0]) for r in rows]
    a = [[float(r[k]) for r in rows] for k in range(1, 5)]
    return t, a


def integrate(t, a, y0=0.0):
    """The running trapezoid integral of a(t) from t[0], plus y0."""
    out = [y0]
    for i in range(1, len(t)):
        out.append(out[-1] + 0.5 * (a[i] + a[i - 1]) * (t[i] - t[i - 1]))
    return out


def _num(v):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Frame:
    """A graph box on a canvas of equal aspect: the data range xr x yr is drawn in the box (bx0, by0, bx1, by1) of the
    drawing, so that several graphs and drawings can share one canvas."""

    def __init__(self, c, xr, yr, box):
        self.c, self.xr, self.yr, self.box = c, xr, yr, box
        self.kx = (box[2] - box[0]) / (xr[1] - xr[0])
        self.ky = (box[3] - box[1]) / (yr[1] - yr[0])

    def __call__(self, x, y):
        return (self.box[0] + (x - self.xr[0]) * self.kx, self.box[1] + (y - self.yr[0]) * self.ky)

    def pts(self, xs, ys):
        return [self(x, y) for x, y in zip(xs, ys)]

    def fn(self, f, x0, x1, n=200):
        return [self(x0 + (x1 - x0) * i / n, f(x0 + (x1 - x0) * i / n)) for i in range(n + 1)]

    def axes(self, xlabel="x", ylabel="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, grid=True,
             xat=0.0, yat=None, over=0.45, ticksize="footnotesize", ylabelpos="right"):
        c = self.c
        yat = self.xr[0] if yat is None else yat
        x0, x1 = self.xr
        y0, y1 = self.yr
        if grid:
            for x in xticks:
                c.path([self(x, y0), self(x, y1)], color="light", width=style.GRID, layer=0)
            for y in yticks:
                c.path([self(x0, y), self(x1, y)], color="light", width=style.GRID, layer=0)
        a, b = self(x0, xat), self(x1, xat)
        c.path([a, (b[0] + over, b[1])], color="ink", width=style.AXIS, arrow="->", layer=0)
        a, b = self(yat, y0), self(yat, y1)
        c.path([a, (b[0], b[1] + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        if xlabel:
            p = self(x1, xat)
            c.label((p[0] + over, p[1]), xlabel, pos="right", gap=2)
        if ylabel:
            p = self(yat, y1)
            c.label((p[0], p[1] + over), ylabel, pos=ylabelpos, gap=3)
        for i, x in enumerate(xticks):
            p = self(x, xat)
            c.tick(p, (0, 1))
            lab = xticklabels[i] if xticklabels else _num(x)
            if lab != "":
                c.label(p, lab, pos="below", size=ticksize, gap=2.6)
        for i, y in enumerate(yticks):
            p = self(yat, y)
            c.tick(p, (1, 0))
            lab = yticklabels[i] if yticklabels else _num(y)
            if lab != "":
                c.label(p, lab, pos="left", size=ticksize, gap=2.6)

    def errbar(self, x, y, sx=0.0, sy=0.0, color="ink", cap=2.2):
        c = self.c
        if sy:
            p, q = self(x, y - sy), self(x, y + sy)
            c.segment(p, q, color=color, width=style.CTRL)
            c.tick(p, (1, 0), length=cap, color=color)
            c.tick(q, (1, 0), length=cap, color=color)
        if sx:
            p, q = self(x - sx, y), self(x + sx, y)
            c.segment(p, q, color=color, width=style.CTRL)
            c.tick(p, (0, 1), length=cap, color=color)
            c.tick(q, (0, 1), length=cap, color=color)


# ---------------------------------------------------------------------------------------------- drawings
def ground(c, x0, x1, y=0.0, depth=0.18, step=0.22, color="muted"):
    """A fixed surface from x0 to x1 at height y, with short hatches below it."""
    c.segment((x0, y), (x1, y), color="ink", width=style.VECTOR)
    x = x0 + step / 2
    while x < x1:
        c.segment((x, y), (x - depth, y - depth), color=color, width=style.CONSTR)
        x += step


def slope_ground(c, p, q, depth=0.16, step=0.22, color="muted"):
    """A fixed straight surface from p to q, hatched on its right side when you walk from p to q."""
    c.segment(p, q, color="ink", width=style.VECTOR)
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = uy, -ux
    s = step / 2
    while s < L:
        a = (p[0] + ux * s, p[1] + uy * s)
        c.segment(a, (a[0] + depth * (nx - 0.5 * ux), a[1] + depth * (ny - 0.5 * uy)), color=color,
                  width=style.CONSTR)
        s += step


def wall(c, x, y0, y1, side="left", depth=0.18, step=0.22, color="muted"):
    """A fixed vertical wall at x, hatched on the given side."""
    c.segment((x, y0), (x, y1), color="ink", width=style.VECTOR)
    sgn = -1 if side == "left" else 1
    y = y0 + step / 2
    while y < y1:
        c.segment((x, y), (x + sgn * depth, y - depth), color=color, width=style.CONSTR)
        y += step


def box(c, x, y, w, h, angle=0.0, label=None, fill=None, color="ink"):
    """A block with its bottom centre at (x, y), turned by angle degrees. Returns its centre."""
    a = math.radians(angle)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy, ux
    pts = [(x - ux * w / 2, y - uy * w / 2), (x + ux * w / 2, y + uy * w / 2),
           (x + ux * w / 2 + vx * h, y + uy * w / 2 + vy * h), (x - ux * w / 2 + vx * h, y - uy * w / 2 + vy * h)]
    c.polygon(pts, fill=fill or tint("muted", 0.85), color=color, width=style.VECTOR)
    ctr = (x + vx * h / 2, y + vy * h / 2)
    if label:
        c.label(ctr, label, pos="center")
    return ctr


def spring(c, p, q, coils=7, width=0.2, lead=0.12, color="ink"):
    """A zigzag spring from p to q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    pts = [p, (p[0] + ux * lead, p[1] + uy * lead)]
    n = 2 * coils
    for i in range(n):
        s = lead + (L - 2 * lead) * (i + 0.5) / n
        k = width / 2 * (1 if i % 2 == 0 else -1)
        pts.append((p[0] + ux * s + nx * k, p[1] + uy * s + ny * k))
    pts += [(q[0] - ux * lead, q[1] - uy * lead), q]
    c.path(pts, color=color, width=style.VECTOR)


def force(c, p, v, label=None, pos="auto", color="accent", at=1.0):
    """A force arrow from the point p with the vector v (in the units of the drawing)."""
    q = (p[0] + v[0], p[1] + v[1])
    c.arrow(p, q, color=color, width=style.CURVE, label=label, pos=pos, at=at)


def dot(c, p, r=0.07, color="ink"):
    """A body drawn as a point for a free-body diagram."""
    c.circle(p, r, color=color, width=style.VECTOR, fill=tint(color, 0.2))


def bars(c, x0, y0, values, colors, labels, scale, w=0.22, gap=0.06, names_below=True, total=None):
    """Energy bars side by side from (x0, y0): one bar of height scale*value for each value. Returns the right end."""
    x = x0
    for v, col, lab in zip(values, colors, labels):
        if v > 1e-9:
            c.polygon([(x, y0), (x + w, y0), (x + w, y0 + scale * v), (x, y0 + scale * v)], fill=tint(col, 0.35),
                      color=col, width=style.CTRL)
        if names_below and lab:
            c.label((x + w / 2, y0), lab, pos="below", size="scriptsize", gap=1.5)
        x += w + gap
    c.segment((x0 - gap, y0), (x - gap + gap, y0), color="ink", width=style.AXIS)
    if total is not None:
        c.segment((x0 - gap, y0 + scale * total), (x, y0 + scale * total), color="muted", width=style.CONSTR,
                  dash="dashed")
    return x


def roots(f, a, b, n=2000):
    """The zeros of f on [a, b], found by a scan for a change of sign and bisection."""
    out = []
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    for x0, x1 in zip(xs, xs[1:]):
        f0, f1 = f(x0), f(x1)
        if f0 == 0:
            out.append(x0)
        elif f0 * f1 < 0:
            for _ in range(60):
                xm = 0.5 * (x0 + x1)
                if f(x0) * f(xm) <= 0:
                    x1 = xm
                else:
                    x0 = xm
            out.append(0.5 * (x0 + x1))
    return out
