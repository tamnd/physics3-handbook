"""M1, Chapter 3: the shared numbers and drawing helpers of the figures of Newton's laws.

The helpers draw the objects of force problems on a phb.figlib canvas: a block, a cart, the ground with hatching,
a spring, a pulley, and a free-body diagram as a dot with force arrows. The numbers of the worked examples are here
too, so that each figure and the text use the same values, and the asserts check them.
"""

from __future__ import annotations

import math

import numpy as np

from phb.figlib import style, tint

G = 9.81  # m/s^2, the local value used in the text of the chapter

# Opening: one push to 1.0 m/s, three constant decelerations (m/s^2).
V0_CART = 1.0
DECEL = {"carpet": 0.80, "smooth floor": 0.15, "air track": 0.005}
TRACK_LENGTH = 2.0

# Worked examples of 3.3.
CAR_M, CAR_V0, CAR_D = 1200.0, 20.0, 40.0
CAR_A = CAR_V0**2 / (2 * CAR_D)
CAR_F = CAR_M * CAR_A
LIFT_M, LIFT_A = 60.0, 1.5
LIFT_FN = LIFT_M * (G + LIFT_A)

assert abs(CAR_A - 5.0) < 1e-12 and abs(CAR_F - 6000.0) < 1e-9
assert abs(LIFT_FN - 678.6) < 1e-9

# 3.4: the magnet and the nail, the horse and the cart.
MAGNET_MA, MAGNET_MB, MAGNET_GAP = 0.60, 0.30, 0.30
HORSE_M, CART_M, CART_F, HORSE_A = 500.0, 300.0, 300.0, 0.50
HORSE_T = CART_F + CART_M * HORSE_A          # the rope
HORSE_P = HORSE_T + HORSE_M * HORSE_A        # the ground on the hooves
assert abs(HORSE_T - 450.0) < 1e-9 and abs(HORSE_P - 700.0) < 1e-9
assert abs((HORSE_P - CART_F) - (HORSE_M + CART_M) * HORSE_A) < 1e-9

# 3.5: two blocks pushed together, the Atwood machine.
BLOCK_M1, BLOCK_M2, BLOCK_F = 3.0, 1.0, 8.0
BLOCK_A = BLOCK_F / (BLOCK_M1 + BLOCK_M2)
BLOCK_P = BLOCK_M2 * BLOCK_A
assert abs(BLOCK_A - 2.0) < 1e-12 and abs(BLOCK_P - 2.0) < 1e-12


def atwood(m1: float, m2: float, g: float = G) -> tuple[float, float]:
    """The acceleration and the tension of an ideal Atwood machine, m2 > m1."""
    return (m2 - m1) * g / (m1 + m2), 2 * m1 * m2 * g / (m1 + m2)


ATWOOD_PAIRS = [(1.0, 1.2), (1.0, 2.0), (1.0, 4.0)]
assert abs(atwood(1.0, 1.2)[0] - 0.892) < 5e-4 and abs(atwood(1.0, 1.2)[1] - 10.70) < 5e-3

# 3.6: the kick, the sprinter, the Euler method.
KICK_M, KICK_F0, KICK_TAU = 0.45, 2000.0, 0.005
KICK_V = KICK_F0 * KICK_TAU / KICK_M
assert abs(KICK_V - 22.2) < 0.05

# The 10 m split times of Bolt, Berlin 2009, from the gun, and his reaction time [graubner2011, Table A].
BOLT_D = np.arange(10.0, 100.1, 10.0)
BOLT_T = np.array([1.88, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.74, 9.58])
BOLT_RT = 0.146
BOLT_U = 0.02


def sprint_x(t, vmax: float, tau: float):
    """The position of the sprinter model at the time t after the start of the motion."""
    return vmax * (t - tau * (1 - np.exp(-np.asarray(t, float) / tau)))


def sprint_t(x, vmax: float, tau: float):
    """The time at which the sprinter model reaches x, by Newton's method."""
    x = np.asarray(x, float)
    t = x / vmax + tau
    for _ in range(60):
        t = t - (sprint_x(t, vmax, tau) - x) / (vmax * (1 - np.exp(-t / tau)))
    return t


def fit_sprinter(d=BOLT_D, t=BOLT_T - BOLT_RT, u=BOLT_U):
    """The least-squares fit of the times of the model to the measured times: (vmax, tau), their covariance and
    the residuals. Gauss-Newton with a numerical Jacobian."""
    p = np.array([12.0, 1.0])
    for _ in range(50):
        r = t - sprint_t(d, *p)
        jac = np.empty((d.size, 2))
        for k in range(2):
            dp = np.zeros(2)
            dp[k] = 1e-6 * p[k]
            jac[:, k] = (sprint_t(d, *(p + dp)) - sprint_t(d, *(p - dp))) / (2 * dp[k])
        step = np.linalg.lstsq(jac, r, rcond=None)[0]
        p = p + step
        if np.max(np.abs(step)) < 1e-12:
            break
    r = t - sprint_t(d, *p)
    cov = np.linalg.inv(jac.T @ jac) * u**2
    return p, cov, r


SPRINT_P, SPRINT_COV, SPRINT_RES = fit_sprinter()
SPRINT_VMAX, SPRINT_TAU = SPRINT_P
assert abs(SPRINT_VMAX - 12.2146) < 1e-3 and abs(SPRINT_TAU - 1.2367) < 1e-3
assert abs(np.sqrt(SPRINT_COV[0, 0]) - 0.0458) < 1e-3 and abs(np.sqrt(SPRINT_COV[1, 1]) - 0.0214) < 1e-3
assert abs(np.sum((SPRINT_RES / BOLT_U) ** 2) - 3.39) < 0.01 and np.max(np.abs(SPRINT_RES)) < 0.025


# The lab of 3.7: the cart pulled by a hanging bottle. The data are simulated: a total mass of 1.200 kg, a friction
# force of 0.10 N, six hanging masses of 50 g to 300 g, and the phone mean of each run with a noise of 0.03 m/s^2
# (numpy default_rng(4)), rounded to 0.01 m/s^2 as the phone app shows it.
CART_MTOT, CART_FRICTION, CART_UA = 1.200, 0.10, 0.03
CART_MH = np.arange(1, 7) * 0.050
CART_W = CART_MH * G
CART_A = np.round((CART_W - CART_FRICTION) / CART_MTOT + np.random.default_rng(4).normal(0, CART_UA, 6), 2)


def line_fit(x, y, u: float):
    """The weighted least-squares line y = b x + c for one uncertainty u of each y: b, c, their standard
    uncertainties, their covariance and the chi-square."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    n, sx, sxx = x.size, x.sum(), (x * x).sum()
    d = n * sxx - sx**2
    b = (n * (x * y).sum() - sx * y.sum()) / d
    c = (sxx * y.sum() - sx * (x * y).sum()) / d
    chi2 = float((((y - b * x - c) / u) ** 2).sum())
    return b, c, u * math.sqrt(n / d), u * math.sqrt(sxx / d), -u**2 * sx / d, chi2


CART_B, CART_C, CART_UB, CART_UC, CART_COV, CART_CHI2 = line_fit(CART_W, CART_A, CART_UA)
CART_MFIT, CART_UM = 1 / CART_B, CART_UB / CART_B**2
CART_FFIT = -CART_C / CART_B
CART_UF = math.sqrt((CART_UC / CART_B) ** 2 + (CART_C * CART_UB / CART_B**2) ** 2
                    - 2 * CART_C / CART_B**3 * CART_COV)
assert list(CART_A) == [0.31, 0.73, 1.19, 1.57, 1.91, 2.37]
assert abs(CART_MFIT - 1.207) < 0.0005 and abs(CART_UM - 0.021) < 0.0005, (CART_MFIT, CART_UM)


def euler(accel, h: float, n: int, x0: float = 0.0, v0: float = 0.0):
    """n Euler steps of length h for dv/dt = accel(t, x, v): the arrays t, x, v (as examples/M1/newton1d)."""
    t, x, v = [0.0], [x0], [v0]
    for k in range(n):
        a = accel(t[-1], x[-1], v[-1])
        x.append(x[-1] + v[-1] * h)
        v.append(v[-1] + a * h)
        t.append((k + 1) * h)
    return np.array(t), np.array(x), np.array(v)


def midpoint(accel, h: float, n: int, x0: float = 0.0, v0: float = 0.0):
    """n midpoint steps of length h (as examples/M1/newton1d)."""
    t, x, v = [0.0], [x0], [v0]
    for k in range(n):
        a = accel(t[-1], x[-1], v[-1])
        vm = v[-1] + a * h / 2
        am = accel(t[-1] + h / 2, x[-1] + v[-1] * h / 2, vm)
        x.append(x[-1] + vm * h)
        v.append(v[-1] + am * h)
        t.append((k + 1) * h)
    return np.array(t), np.array(x), np.array(v)


def runner(t, x, v):
    """The rounded sprinter model of the Euler example: F/m = 10 m/s^2 - v/(1 s)."""
    return 10.0 - v


def ground(c, x0: float, x1: float, y: float = 0.0, step: float = 0.18, depth: float = 0.14, color="muted"):
    """A line of the ground from x0 to x1 at height y, hatched below."""
    c.segment((x0, y), (x1, y), color="ink", width=0.8)
    x = x0 + step / 2
    while x < x1:
        c.segment((x, y), (x - depth, y - depth), color=color, width=0.4)
        x += step


def block(c, x0: float, y0: float, w: float, h: float, label: str | None = None, fill="accent", k: float = 0.8):
    """A block with a light fill, with an optional label at its centre."""
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], fill=tint(fill, k), color="ink",
              width=0.8)
    if label:
        c.label((x0 + w / 2, y0 + h / 2), label, pos="center")


def cart(c, x0: float, y0: float, w: float = 1.0, h: float = 0.35, r: float = 0.09, label: str | None = None,
         fill="accent", k: float = 0.8):
    """A cart on two wheels: the body from x0, its wheels touch the line y = y0."""
    block(c, x0, y0 + 2 * r, w, h, label, fill=fill, k=k)
    for xc in (x0 + 0.2 * w, x0 + 0.8 * w):
        c.circle((xc, y0 + r), r, color="ink", width=0.8, fill="white")


def spring(c, p, q, coils: int = 6, amp: float = 0.08, ends: float = 0.12, color="ink", width: float = 0.8):
    """A spring as a zigzag from p to q, with straight ends of length `ends`."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.linalg.norm(d)
    u = d / n
    v = np.array([-u[1], u[0]])
    pts = [p, p + ends * u]
    m = 2 * coils
    for i in range(1, m):
        s = ends + (n - 2 * ends) * i / m
        pts.append(p + s * u + (amp if i % 2 else -amp) * v)
    pts += [q - ends * u, q]
    c.path(pts, color=color, width=width)


def pulley(c, centre, r: float = 0.18, color="ink"):
    """A pulley wheel with its axle."""
    c.circle(centre, r, color=color, width=0.8, fill=tint("muted", 0.85))
    c.point(centre, r=1.2)


def fbd(c, origin, forces, dot: float = 2.2, scale: float = 1.0):
    """A free-body diagram: the body as a dot at origin, and one arrow for each force.

    forces is a list of (vector, label, pos) or (vector, label, pos, color); the vector is in the units of the
    drawing (times scale), and the label sits at the tip in the direction pos."""
    o = np.asarray(origin, float)
    for f in forces:
        vec, lab, pos = f[0], f[1], f[2]
        color = f[3] if len(f) > 3 else "ink"
        c.arrow(o, o + scale * np.asarray(vec, float), color=color, width=1.0, label=lab, pos=pos)
    c.point(o, r=dot)


def rope(c, p, q, color="ink"):
    """A string or a rope: a thin straight line."""
    c.segment(p, q, color=color, width=0.6)


def ramp_profile(h: float, run1: float, slope2_deg: float, xmax: float):
    """The track of Galileo's ramps: down from height h over run1, then up a second ramp at slope2_deg until the
    height h (or a level track when the slope is zero), cut at xmax. Gives the points and the place where the ball
    stops (None on the level track)."""
    pts = [(-run1, h), (0.0, 0.0)]
    if slope2_deg <= 0:
        pts.append((xmax, 0.0))
        return pts, None
    run2 = h / math.tan(math.radians(slope2_deg))
    end = min(run2, xmax)
    pts.append((end, end * math.tan(math.radians(slope2_deg))))
    return pts, (run2, h)


def num(v: float, nd: int = 2) -> str:
    """A tick number with nd decimals at most, without trailing zeros: 0.5, 0.46, 2."""
    t = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


class Frame:
    """A graph drawn on a canvas of equal aspect: the data range xr x yr goes into the box (bx0, by0, bx1, by1) of
    the drawing, in about centimetres before the fit. logx and logy take the axis in powers of ten; the ranges and
    the ticks are then the data values, not their logarithms. The axes are arrows with a light grid at the ticks,
    as in the graphs of chapter 1."""

    def __init__(self, c, xr, yr, box, logx: bool = False, logy: bool = False):
        self.c, self.xr, self.yr, self.box, self.logx, self.logy = c, xr, yr, box, logx, logy
        self.kx = (box[2] - box[0]) / (self._x(xr[1]) - self._x(xr[0]))
        self.ky = (box[3] - box[1]) / (self._y(yr[1]) - self._y(yr[0]))

    def _x(self, x):
        return math.log10(x) if self.logx else x

    def _y(self, y):
        return math.log10(y) if self.logy else y

    def __call__(self, x, y):
        return (self.box[0] + (self._x(x) - self._x(self.xr[0])) * self.kx,
                self.box[1] + (self._y(y) - self._y(self.yr[0])) * self.ky)

    def pts(self, xs, ys):
        return [self(float(x), float(y)) for x, y in zip(xs, ys)]

    def curve(self, xs, ys, **kw):
        return self.c.curve(self.pts(xs, ys), **kw)

    def hline(self, y, color="light", width: float = style.GRID, dash: str = "solid", x0=None, x1=None):
        x0 = self.xr[0] if x0 is None else x0
        x1 = self.xr[1] if x1 is None else x1
        self.c.path([self(x0, y), self(x1, y)], color=color, width=width, dash=dash, layer=0)

    def vline(self, x, color="light", width: float = style.GRID, dash: str = "solid", y0=None, y1=None):
        y0 = self.yr[0] if y0 is None else y0
        y1 = self.yr[1] if y1 is None else y1
        self.c.path([self(x, y0), self(x, y1)], color=color, width=width, dash=dash, layer=0)

    def axes(self, xlabel: str = r"t\,(\mathrm{s})", ylabel: str = "", xticks=(), yticks=(), xticklabels=None,
             yticklabels=None, grid: bool = True, xat=None, yat=None, over: float = 0.45, xlabelpos: str = "right",
             nd: int = 2, zero: str = ""):
        """The x axis at the height xat (the bottom of the range by default) and the y axis at yat (its left end),
        with ticks, their numbers and the names of the axes. xlabelpos="below" puts a long x label under the middle
        of the axis instead of after its tip. zero is the number written at the corner where the axes cross."""
        c = self.c
        xat = self.yr[0] if xat is None else xat
        yat = self.xr[0] if yat is None else yat
        if grid:
            for x in xticks:
                self.vline(x)
            for y in yticks:
                self.hline(y)
        a, b = self(self.xr[0], xat), self(self.xr[1], xat)
        c.path([a, (b[0] + over, b[1])], color="ink", width=style.AXIS, arrow="->", layer=0)
        a, b = self(yat, self.yr[0]), self(yat, self.yr[1])
        c.path([a, (b[0], b[1] + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        for i, x in enumerate(xticks):
            p = self(x, xat)
            c.tick(p, (0, 1))
            lab = xticklabels[i] if xticklabels is not None else num(x, nd)
            if lab != "":
                c.label(p, lab, pos="below", gap=2.6, tick=True)
        for i, y in enumerate(yticks):
            p = self(yat, y)
            c.tick(p, (1, 0))
            lab = yticklabels[i] if yticklabels is not None else num(y, nd)
            if lab != "":
                c.label(p, lab, pos="left", gap=2.6, tick=True)
        if zero:
            c.label(self(yat, xat), zero, pos="below left", gap=2.6, tick=True)
        if xlabel:
            if xlabelpos == "below":
                xm = (self.box[0] + self.box[2]) / 2
                c.label((xm, self(yat, xat)[1] - 0.55), xlabel, pos="below", gap=0)
            else:
                p = self(self.xr[1], xat)
                c.label((p[0] + over, p[1]), xlabel, pos="right", gap=2)
        if ylabel:
            p = self(yat, self.yr[1])
            c.label((p[0], p[1] + over), ylabel, pos="right", gap=3)

    def errbar(self, x, y, sx=0.0, sy=0.0, color="ink", cap: float = 2.2):
        """An error bar at (x, y): sx and sy are the half lengths in the units of the data."""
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

    def mark(self, x, y, shape: str = "o", color="ink", s: float = 0.085):
        """A data mark at the data point (x, y), as mark()."""
        mark(self.c, self(x, y), shape, color, s)


def mark(c, p, shape: str = "o", color="ink", s: float = 0.085):
    """A data mark at the point p of the drawing: a dot ("o"), a hollow dot ("h"), a square ("s") or a triangle
    ("^"); s is the half size of a square or a triangle in the units of the drawing."""
    if shape in ("o", "h"):
        c.point(p, color=color, r=1.8, hollow=shape == "h")
    elif shape == "s":
        c.polygon([(p[0] - s, p[1] - s), (p[0] + s, p[1] - s), (p[0] + s, p[1] + s), (p[0] - s, p[1] + s)],
                  color=color, width=0.6, fill="white", layer=3)
    else:
        c.polygon([(p[0] - 1.1 * s, p[1] - 0.8 * s), (p[0] + 1.1 * s, p[1] - 0.8 * s), (p[0], p[1] + 1.1 * s)],
                  color=color, width=0.6, fill=tint(color, 0.3), layer=3)
