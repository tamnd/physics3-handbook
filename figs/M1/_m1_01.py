"""M1, Chapter 1: the data and the shared drawings of the figures of Describing motion.

The data sets are printed here with their sources, so that each figure and the text use the same numbers.
"""

import math

from phb.figlib import style

G_MODEL = 9.81  # m/s^2, the value of g in the drawn (model) figures; the measured values are in FALL below

# Usain Bolt, 100 m final of the 2009 World Championships, Berlin: the times at each 10 m mark, from the gun, in s.
# Source: Graubner and Nixdorf 2011 (refs/graubner2011.yaml), Table A, the biomechanics report of the IAAF
# (data/M1/berlin-2009-100m). The reaction time to the gun was 0.146 s. The report gives an uncertainty of 0.01 s to
# 0.02 s for each time; the chapter uses 0.02 s.
BOLT_X = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
BOLT_T = [0.0, 1.88, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.74, 9.58]
BOLT_REACTION = 0.146
BOLT_SIGMA_T = 0.02

# Free fall of a steel ball timed by a phone: Harnsoongnoen et al. 2024 (refs/harnsoongnoen2024.yaml), Table 1
# (CC BY 4.0). Height H in m, mean time of three drops in s, and the standard deviation of the three times in s.
FALL_H = [0.60, 0.80, 1.00, 1.20, 1.40]
FALL_T = [0.330, 0.392, 0.448, 0.482, 0.522]
FALL_SD = [0.011, 0.005, 0.012, 0.002, 0.002]
FALL_N = 3

# Galileo, folio 107v (Ms. Gal. 72, Florence): the distances, in punti, that a ball rolled down an inclined plane
# from rest at the ends of eight equal times. Source: Drake 1978 (refs/drake1978.yaml).
GALILEO_D = [33, 130, 298, 526, 824, 1192, 1620, 2104]


def fall_stats():
    """The time uncertainty of each mean (SD/sqrt(3)), t^2 and its uncertainty 2 t sigma_t."""
    st = [sd / math.sqrt(FALL_N) for sd in FALL_SD]
    t2 = [t * t for t in FALL_T]
    st2 = [2 * t * s for t, s in zip(FALL_T, st)]
    return st, t2, st2


def wfit(x, y, s):
    """The weighted least-squares line y = m x + c with the standard uncertainties of m and c and chi-square."""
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


def errbar(c, x, y, sx=0.0, sy=0.0, color="ink", cap=2.2):
    """An error bar at (x, y): sx and sy are the half lengths in the units of the drawing; cap in points."""
    if sy:
        c.segment((x, y - sy), (x, y + sy), color=color, width=style.CTRL)
        c.tick((x, y - sy), (1, 0), length=cap, color=color)
        c.tick((x, y + sy), (1, 0), length=cap, color=color)
    if sx:
        c.segment((x - sx, y), (x + sx, y), color=color, width=style.CTRL)
        c.tick((x - sx, y), (0, 1), length=cap, color=color)
        c.tick((x + sx, y), (0, 1), length=cap, color=color)


def ball(c, p, r, color="accent", k=0.55):
    """A ball of radius r (units of the drawing) at p, filled with a tint."""
    c.circle(p, r, color=color, width=style.CTRL, fill=_tint(color, k))


def _tint(color, k):
    from phb.figlib import tint
    return tint(color, k)


# The cart of Sections 1.2 and 1.3: x(t) = 0.25 t^3 - 3 t^2 + 9 t (x in m, t in s), for 0 <= t <= 8 s.
def cart_x(t):
    return 0.25 * t ** 3 - 3 * t ** 2 + 9 * t


def cart_v(t):
    return 0.75 * t ** 2 - 6 * t + 9


def cart_a(t):
    return 1.5 * t - 6


assert cart_x(2) == 8 and cart_x(6) == 0 and cart_x(8) == 8 and cart_v(2) == 0 and cart_v(6) == 0
assert cart_a(4) == 0 and cart_v(4) == -3


def bolt_intervals():
    """The average velocity over each 10 m interval of BOLT, with its uncertainty and the mid time of the interval
    (time from the start of motion, so the reaction time is taken off)."""
    t = [0.0] + [x - BOLT_REACTION for x in BOLT_T[1:]]
    out = []
    for i in range(10):
        dt = t[i + 1] - t[i]
        v = 10.0 / dt
        # the start of motion has no timing error of its own; every other interval has two times of 0.02 s
        sdt = BOLT_SIGMA_T * (1 if i == 0 else 2 ** 0.5)
        out.append(((t[i] + t[i + 1]) / 2, t[i], t[i + 1], v, v * sdt / dt))
    return out


def _num(v):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s.replace("-", "-")


class Frame:
    """A graph box on a canvas of equal aspect: the data range xr x yr is drawn in the box (bx0, by0, bx1, by1) of the
    drawing (in cm, so that a box of 10 x 4 is a graph of about 10 cm by 4 cm before the fit). Panels of one picture
    can stack several frames on one canvas with shared time axes."""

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
             grid=True, xat=0.0, yat=None, over=0.45, ticksize="footnotesize", xlabelpos=None):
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
            c.label((p[0] + over, p[1]), xlabel, pos=xlabelpos or "right", gap=2)
        if ylabel:
            p = self(yat, y1)
            c.label((p[0], p[1] + over), ylabel, pos="right" if True else "above", gap=3)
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
