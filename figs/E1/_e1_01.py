"""E1, Chapter 1: the data and the shared drawings of the figures of Charge.

The numbers here are the numbers of the text: each figure that draws a measured or computed value takes it from
this file, and the asserts check it against the value that the text prints.
"""

import csv
import math
import os

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "E1", "millikan1913", "extract")

POS = "series5"   # the colour of positive charge
NEG = "series1"   # the colour of negative charge
FORCE = "series3"  # the colour of force arrows (a series colour: phb does not mix the accent with the charge colours)

K = 8.9875517862e9            # the Coulomb constant 1/(4 pi epsilon_0) in N m^2/C^2, from epsilon_0 of CODATA 2022
E_SI = 1.602176634e-19        # the elementary charge in C (exact)
ESU = 2.99792458e9            # 1 C = 2.99792458e9 esu (statC)

# ------------------------------------------------------------------ Millikan 1913 (refs/millikan1913.yaml)


def table20():
    """Table XX: a list of dicts with the printed columns as floats."""
    with open(os.path.join(DATA, "table20.csv")) as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def table11():
    """Table XI, drop 46: the fall times t_g (s), and the rise times t_F (s) with Millikan's n."""
    fall, rise = [], []
    with open(os.path.join(DATA, "table11.csv")) as f:
        for r in csv.DictReader(f):
            if r["kind"] == "fall":
                fall.append(float(r["t_s"]))
            else:
                rise.append((float(r["t_s"]), int(r["n"])))
    return fall, rise


def drop46():
    """For each rise: (n, sum 1/t_g + 1/t_F, its uncertainty from the scatter of one fall timing)."""
    fall, rise = table11()
    tg = sum(fall) / len(fall)
    sd = math.sqrt(sum((t - tg) ** 2 for t in fall) / (len(fall) - 1))
    out = []
    for tf, n in rise:
        s = 1 / tg + 1 / tf
        u = math.hypot(sd / tg ** 2, sd / tf ** 2)
        out.append((n, s, u))
    return tg, sd, out


def to_si_pow23(y):
    """A value of e^(2/3) in 1e-8 esu^(2/3) to (1e-19 C)^(2/3)."""
    return y * 1e-8 / ESU ** (2 / 3) / (1e-19) ** (2 / 3)


def lfit(x, y):
    """The least-squares line y = m x + c: (m, c, sd of c, sd of the residuals)."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    m = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx
    c = my - m * mx
    s = math.sqrt(sum((b - m * a - c) ** 2 for a, b in zip(x, y)) / (n - 2))
    return m, c, s * math.sqrt(1 / n + mx * mx / sxx), s


def millikan_fit():
    """The fit of Table XX in SI: x = 1/(pa) in 1/(Pa m), y = e1^(2/3) in (1e-19 C)^(2/3)."""
    rows = table20()
    x = [r["inv_pa"] / 1333.22 * 100 for r in rows]          # 1/(cmHg cm) to 1/(Pa m)
    y = [to_si_pow23(r["e1_pow23_1e-8"]) for r in rows]
    return x, y, lfit(x, y)


# ------------------------------------------------------------------ drawings


def charge(c, p, r, sign, label=None, pos="below", size=""):
    """A point charge or a small charged ball: a disc tinted by its sign, with + or - inside."""
    col = POS if sign > 0 else NEG if sign < 0 else "muted"
    c.circle(p, r, color=col, width=style.CTRL, fill=tint(col, 0.75))
    if sign:
        c.label(p, "+" if sign > 0 else "-", pos="center", color=col, size=size or "small")
    if label:
        c.label((p[0], p[1] - r) if pos == "below" else (p[0], p[1] + r) if pos == "above" else p, label,
                pos=pos, size=size)


def sign(c, p, s, size="footnotesize"):
    """A small + or - at p, in the colour of its sign."""
    c.label(p, "+" if s > 0 else "-", pos="center", color=POS if s > 0 else NEG, size=size)


def signs(c, pts, s, size="footnotesize"):
    for p in pts:
        sign(c, p, s, size)


def ring_signs(c, centre, r, n, s, a0=0.0, a1=360.0, size="footnotesize"):
    """n signs along an arc of radius r from a0 to a1 degrees."""
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * (k + 0.5) / n)
        sign(c, (centre[0] + r * math.cos(a), centre[1] + r * math.sin(a)), s, size)


def sphere(c, p, r, stand=0.9, fill="light"):
    """A metal sphere on an insulating stand of height `stand` below it."""
    x, y = p
    c.segment((x, y - r), (x, y - r - stand), color="muted", width=2.2)
    c.segment((x - 0.35, y - r - stand), (x + 0.35, y - r - stand), color="muted", width=1.2)
    c.circle(p, r, color="ink", width=style.VECTOR, fill=tint("muted", 0.88))


def rod(c, x0, y0, x1, y1, s, n=5):
    """A charged rod (a rubbed plastic or glass rod) as a rounded bar with n signs on it."""
    h = abs(y1 - y0)
    c.rounded_rect(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), h / 2, color="ink", width=style.CTRL,
                   fill=tint(POS if s > 0 else NEG, 0.85))
    for k in range(n):
        t = (k + 0.5) / n
        sign(c, (x0 + t * (x1 - x0), (y0 + y1) / 2), s)


def ground(c, p, w=0.4):
    """The ground symbol with its top at p."""
    x, y = p
    for k, f in enumerate((1.0, 0.65, 0.3)):
        c.segment((x - w * f / 2, y - 0.12 * k), (x + w * f / 2, y - 0.12 * k), color="ink", width=style.VECTOR)


def force(c, p, v, label=None, pos="auto", color=FORCE, width=style.VECTOR):
    """A force vector from p."""
    q = (p[0] + v[0], p[1] + v[1])
    c.arrow(p, q, color=color, width=width, label=label, pos=pos)


def strip(c, top, bottom, w=0.22, color="muted", label=None):
    """A hanging tape strip from top to bottom (two points), drawn as a thin bar."""
    (x0, y0), (x1, y1) = top, bottom
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * w / 2, dx / L * w / 2
    c.polygon([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)],
              color="ink", width=style.CTRL, fill=tint(color, 0.8))
    if label:
        c.text((x1, y1), label, pos="below")


def _num(v):
    s = f"{v:.4f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


class Frame:
    """A graph box on a canvas of equal aspect: the data range xr x yr drawn in the box (bx0, by0, bx1, by1) of the
    drawing. For a log axis, pass log10 of the data and of the ticks, and the tick labels."""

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

    def axes(self, xlabel="", ylabel="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, grid=True,
             xat=None, yat=None, over=0.45, ticksize="footnotesize", box=False):
        """The axes, with ticks and labels. xat is the y value of the x axis (the bottom by default), yat the x
        value of the y axis (the left by default). box=True draws a closed frame instead of arrows."""
        c = self.c
        xat = self.yr[0] if xat is None else xat
        yat = self.xr[0] if yat is None else yat
        x0, x1 = self.xr
        y0, y1 = self.yr
        if grid:
            for x in xticks:
                c.path([self(x, y0), self(x, y1)], color="light", width=style.GRID, layer=0)
            for y in yticks:
                c.path([self(x0, y), self(x1, y)], color="light", width=style.GRID, layer=0)
        if box:
            c.path([self(x0, y0), self(x1, y0), self(x1, y1), self(x0, y1)], closed=True, color="ink",
                   width=style.AXIS, layer=0)
            over = 0.0
        else:
            a, b = self(x0, xat), self(x1, xat)
            c.path([a, (b[0] + over, b[1])], color="ink", width=style.AXIS, arrow="->", layer=0)
            a, b = self(yat, y0), self(yat, y1)
            c.path([a, (b[0], b[1] + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        for i, x in enumerate(xticks):
            p = self(x, xat)
            c.tick(p, (0, 1))
            lab = xticklabels[i] if xticklabels is not None else _num(x)
            if lab != "":
                c.label(p, lab, pos="below", size=ticksize, gap=2.6, tick=True)
        for i, y in enumerate(yticks):
            p = self(yat, y)
            c.tick(p, (1, 0))
            lab = yticklabels[i] if yticklabels is not None else _num(y)
            if lab != "":
                c.label(p, lab, pos="left", size=ticksize, gap=2.6, tick=True)
        if xlabel:
            p = self(x1, xat)
            if box:
                p = self((x0 + x1) / 2, xat)
                c.label((p[0], p[1] - 0.55), xlabel, pos="below", gap=2, size="small")
            else:
                c.label((p[0] + over, p[1]), xlabel, pos="right", gap=2, size="small")
        if ylabel:
            p = self(yat, y1)
            c.label((p[0], p[1] + over), ylabel, pos="above" if box else "right", gap=3, size="small")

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
