"""M1, Chapter 11, fig:inverse-square-check. The acceleration toward the centre against the distance from the
centre, on log-log axes. Earth: the apple at the ground (g = 9.81 m/s^2 at r = 6371 km) and the Moon (4 pi^2 r/T^2).
Jupiter: the four large moons, with a and T fitted to the JPL Horizons positions of 2024 (the data of Chapter 12,
_m1_12_data.py). The Earth line has slope -2 through the apple; the Jupiter line is the least-squares fit."""

import math

from _m1_11 import DAY, G_SURF, R_MEAN, Frame, moon_acceleration, pow10
from _m1_12_data import DATA

from phb.figlib import WIDE, figure, style

EARTH = [("apple", R_MEAN, G_SURF), ("Moon", 3.844e8, moon_acceleration())]
JUP = []
for name in ("Io", "Europa", "Ganymede", "Callisto"):
    m = DATA["moons"][name]
    r = m["a"] * 1e3
    JUP.append((name, r, 4 * math.pi ** 2 * r / (m["T"] * DAY) ** 2))
X = [math.log10(r) for _, r, _ in JUP]
Y = [math.log10(a) for _, _, a in JUP]
xm, ym = sum(X) / 4, sum(Y) / 4
SLOPE = sum((x - xm) * (y - ym) for x, y in zip(X, Y)) / sum((x - xm) ** 2 for x in X)
B = ym - SLOPE * xm
assert f"{SLOPE:.3f}" == "-2.000", SLOPE
# the Moon misses the line of the apple by 1 percent
PRED = G_SURF * (R_MEAN / 3.844e8) ** 2
assert 1.00 < EARTH[1][2] / PRED < 1.02

ALT = ("A log-log graph of the acceleration toward the centre against the distance from the centre, from one "
       "million to ten billion metres. For the Earth, a line of slope minus 2 starts at the apple at the ground, 9.81 "
       "metres per second squared, and passes through the point of the Moon. For Jupiter, the four large moons lie "
       "on a second straight line; its fitted slope is minus 2.000.")


@figure("m1-11-inverse-square-check", size=(WIDE, 2.9), alt=ALT)
def check(c):
    F = Frame(c, (1e6, 1e10), (1e-3, 1e2), (0, 0, 4.0, 2.8), logx=True, logy=True)
    F.axes(xlabel=r"r / \mathrm{m}", ylabel=r"a / (\mathrm{m/s^2})", xticks=[10 ** e for e in range(6, 11)],
           yticks=[10 ** e for e in range(-3, 3)], xticklabels=[pow10(e) for e in range(6, 11)],
           yticklabels=[pow10(e) for e in range(-3, 3)], xlabelpos="below")
    c.path(F.fn(lambda r: G_SURF * (R_MEAN / r) ** 2, 3e6, 6.2e8), color="series1", width=style.VECTOR)
    c.path(F.fn(lambda r: 10 ** (B + SLOPE * math.log10(r)), 2.5e8, 4e9), color="series2", width=style.VECTOR,
           dash="dashed")
    for name, r, a in EARTH:
        c.point(F(r, a), color="series1", r=2.4)
        c.text(F(r, a), name, pos="above right", size="small")
    for name, r, a in JUP:
        c.point(F(r, a), color="series2", r=2.4)
        c.text(F(r, a), name, pos="above right", size="small")
    c.label(F(1.3e8, 40), r"\text{Earth: slope } {-2} \text{ through the apple}", pos="right", color="series1")
    c.label(F(1.3e8, 14), rf"\text{{Jupiter: fitted slope }} {{{SLOPE:.3f}}}", pos="right", color="series2")
