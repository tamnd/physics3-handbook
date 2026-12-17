"""M1, Chapter 4: the data, the models and the shared drawings of the figures of Forces of the everyday world.

The forces have one colour each in every figure of the chapter, so that a reader can follow a force from one diagram to
the next: weight in the first series colour, the normal force in the third, friction in the second, tension and spring
forces in the fourth, drag in the fifth, and a push of a hand in ink. These figures use the series colours, never the
accent.

The data sets are printed here with their sources, so that each figure and the text use the same numbers. A record
that is drawn from a model (a "simulated run") says so in its docstring and in the caption of its figure.
"""

import math

from phb.figlib import style, tint

G = 9.81  # m/s^2, the value of g in the worked examples and the model figures of the chapter

# The colour of each kind of force.
WEIGHT, NORMAL, FRICTION, TENSION, DRAG, PUSH = "series1", "series3", "series2", "series4", "series5", "ink"
BODY = tint("ink", 0.86)       # the light grey fill of a block, a book or a body
BODY2 = tint("ink", 0.72)      # a second, darker grey
GROUND = "muted"

# Air at 20 degC and 1013.25 hPa: density from p/(R_s T) with R_s = 287.05 J/(kg K), and the dynamic viscosity from
# the Sutherland formula of the US Standard Atmosphere 1976 (refs/nasa1976.yaml). Water at 20 degC: 998.2 kg/m^3.
RHO_AIR = 1.204
ETA_AIR = 1.813e-5
RHO_WATER = 998.2

# Gunn and Kinzer 1949 (refs/gunn1949.yaml), Table 2: the terminal speed of water drops of distilled water in still
# air at 1013 hPa, 20 degC and 50 per cent relative humidity. Diameter in mm (the diameter of the sphere of the same
# volume), speed in m/s. The paper gives an accuracy better than 0.7 per cent for each speed; the figures draw an
# error bar of 0.7 per cent.
GK_D = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4,
        3.6, 3.8, 4.0, 4.2, 4.4, 4.6, 4.8, 5.0, 5.2, 5.4, 5.6, 5.8]
GK_V = [0.27, 0.72, 1.17, 1.62, 2.06, 2.47, 2.87, 3.27, 3.67, 4.03, 4.64, 5.17, 5.65, 6.09, 6.49, 6.90, 7.27, 7.57,
        7.82, 8.06, 8.26, 8.44, 8.60, 8.72, 8.83, 8.92, 8.98, 9.03, 9.07, 9.09, 9.12, 9.14, 9.16, 9.17]
GK_REL = 0.007
assert len(GK_D) == len(GK_V) == 34


def stokes_v(d_mm):
    """The terminal speed (m/s) of a water sphere of diameter d_mm in air with linear (Stokes) drag 3 pi eta d v."""
    d = d_mm * 1e-3
    return (RHO_WATER - RHO_AIR) * G * d * d / (18 * ETA_AIR)


def quad_v(d_mm, cd=0.5):
    """The terminal speed (m/s) of a water sphere of diameter d_mm with quadratic drag 1/2 C_D rho A v^2."""
    d = d_mm * 1e-3
    return math.sqrt(4 * RHO_WATER * G * d / (3 * RHO_AIR * cd))


# The coffee filters of the Predict question and of lab:coffee-filters, as a model: each filter has a mass of 1.0 g, and
# the stack has C_D A = 0.0135 m^2 (the drag area of a filter of base 6 cm with a fluted side). With quadratic drag the
# terminal speed of n nested filters is v_t = sqrt(2 n m g / (rho C_D A)), so v_t grows as sqrt(n).
FILTER_M = 1.0e-3
FILTER_CDA = 0.0135


def filter_vt(n):
    return math.sqrt(2 * n * FILTER_M * G / (RHO_AIR * FILTER_CDA))


def fall_time(vt, h):
    """The time to fall a height h from rest with quadratic drag: y = (vt^2/g) ln cosh(g t / vt)."""
    return vt / G * math.acosh(math.exp(G * h / vt ** 2))


def tanh_v(vt, t):
    return vt * math.tanh(G * t / vt)


def tanh_y(vt, t):
    return vt * vt / G * math.log(math.cosh(G * t / vt))


assert abs(filter_vt(1) - 1.0987) < 1e-3 and abs(fall_time(filter_vt(1), 2.0) - 1.898) < 1e-3
assert abs(fall_time(filter_vt(4), 2.0) - 1.065) < 1e-3


# A seeded generator of small noise for the simulated runs, so that each build draws the same points.
class Noise:
    def __init__(self, seed):
        self.s = seed

    def uniform(self):
        self.s = (1103515245 * self.s + 12345) % 2 ** 31
        return self.s / 2 ** 31

    def normal(self, sd=1.0):
        u1, u2 = max(self.uniform(), 1e-12), self.uniform()
        return sd * math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)


def wfit(x, y, s):
    """The weighted least-squares line y = m x + c, with the standard uncertainties of m and c, and chi-square."""
    w = [1 / v ** 2 for v in s]
    S, Sx, Sy = sum(w), sum(a * b for a, b in zip(w, x)), sum(a * b for a, b in zip(w, y))
    Sxx = sum(a * b * b for a, b in zip(w, x))
    Sxy = sum(a * b * c for a, b, c in zip(w, x, y))
    d = S * Sxx - Sx * Sx
    m = (S * Sxy - Sx * Sy) / d
    c = (Sxx * Sy - Sx * Sxy) / d
    chi2 = sum(a * (yy - m * xx - c) ** 2 for a, xx, yy in zip(w, x, y))
    return m, c, math.sqrt(S / d), math.sqrt(Sxx / d), chi2


def lfit(x, y):
    """The ordinary least-squares line y = m x + c, with the uncertainties from the scatter (n - 2 degrees)."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    m = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx
    c = my - m * mx
    s2 = sum((b - m * a - c) ** 2 for a, b in zip(x, y)) / (n - 2)
    return m, c, math.sqrt(s2 / sxx), math.sqrt(s2 * (1 / n + mx * mx / sxx))


# ---------------------------------------------------------------------------------------------- geometry
def rot(v, deg):
    a = math.radians(deg)
    return (v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))


def add(p, *vs):
    x, y = p
    for v in vs:
        x, y = x + v[0], y + v[1]
    return (x, y)


def mul(k, v):
    return (k * v[0], k * v[1])


def polar(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


# ---------------------------------------------------------------------------------------------- drawings
def force(c, p, v, label=None, color=PUSH, pos="auto", at=1.0, dash="solid"):
    """A force arrow from the point p along v (in the units of the drawing), with its label near the tip."""
    q = add(p, v)
    c.arrow(p, q, color=color, width=style.CURVE, label=label, pos=pos, at=at, dash=dash)
    return q


def ground(c, x0, x1, y=0.0, step=0.3, depth=0.22, color=GROUND):
    """A level surface from x0 to x1 at height y, with short hatch strokes below it."""
    c.segment((x0, y), (x1, y), color="ink", width=style.VECTOR)
    x = x0 + step / 2
    while x < x1:
        c.segment((x, y), (x - depth, y - depth), color=color, width=style.CONSTR)
        x += step


def slope_line(c, p, length, deg, step=0.3, depth=0.22, color=GROUND):
    """A surface that rises at deg degrees from p, with hatch strokes on its lower side; gives the far end."""
    u = polar(1, deg)
    n = rot(u, -90)
    q = add(p, mul(length, u))
    c.segment(p, q, color="ink", width=style.VECTOR)
    s = step / 2
    while s < length:
        a = add(p, mul(s, u))
        c.segment(a, add(a, mul(depth, n), mul(-depth, u)), color=color, width=style.CONSTR)
        s += step
    return q


def wedge(c, p, base, deg, fill=None, hatch=True):
    """A wedge (the board or the hill) with its right angle at the right: the slope rises from p at deg degrees.
    Gives the top corner."""
    top = (p[0] + base, p[1] + base * math.tan(math.radians(deg)))
    c.polygon([p, (p[0] + base, p[1]), top], fill=fill or tint("ink", 0.93), color="ink", width=style.VECTOR)
    if hatch:
        ground(c, p[0] - 0.4, p[0] + base + 0.4, p[1])
    return top


def block(c, center, w, h, deg=0.0, fill=None, color="ink", label=None):
    """A block of width w and height h, centred at center and turned by deg degrees; gives its four corners, bottom
    left first, counterclockwise."""
    pts = [add(center, rot(v, deg)) for v in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))]
    c.polygon(pts, fill=fill or BODY, color=color, width=style.VECTOR)
    if label:
        c.label(center, label, pos="center")
    return pts


def block_on(c, p, w, h, deg=0.0, **kw):
    """A block whose bottom face is centred at p, on a surface that rises at deg degrees; gives its centre."""
    centre = add(p, rot((0, h / 2), deg))
    block(c, centre, w, h, deg, **kw)
    return centre


def body_dot(c, p, r=0.07):
    """The body as a point in a free-body diagram."""
    c.circle(p, r, color="ink", width=style.VECTOR, fill="ink")


def spring(c, p, q, coils=7, width=0.22, lead=0.18, color="ink"):
    """A coil spring from p to q, drawn as a zigzag between two straight leads."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    u = (dx / L, dy / L)
    n = (-u[1], u[0])
    a = add(p, mul(lead, u))
    b = add(q, mul(-lead, u))
    pts = [p, a]
    m = 2 * coils
    step = (L - 2 * lead) / m
    for i in range(m):
        s = lead + (i + 0.5) * step
        pts.append(add(p, mul(s, u), mul(width / 2 * (1 if i % 2 == 0 else -1), n)))
    pts += [b, q]
    c.path(pts, color=color, width=style.VECTOR)


def pulley(c, centre, r, axle=True):
    """A pulley wheel of radius r with its axle."""
    c.circle(centre, r, color="ink", width=style.VECTOR, fill=tint("ink", 0.9))
    if axle:
        c.circle(centre, r * 0.15, color="ink", width=style.CTRL, fill="ink")


def ceiling(c, x0, x1, y, step=0.3, depth=0.22):
    """A fixed support at height y, with the hatch strokes above it."""
    c.segment((x0, y), (x1, y), color="ink", width=style.VECTOR)
    x = x0 + step / 2
    while x < x1:
        c.segment((x, y), (x + depth, y + depth), color=GROUND, width=style.CONSTR)
        x += step


def wall(c, x, y0, y1, step=0.3, depth=0.22, side=-1):
    """A wall at x from y0 to y1, hatched on the side `side` (-1 left, +1 right)."""
    c.segment((x, y0), (x, y1), color="ink", width=style.VECTOR)
    y = y0 + step / 2
    while y < y1:
        c.segment((x, y), (x + side * depth, y + depth), color=GROUND, width=style.CONSTR)
        y += step


# ---------------------------------------------------------------------------------------------- graphs
def _num(v, comma=False):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Frame:
    """A graph box: the data range xr x yr is drawn in the box (bx0, by0, bx1, by1) of the drawing. Several frames can
    share one canvas."""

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

    def axes(self, xlabel="t\\,(\\mathrm{s})", ylabel="", xticks=(), yticks=(), xticklabels=None, yticklabels=None,
             grid=True, over=0.4, ticksize="footnotesize", xat=None, yat=None):
        c = self.c
        x0, x1 = self.xr
        y0, y1 = self.yr
        xat = y0 if xat is None else xat
        yat = x0 if yat is None else yat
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
            c.label((p[0], p[1] + over), ylabel, pos="right", gap=3)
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

    def point(self, x, y, color="ink", hollow=False, r=1.6):
        self.c.point(self(x, y), color=color, hollow=hollow, r=r)


def slope_block(c, deg, base=4.0, s=2.2, w=1.0, h=0.6, fill=None):
    """A wedge that rises at deg degrees from (0, 0) to the right, and a block whose bottom face is centred at the
    distance s along the slope. Gives the centre of the block, the bottom point, and the unit vectors u (up the slope)
    and n (out of the slope)."""
    wedge(c, (0, 0), base, deg)
    u = polar(1, deg)
    n = rot(u, 90)
    p = mul(s, u)
    centre = block_on(c, p, w, h, deg, fill=fill)
    c.arc((0, 0), 0.9, 0, deg, color="ink", width=style.CTRL)
    c.label(polar(0.9, deg / 2), "\\theta", pos="right", size="footnotesize")
    return centre, p, u, n


def car(c, p, deg=0.0, length=1.6, color="series1"):
    """A side view of a small car whose wheels touch the line through p at deg degrees; p is below its middle."""
    def at(x, y):
        return add(p, rot((x, y), deg))
    r = 0.17 * length
    L = length
    body = [at(-L / 2, r * 0.9), at(L / 2, r * 0.9), at(L / 2, r * 0.9 + 0.22 * L), at(0.25 * L, r * 0.9 + 0.24 * L),
            at(0.12 * L, r * 0.9 + 0.42 * L), at(-0.3 * L, r * 0.9 + 0.42 * L), at(-0.42 * L, r * 0.9 + 0.24 * L),
            at(-L / 2, r * 0.9 + 0.22 * L)]
    c.polygon(body, fill=tint(color, 0.75), color="ink", width=style.VECTOR)
    for x in (-0.3 * L, 0.3 * L):
        c.circle(at(x, r), r, fill="ink", color="ink", width=style.VECTOR)
        c.circle(at(x, r), r * 0.4, fill="white", color="ink", width=style.CTRL)
    return at(0, r * 0.9 + 0.18 * L)
