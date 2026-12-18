"""M1, Chapter 11: the data and the shared drawings of the figures of Universal gravitation.

The numbers are printed here with their sources, so that each figure and the text use the same values. The graph box
`Frame` follows the helper of Chapter 6 (_m1_06.py), with a log scale on either axis.
"""

import math

from phb.figlib import style, tint

# Constants. G is CODATA 2022 (constants.yaml, key G); GM_E and R_E are the IAU 2015 nominal values (keys GM_E, R_E).
G = 6.67430e-11            # m^3 kg^-1 s^-2
GM_E = 3.986004e14         # m^3/s^2
R_EQ = 6.3781e6            # m, equatorial radius of the Earth
R_MEAN = 6.371e6           # m, mean radius of the Earth (IUGG, Moritz 2000, refs/moritz2000.yaml)
G_SURF = 9.81              # m/s^2, the value of g in the text of the chapter
DAY = 86400.0              # s

# The Moon, from the Moon Fact Sheet (refs/williams2024.yaml): semi-major axis, sidereal period, GM and mean radius.
R_MOON_ORBIT = 3.844e8     # m
T_MOON = 27.3217 * DAY     # s
GM_MOON = 4.9028e12        # m^3/s^2
R_MOON = 1.7374e6          # m
MASS_RATIO = 81.30         # mass of the Earth / mass of the Moon (GM_E / GM_MOON = 81.30)

# Newton's numbers in the Principia, Book 3, Proposition 4 (refs/newton1999.yaml): the mean distance 60 radii, the
# sidereal month 27 d 7 h 43 min, and the circumference of the Earth 123 249 600 Paris feet from the French survey.
NEWTON_RATIO = 60
NEWTON_T_MIN = 27 * 1440 + 7 * 60 + 43
NEWTON_CIRC_FT = 123249600
PARIS_FOOT = 0.3248        # m (1 Paris foot = 12 inches, 1 inch = 12 lines)


def moon_acceleration(r=R_MOON_ORBIT, T=T_MOON):
    """The centripetal acceleration 4 pi^2 r / T^2 of a body on a circle of radius r with period T."""
    return 4 * math.pi ** 2 * r / T ** 2


def newton_fall_ft():
    """The fall of the Moon in one minute, in Paris feet, from Newton's inputs: r theta^2 / 2 for the angle of 1 min."""
    R = NEWTON_CIRC_FT / (2 * math.pi)
    r = NEWTON_RATIO * R
    th = 2 * math.pi / NEWTON_T_MIN
    return r * (1 - math.cos(th))


# PREM, the Preliminary Reference Earth Model (Dziewonski and Anderson 1981, refs/dziewonski1981.yaml), Table 1: the
# density in g/cm^3 as a polynomial in x = r / 6371 km in each shell. The ocean layer is kept.
PREM_A = 6371.0e3
PREM = [  # (top radius in km, coefficients of 1, x, x^2, x^3)
    (1221.5, (13.0885, 0.0, -8.8381, 0.0)),
    (3480.0, (12.5815, -1.2638, -3.6426, -5.5281)),
    (5701.0, (7.9565, -6.4761, 5.5283, -3.0807)),
    (5771.0, (5.3197, -1.4836, 0.0, 0.0)),
    (5971.0, (11.2494, -8.0298, 0.0, 0.0)),
    (6151.0, (7.1089, -3.8045, 0.0, 0.0)),
    (6346.6, (2.6910, 0.6924, 0.0, 0.0)),
    (6356.0, (2.900, 0.0, 0.0, 0.0)),
    (6368.0, (2.600, 0.0, 0.0, 0.0)),
    (6371.0, (1.020, 0.0, 0.0, 0.0)),
]
R_CMB = 3480.0e3           # m, the boundary of the core and the mantle
R_ICB = 1221.5e3           # m, the boundary of the inner core


def prem_rho(r):
    """The density of PREM at the radius r (m), in kg/m^3."""
    x = r / PREM_A
    for top, (a, b, c, d) in PREM:
        if r <= top * 1e3 + 1e-6:
            return 1000.0 * (a + b * x + c * x * x + d * x ** 3)
    return 0.0


def prem_profile(n=6371):
    """Radii r (m), enclosed mass m(r) (kg) and field g(r) (m/s^2) of PREM on n + 1 equal steps, by the trapezoid
    rule on 4 pi r^2 rho. Each step is split at the boundaries of the shells, where the density jumps."""
    edges = sorted({0.0, PREM_A, *[top * 1e3 for top, _ in PREM]} | {PREM_A * i / n for i in range(n + 1)})
    rs, ms, gs = [0.0], [0.0], [0.0]
    m = 0.0
    for a, b in zip(edges, edges[1:]):
        if b - a < 1e-6:
            continue
        ra, rb = prem_rho(a + 1e-6), prem_rho(b - 1e-6)
        m += 0.5 * (4 * math.pi * a * a * ra + 4 * math.pi * b * b * rb) * (b - a)
        rs.append(b)
        ms.append(m)
        gs.append(G * m / (b * b))
    return rs, ms, gs


# ---------------------------------------------------------------------------------------------- graphs
def _num(v):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Frame:
    """A graph box on a canvas: the data range xr x yr is drawn in the box (bx0, by0, bx1, by1) of the drawing. With
    logx or logy the axis is in log10 of the value, and the ranges are given in the values themselves."""

    def __init__(self, c, xr, yr, box, logx=False, logy=False):
        self.c, self.box, self.logx, self.logy = c, box, logx, logy
        self.xr = tuple(math.log10(v) for v in xr) if logx else xr
        self.yr = tuple(math.log10(v) for v in yr) if logy else yr
        self.kx = (box[2] - box[0]) / (self.xr[1] - self.xr[0])
        self.ky = (box[3] - box[1]) / (self.yr[1] - self.yr[0])

    def __call__(self, x, y):
        if self.logx:
            x = math.log10(x)
        if self.logy:
            y = math.log10(y)
        return (self.box[0] + (x - self.xr[0]) * self.kx, self.box[1] + (y - self.yr[0]) * self.ky)

    def pts(self, xs, ys):
        return [self(x, y) for x, y in zip(xs, ys)]

    def fn(self, f, x0, x1, n=200):
        if self.logx:
            xs = [x0 * (x1 / x0) ** (i / n) for i in range(n + 1)]
        else:
            xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
        return [self(x, f(x)) for x in xs]

    def axes(self, xlabel="x", ylabel="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, grid=True,
             over=0.3, ylabelpos="right", xlabelpos="right"):
        c = self.c
        bx0, by0, bx1, by1 = self.box
        if grid:
            for x in xticks:
                X = self(x, self._y0())[0]
                c.path([(X, by0), (X, by1)], color="light", width=style.GRID, layer=0)
            for y in yticks:
                Y = self(self._x0(), y)[1]
                c.path([(bx0, Y), (bx1, Y)], color="light", width=style.GRID, layer=0)
        c.path([(bx0, by0), (bx1 + over, by0)], color="ink", width=style.AXIS, arrow="->", layer=0)
        c.path([(bx0, by0), (bx0, by1 + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        if xlabel:
            if xlabelpos == "below":
                c.label(((bx0 + bx1) / 2, by0 - 0.42), xlabel, pos="below", gap=2)
            else:
                c.label((bx1 + over, by0), xlabel, pos="right", gap=2)
        if ylabel:
            c.label((bx0, by1 + over), ylabel, pos=ylabelpos, gap=3)
        for i, x in enumerate(xticks):
            X = self(x, self._y0())[0]
            c.tick((X, by0), (0, 1))
            lab = xticklabels[i] if xticklabels else _num(x)
            if lab != "":
                c.label((X, by0), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
        for i, y in enumerate(yticks):
            Y = self(self._x0(), y)[1]
            c.tick((bx0, Y), (1, 0))
            lab = yticklabels[i] if yticklabels else _num(y)
            if lab != "":
                c.label((bx0, Y), lab, pos="left", size="footnotesize", gap=2.6, tick=True)

    def _x0(self):
        return 10 ** self.xr[0] if self.logx else self.xr[0]

    def _y0(self):
        return 10 ** self.yr[0] if self.logy else self.yr[0]


def pow10(e):
    """The label 10^e of a tick on a log axis."""
    return "1" if e == 0 else ("10" if e == 1 else f"10^{{{e}}}")


# ---------------------------------------------------------------------------------------------- drawings
def earth(c, ctr, R, k=0.75, label=None, color="muted"):
    """The Earth as a disc of a light grey tint with an ink rim."""
    c.circle(ctr, R, color="ink", width=style.VECTOR, fill=tint(color, k))
    if label:
        c.label(ctr, label, pos="center")


def ball(c, p, r, color="muted", k=0.6, dash="solid"):
    """A small body: a disc with a rim."""
    c.circle(p, r, color="ink", width=style.VECTOR, fill=tint(color, k), dash=dash)


def force(c, p, v, label=None, pos="auto", color="accent", at=1.0):
    """A force arrow from the point p with the vector v (in the units of the drawing)."""
    q = (p[0] + v[0], p[1] + v[1])
    c.arrow(p, q, color=color, width=style.CURVE, label=label, pos=pos, at=at)


def kepler_path(r0, v0, gm=1.0, R=None, tmax=50.0, dt=1e-3, stop=None):
    """The path of a body that starts at (0, r0) with the speed v0 along +x in the field -gm r/|r|^3, by the
    velocity Verlet method. It stops when it hits the ball of radius R, when |r| > stop, or after one turn."""
    x, y, vx, vy = 0.0, r0, v0, 0.0
    def acc(x, y):
        d = math.hypot(x, y)
        return -gm * x / d ** 3, -gm * y / d ** 3
    ax, ay = acc(x, y)
    pts = [(x, y)]
    t, turned = 0.0, 0.0
    ang0 = math.atan2(y, x)
    prev = ang0
    while t < tmax:
        vx += 0.5 * dt * ax
        vy += 0.5 * dt * ay
        x += dt * vx
        y += dt * vy
        ax, ay = acc(x, y)
        vx += 0.5 * dt * ax
        vy += 0.5 * dt * ay
        t += dt
        a = math.atan2(y, x)
        da = a - prev
        da = (da + math.pi) % (2 * math.pi) - math.pi
        turned += da
        prev = a
        d = math.hypot(x, y)
        if R is not None and d < R:
            # put the last point on the surface
            px, py = pts[-1]
            dp = math.hypot(px, py)
            s = (dp - R) / (dp - d)
            pts.append((px + s * (x - px), py + s * (y - py)))
            break
        pts.append((x, y))
        if stop is not None and d > stop:
            break
        if abs(turned) >= 2 * math.pi:
            break
    return pts


def ring_field(z, n_rings=2000, R=1.0, M=1.0, g=1.0):
    """The field along the axis of a thin uniform shell (radius R, mass M) at the distance z from its centre, from the
    sum of the fields of n_rings rings, each of mass M sin(theta) dtheta / 2. Positive means toward the centre."""
    tot = 0.0
    for i in range(n_rings):
        th = math.pi * (i + 0.5) / n_rings
        dm = M * math.sin(th) * (math.pi / n_rings) / 2
        zr = R * math.cos(th)
        rho = R * math.sin(th)
        s2 = (z - zr) ** 2 + rho ** 2
        tot += g * dm * (z - zr) / s2 ** 1.5
    return tot
