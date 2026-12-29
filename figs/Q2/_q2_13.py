"""Q2, Chapter 13: two levels and a push, and the small tools that the figures of the chapter share.

rabi(om, d, t) is the probability of state 2 (eq:tdp-rabi) for the strength om, the detuning d and the time t. turn(b, om, d, t)
takes the pair b of amplitudes in the turning frame through a push of the length t (der:tdp-two), arrow(b) is the
direction of a state on the ball with state 1 at the upper pole. circle(om, d, th) is the place on the ball after a turn by the angle th
from the upper pole. width(om, t) is the full width at half height of the peak against d. CURVE and RESONANCES are the numbers of
data/Q2/rabi1939 in tesla, percent and MHz. ball(c) draws the ball of a spin, seen a little from above, and way(c, pts) a way on it.
Asserted: the numbers that the text prints.
"""

import csv
import math
import os

from phb.figlib import style

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "Q2", "rabi1939", "extract")
TURN, LIFT = math.radians(25), math.radians(20)


def table(name):
    with open(os.path.join(ROOT, name)) as fh:
        return [r for r in csv.reader(fh) if r and r[0][0] != "#"][1:]


CURVE = [(float(r[0]) / 1e4, float(r[1])) for r in table("curve.csv")]
RESONANCES = [(r[0], r[1], float(r[2]), float(r[3]) / 1e4) for r in table("resonances.csv")]


def near(a, b, d):
    return abs(a - b) < 0.5 * 10 ** -d


def rabi(om, d, t):
    w = math.hypot(om, d)
    return (om / w * math.sin(w * t / 2)) ** 2 if w else 0.0


def turn(b, om, d, t):
    w = math.hypot(om, d)
    c, s = math.cos(w * t / 2), math.sin(w * t / 2)
    x, z = (om / w, d / w) if w else (0, 0)
    return (c - 1j * s * z) * b[0] - 1j * s * x * b[1], -1j * s * x * b[0] + (c + 1j * s * z) * b[1]


def arrow(b):
    p = complex(b[0]).conjugate() * b[1]
    return 2 * p.real, 2 * p.imag, abs(b[0]) ** 2 - abs(b[1]) ** 2


def circle(om, d, th):
    w = math.hypot(om, d)
    return arrow(turn((1, 0), om / w, d / w, th))


def width(om, t):
    top = rabi(om, 0, t) / 2
    lo, hi = 0.0, 2 * math.pi / t
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if rabi(om, m, t) > top else (lo, m)
    return 2 * lo


def deep(p, turn=TURN):
    """How far a point of space lies in front of the page through the centre."""
    return p[0] * math.cos(turn) - p[1] * math.sin(turn)


def page(p, turn=TURN, lift=LIFT):
    """A point of space on the page: x comes to the reader, y goes to the right, z up."""
    x = deep(p, turn)
    return p[0] * math.sin(turn) + p[1] * math.cos(turn), p[2] * math.cos(lift) - x * math.sin(lift)


def ball(c, names=True, at=(0, 0), turn=TURN, lift=LIFT):
    """The ball with its equator, the axis between the poles and the names of the two states."""
    def put(p):
        u = page(p, turn, lift)
        return u[0] + at[0], u[1] + at[1]
    c.circle(at, 1.0, color="ink", width=style.AXIS)
    ring = [(math.cos(math.radians(k)), math.sin(math.radians(k)), 0) for k in range(0, 361, 5)]
    for p, q in zip(ring, ring[1:]):
        front = deep(p, turn) + deep(q, turn) > 0
        c.segment(put(p), put(q), color="muted", width=style.AXIS if front else style.GRID)
    c.segment(put((0, 0, -1)), put((0, 0, 1)), color="light", width=style.AXIS)
    for z, name, pos in ((1, "1", "above"), (-1, "2", "below")):
        c.point(put((0, 0, z)), color="ink", r=1.4)
        if names:
            c.label(put((0, 0, z)), name, pos=pos, gap=5)
    return put


def way(c, pts, put, color="ink", width=style.CURVE, turn=TURN):
    """A way on the ball: full in front, thin and dashed behind."""
    run, front = [pts[0]], None
    for p in pts[1:]:
        f = deep(p, turn) > -0.02
        if front is not None and f != front:
            c.path([put(q) for q in run], color=color, width=width if front else style.AXIS, dash="solid" if front else "dashed")
            run = [run[-1]]
        front = f
        run.append(p)
    c.path([put(q) for q in run], color=color, width=width if front else style.AXIS, dash="solid" if front else "dashed")


assert near(rabi(1, 0, math.pi), 1, 9) and near(rabi(1, 1, math.pi / math.sqrt(2)), 0.5, 9) and near(rabi(1, 3, math.pi / math.sqrt(10)), 0.1, 9)
assert near(width(math.pi, 1) / (2 * math.pi), 0.80, 2)
assert all(near(arrow(turn((1, 0), 1, d, t))[2], 1 - 2 * rabi(1, d, t), 9) for d in (0, 0.7, 3) for t in (0.4, 2, 5))
assert all(near(a, b, 9) for a, b in zip(circle(1, 0, math.pi / 2), (0, -1, 0)))
assert len(CURVE) == 18 and len(RESONANCES) == 26 and min(CURVE, key=lambda p: p[1])[0] == 0.3382
