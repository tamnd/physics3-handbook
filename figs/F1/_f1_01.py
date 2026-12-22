"""F1, Chapter 1: the shared numbers, data and drawings of the figures of Fermi problems.

The numbers of the chapter are computed here once, from the bounds of the text, so that each figure shows the values
of the examples: the four factors of the piano tuners, the two trees of the water of a city, and the spreads of
section 4. The data come from data/F1/bls-oews-tuners and data/F1/city-water. Frame draws a graph in the units of
the drawing, with linear or log axes; tree boxes are rounded boxes with lines of text, the root in the accent.
"""

from __future__ import annotations

import csv
import math
import os

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "F1")
GALLON = 3.785411784                    # litres in a US gallon


# ------------------------------------------------------------------------------------------ the numbers of the text
def gm(a: float, b: float) -> float:
    """The geometric mean of two positive bounds."""
    return math.sqrt(a * b)


def spread(a: float, b: float) -> float:
    """The spread on the log scale of a guess with the bounds a and b: s = ln(b/a)/2."""
    return 0.5 * math.log(b / a)


P_CHICAGO = 9.41e6
# the four factors of the tuners: (symbol, name, lower, upper)
TUNER_FACTORS = [("h", "homes per person", 1 / 3, 1 / 2), ("q", "pianos per home", 1 / 30, 1 / 10),
                 ("t", "tunings per piano a year", 0.25, 1.0), ("k", "tunings per tuner a year", 500.0, 1000.0)]
H, Q, T, K = (gm(a, b) for _, _, a, b in TUNER_FACTORS)
N_TUNERS = P_CHICAGO * H * Q * T / K                       # 156.8
S_TUNERS = [spread(a, b) for _, _, a, b in TUNER_FACTORS]
S_N = math.sqrt(sum(s * s for s in S_TUNERS))               # 0.971
F_N = math.exp(S_N)                                         # 2.64
PER_TUNER = 1 / (H * Q * T / K)                             # 60 000 people for each tuner
assert abs(N_TUNERS - 156.8) < 0.1 and abs(F_N - 2.641) < 0.001 and abs(PER_TUNER - 60000) < 1

# the water of a city: tree A by the people, in litres for each person in a day
U, R = gm(100, 300), gm(1.5, 3)
USE_A = U * R                                               # 367 L
S_A = math.sqrt(spread(100, 300) ** 2 + spread(1.5, 3) ** 2)
F_A = math.exp(S_A)                                         # 1.91
assert abs(USE_A - 367.4) < 0.1 and abs(F_A - 1.915) < 0.001


# ------------------------------------------------------------------------------------------ the data sets
def _rows(path):
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def tuners():
    """The rows of bls-oews-tuners: (short name, population 2024, employment 2025, relative standard error in %)."""
    out = []
    for r in _rows(os.path.join(DATA, "bls-oews-tuners", "extract", "tuners.csv")):
        out.append((r["short_name"], int(r["population_2024"]), int(r["employment_2025"]), float(r["rse_percent"])))
    return out


def water():
    """The rows of city-water: (year, population, use in million gallons a day, litres for each person a day)."""
    out = []
    for r in _rows(os.path.join(DATA, "city-water", "extract", "water.csv")):
        out.append((int(r["year"]), int(r["population"]), float(r["use_mgd"]), float(r["per_person_gpd"]) * GALLON))
    return out


# ------------------------------------------------------------------------------------------ numbers on labels
def num(v: float, nd: int = 2) -> str:
    """A number with at most nd decimals, without trailing zeros."""
    t = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def big(v: int) -> str:
    """A whole number with a thin space between the groups of three digits from 10 000 up, as the book writes it."""
    s = str(int(v))
    if len(s) <= 4:
        return s
    groups = []
    while s:
        groups.insert(0, s[-3:])
        s = s[:-3]
    return "\\,".join(groups)


def pow10(k: int) -> str:
    return "1" if k == 0 else ("10" if k == 1 else f"10^{{{k}}}")


# ------------------------------------------------------------------------------------------ graphs
class Frame:
    """A graph on a canvas: the data range xr x yr goes into the box (bx0, by0, bx1, by1) of the drawing. logx and
    logy take the axis in powers of ten; ranges and ticks are then data values. The numbers on the axes are 9 pt."""

    def __init__(self, c, xr, yr, box, logx=False, logy=False):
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

    def hline(self, y, color="light", width=style.GRID, dash="solid", x0=None, x1=None):
        x0 = self.xr[0] if x0 is None else x0
        x1 = self.xr[1] if x1 is None else x1
        self.c.path([self(x0, y), self(x1, y)], color=color, width=width, dash=dash, layer=0)

    def vline(self, x, color="light", width=style.GRID, dash="solid", y0=None, y1=None):
        y0 = self.yr[0] if y0 is None else y0
        y1 = self.yr[1] if y1 is None else y1
        self.c.path([self(x, y0), self(x, y1)], color=color, width=width, dash=dash, layer=0)

    def axes(self, xlabel="", ylabel="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, grid=True,
             over=0.15, nd=2, ylabel_pos="above"):
        c = self.c
        if grid:
            for x in xticks:
                self.vline(x)
            for y in yticks:
                self.hline(y)
        a, b = self(self.xr[0], self.yr[0]), self(self.xr[1], self.yr[0])
        c.path([a, (b[0] + over, b[1])], color="ink", width=style.AXIS, arrow="->", layer=0)
        a, b = self(self.xr[0], self.yr[0]), self(self.xr[0], self.yr[1])
        c.path([a, (b[0], b[1] + over)], color="ink", width=style.AXIS, arrow="->", layer=0)
        for i, x in enumerate(xticks):
            p = self(x, self.yr[0])
            c.tick(p, (0, 1))
            lab = xticklabels[i] if xticklabels is not None else num(x, nd)
            if lab != "":
                c.label(p, lab, pos="below", gap=2.6)
        for i, y in enumerate(yticks):
            p = self(self.xr[0], y)
            c.tick(p, (1, 0))
            lab = yticklabels[i] if yticklabels is not None else num(y, nd)
            if lab != "":
                c.label(p, lab, pos="left", gap=2.6)
        if xlabel:
            p = self(self.xr[1], self.yr[0])
            c.text((p[0] + over, p[1] - 0.25), xlabel, pos="left")
        if ylabel:
            p = self(self.xr[0], self.yr[1])
            c.text((p[0] + 0.08, p[1] + over), ylabel, pos="right")

    def mark(self, x, y, color="ink", hollow=False, r=1.8):
        self.c.point(self(x, y), color=color, r=r, hollow=hollow)


def log_ticks(lo: int, hi: int):
    """The powers of ten from 10^lo to 10^hi and their labels."""
    vals = [10.0**k for k in range(lo, hi + 1)]
    return vals, [pow10(k) for k in range(lo, hi + 1)]


# ------------------------------------------------------------------------------------------ trees
LINE = 0.17          # the step between two lines of text in a box, in inches (9 pt type)


def box(c, x, y, w, lines, root=False, h=None, empty=False):
    """A box of a tree centred at (x, y), w wide, with the lines of text (words; a line that starts with $ is math).
    The root of a tree is in the accent. Returns (x, y, w, h) for the joins."""
    n = len(lines)
    h = h or (n * LINE + 0.12)
    col = "accent" if root else "ink"
    fill = tint("accent", 0.88) if root else "white"
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.06, color=col, width=0.6, fill=fill)
    if not empty:
        for i, t in enumerate(lines):
            p = (x, y + LINE * ((n - 1) / 2 - i))
            if t.startswith("$"):
                c.label(p, t, pos="center", gap=0)
            else:
                c.text(p, t, pos="center")
    return (x, y, w, h)


def join(c, top, below, color="muted"):
    """The line from the bottom of the box top to the top of the box below."""
    (x0, y0, _, h0), (x1, y1, _, h1) = top, below
    c.path([(x0, y0 - h0 / 2), (x0, (y0 - h0 / 2 + y1 + h1 / 2) / 2), (x1, (y0 - h0 / 2 + y1 + h1 / 2) / 2),
            (x1, y1 + h1 / 2)], color=color, width=0.6)
