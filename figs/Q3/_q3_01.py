"""Q3, Chapter 1: the ring of three atoms, lists of complex numbers and the tools that the figures of the chapter share.

clock(c, p, z, r) draws a number as a hand in a circle, page(p) puts a point of space on the page, bar(...) draws one bar,
spin(t, p) is the state along the direction with the angles t from z and p around it, chance(u, v) the probability of two states.
WAVES are the states of the ring with k = 0, 1, -1. Asserted: the numbers that the text prints.
"""

import cmath
import math

from phb.figlib import style

DEG = math.pi / 180
TURN3 = cmath.exp(2j * math.pi / 3)
WAVES = {k: tuple(TURN3 ** (k * j) / math.sqrt(3) for j in range(3)) for k in (0, 1, -1)}
RING = ((0, -1, -1), (-1, 0, -1), (-1, -1, 0))


def spin(t, p=0.0):
    return math.cos(t * DEG / 2), cmath.exp(1j * p * DEG) * math.sin(t * DEG / 2)


def inner(u, v):
    return sum(complex(a).conjugate() * b for a, b in zip(u, v, strict=True))


def chance(u, v):
    return abs(inner(u, v)) ** 2


def act(m, s):
    return tuple(sum(a * b for a, b in zip(r, s, strict=True)) for r in m)


def page(p, turn=-25, lift=20):
    """A point of space on the page: x comes to the reader, y goes to the right, z up. turn and lift place the eye."""
    turn, lift = turn * DEG, lift * DEG
    x = p[0] * math.cos(turn) - p[1] * math.sin(turn)
    y = p[0] * math.sin(turn) + p[1] * math.cos(turn)
    return y, p[2] * math.cos(lift) - x * math.sin(lift)


def depth(p, turn=-25):
    return p[0] * math.cos(turn * DEG) - p[1] * math.sin(turn * DEG)


def polar(r, t):
    return r * math.cos(t * DEG), r * math.sin(t * DEG)


def clock(c, p, z, r=0.6, color="accent", scale=1.0):
    c.circle(p, r, color="muted", width=style.AXIS)
    z = complex(z) * scale
    if abs(z) > 1e-9:
        c.arrow(p, (p[0] + 0.95 * r * z.real, p[1] + 0.95 * r * z.imag), color=color, width=style.CURVE)


def bar(c, x, y, h, w=0.5, color="accent", k=0.55):
    if abs(h) > 1e-9:
        c.region([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], color=color, k=k, edge="ink")


def near(a, b, d):
    return abs(a - b) < 0.5000001 * 10 ** -d


for k, e in ((0, -2), (1, 1), (-1, 1)):
    assert all(abs(u - e * v) < 1e-12 for u, v in zip(act(RING, WAVES[k]), WAVES[k], strict=True))
    assert all(abs(inner(WAVES[k], WAVES[j]) - (j == k)) < 1e-12 for j in WAVES)
assert near(chance(spin(0), spin(60)), 0.75, 9) and near(chance(spin(0), spin(100)), 0.413, 3)
