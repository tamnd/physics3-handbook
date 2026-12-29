"""Q2, Chapter 9: the states of a spin one half and the small tools that the figures of the chapter share.

A state is a pair of complex numbers, its components along +z and -z. spin(t, p) points along the direction with the
angles t from z and p around it, in degrees. inner(u, v) is the bracket, chance(u, v) the square of its size, mean(s) the
three means in units of half of hbar. row(angles) is the share that passes a row of filters, counted behind the first one.
clock(c, p, z, r) draws an amplitude as a hand, magnet(c, p, name) a magnet as a box, bar(...) one bar.
COUNTS are the points of data/Q2/werner1975: the field in the gap in mT and the difference of the counts.
Asserted: the numbers that the text prints.
"""

import cmath
import csv
import math
import os

from phb.figlib import style

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "Q2", "werner1975", "extract")
with open(os.path.join(ROOT, "counts.csv")) as fh:
    COUNTS = [(float(r[0]) / 10, float(r[1])) for r in [r for r in csv.reader(fh) if r and r[0][0] != "#"][1:]]
R2 = math.sqrt(0.5)
STATES = {"+z": (1, 0), "-z": (0, 1), "+x": (R2, R2), "-x": (R2, -R2), "+y": (R2, 1j * R2), "-y": (R2, -1j * R2)}
SIGMA = {"x": ((0, 1), (1, 0)), "y": ((0, -1j), (1j, 0)), "z": ((1, 0), (0, -1))}


def ket(name):
    return r"\lvert{" + name + r"}\rangle"


def spin(t, p=0.0):
    t, p = math.radians(t) / 2, math.radians(p)
    return math.cos(t), cmath.exp(1j * p) * math.sin(t)


def inner(u, v):
    return sum(complex(a).conjugate() * b for a, b in zip(u, v))


def chance(u, v):
    return abs(inner(u, v)) ** 2


def act(m, s):
    return tuple(sum(a * b for a, b in zip(r, s)) for r in m)


def mean(s):
    return tuple(inner(s, act(SIGMA[k], s)).real for k in "xyz")


def row(angles):
    out = 1.0
    for a, b in zip(angles, angles[1:]):
        out *= math.cos(math.radians(b - a) / 2) ** 2
    return out


def many(n):
    return row([180 * i / n for i in range(n + 1)])


def page(p, turn=-25, lift=20):
    """A point of space on the page: x comes to the reader, y goes to the right, z up. turn and lift place the eye."""
    turn, lift = math.radians(turn), math.radians(lift)
    x = p[0] * math.cos(turn) - p[1] * math.sin(turn)
    y = p[0] * math.sin(turn) + p[1] * math.cos(turn)
    return y, p[2] * math.cos(lift) - x * math.sin(lift)


def clock(c, p, z, r=0.6, color="accent"):
    c.circle(p, r, color="muted", width=style.AXIS)
    z = complex(z)
    if abs(z) > 1e-9:
        c.arrow(p, (p[0] + 0.94 * r * z.real, p[1] + 0.94 * r * z.imag), color=color, width=style.CURVE)


def magnet(c, p, name=None, w=0.9, h=0.9):
    x, y = p
    c.region([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], color="muted",
             k=0.82, edge="ink")
    if name:
        c.label(p, name, pos="center")


def bar(c, x, y, h, w=0.5, color="accent", k=0.55):
    if h > 1e-9:
        c.region([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], color=color, k=k, edge="ink")


def near(a, b, d):
    return abs(a - b) < 0.5 * 10 ** -d


Q = (0.8, 0.6j)
assert near(chance(STATES["+z"], Q), 0.64, 9) and near(chance(STATES["+x"], Q), 0.5, 9) and near(chance(STATES["+y"], Q), 0.98, 9)
for a in "xyz":
    assert all(abs(u - v) < 1e-12 for u, v in zip(act(SIGMA[a], STATES["+" + a]), STATES["+" + a]))
    assert all(abs(u + v) < 1e-12 for u, v in zip(act(SIGMA[a], STATES["-" + a]), STATES["-" + a]))
assert near(spin(73.74, 90)[0], 0.8, 4) and near(mean(Q)[1], 0.96, 9) and near(chance(spin(60), (1, 0)), 0.75, 9)
assert near(row([0, 45, 90]), 0.729, 3) and near(row([0, 90, 180]), 0.25, 9) and near(row([0, 60, 120]), 0.5625, 9)
assert near(many(6), 0.66, 2) and near(many(18), 0.87, 2) and near(many(180), 0.986, 3) and near(row([0, 30, 60, 90]), 0.812, 3)
assert len(COUNTS) == 30 and near(94.1 / 2.7 / 10, 3.49, 2) and near(188.2 / 2.7 / 10, 6.97, 2)
