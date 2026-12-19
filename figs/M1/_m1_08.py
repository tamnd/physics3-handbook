"""M1, Chapter 8: the numbers and the shared drawings of the figures of Rotation about a fixed axis.

The four racers of the opening and of the lab, the rolling formula, and small drawings (an axis seen end on, a
turning arrow, a wheel, a pulley) live here, so that each figure and the text use the same numbers. The graph box
`Frame` and the drawings of surfaces come from the helper of Chapter 6 (_m1_06.py).
"""

import csv
import math
import os

from _m1_06 import Frame, box, dot, force, ground, slope_ground, wall  # noqa: F401  (shared with the figures)

from phb.figlib import style, tint

G = 9.81  # m/s^2, the value of g in the text and the figures of the chapter

# ------------------------------------------------------------------------------------------------- the racers
# A can of soup: radius 3.8 cm, height 11 cm, 0.45 kg in all, of which 0.05 kg is the steel. The wall and the two
# ends have the same thickness, so the steel splits in the ratio of their areas. The liquid does not turn with the can
# (Section 8.6), so only the steel adds to I.
CAN_R, CAN_H, CAN_M, STEEL_M = 0.038, 0.11, 0.45, 0.05
_WALL = 2 * math.pi * CAN_R * CAN_H
_ENDS = 2 * math.pi * CAN_R ** 2
WALL_M = STEEL_M * _WALL / (_WALL + _ENDS)
ENDS_M = STEEL_M - WALL_M
I_STEEL_FACTOR = WALL_M + 0.5 * ENDS_M          # I of the steel over R^2, in kg

BETA = {
    "full can": I_STEEL_FACTOR / CAN_M,         # about 0.10
    "solid ball": 0.4,
    "empty can": I_STEEL_FACTOR / STEEL_M,       # about 0.87
    "ring": 1.0,
}
RACERS = ["full can", "solid ball", "empty can", "ring"]

L_BOARD = 1.0     # m, the length of the board of the opening and of the example
ANGLE = 10.0      # degrees, the slope of the board


def accel(beta, angle=ANGLE):
    """The acceleration of a body that rolls without slipping down a slope: g sin(angle) / (1 + beta)."""
    return G * math.sin(math.radians(angle)) / (1 + beta)


def race_time(beta, length=L_BOARD, angle=ANGLE):
    """The time to roll the length from rest: sqrt(2 L (1 + beta) / (g sin(angle)))."""
    return math.sqrt(2 * length / accel(beta, angle))


assert abs(BETA["full can"] - 0.097) < 0.001 and abs(BETA["empty can"] - 0.872) < 0.001
assert abs(race_time(0.4) - 1.282) < 0.001 and abs(race_time(1.0) - 1.532) < 0.001


# ------------------------------------------------------------------------------------------------- drawings
def axis_dot(c, p, r=0.09, color="ink", label=None, pos="below left"):
    """An axis at right angles to the page, seen end on: a small circle with a dot (the axis points at you)."""
    c.circle(p, r, color=color, width=style.VECTOR, fill="white")
    c.point(p, r=1.1, color=color)
    if label:
        c.label(p, label, pos=pos)


def turn_arrow(c, p, r, a0, a1, color="accent", width=style.VECTOR, label=None, pos="auto", at=0.5):
    """A curved arrow on the circle (p, r) from a0 to a1 degrees (counterclockwise when a1 > a0)."""
    n = 40
    pts = [(p[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
            p[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    c.path(pts, color=color, width=width, arrow="->")
    if label:
        a = math.radians(a0 + (a1 - a0) * at)
        c.label((p[0] + r * math.cos(a), p[1] + r * math.sin(a)), label, pos=pos, color=color)


def wheel(c, p, r, kind="disc", color="ink", spokes=0, mark=None):
    """A round body of radius r at p, seen along its axis: disc, ring, ball, can (full) or tube (empty)."""
    if kind == "disc":
        c.circle(p, r, color=color, width=style.VECTOR, fill=tint("muted", 0.8))
    elif kind == "ball":
        c.circle(p, r, color=color, width=style.VECTOR, fill=tint("muted", 0.55))
        c.circle((p[0] - 0.3 * r, p[1] + 0.3 * r), 0.25 * r, color=None, fill=tint("muted", 0.85))
    elif kind == "ring":
        c.circle(p, r, color=color, width=style.CURVE, fill=tint("muted", 0.55))
        c.circle(p, 0.82 * r, color=color, width=style.VECTOR, fill="white")
    elif kind == "can":
        c.circle(p, r, color=color, width=style.CURVE, fill=tint("accent", 0.7))
        c.circle(p, 0.9 * r, color=color, width=style.CONSTR)
    elif kind == "tube":
        c.circle(p, r, color=color, width=style.CURVE, fill="white")
        c.circle(p, 0.9 * r, color=color, width=style.CONSTR)
    for k in range(spokes):
        a = 2 * math.pi * k / spokes
        c.segment(p, (p[0] + r * math.cos(a), p[1] + r * math.sin(a)), color=color, width=style.CONSTR)
    if mark is not None:
        a = math.radians(mark)
        c.point((p[0] + 0.8 * r * math.cos(a), p[1] + 0.8 * r * math.sin(a)), color="accent", r=1.6)


RACER_KIND = {"full can": "can", "solid ball": "ball", "empty can": "tube", "ring": "ring"}


def pulley(c, p, r, axle=0.06, fill=None):
    """A pulley of radius r on a fixed axle at p."""
    c.circle(p, r, color="ink", width=style.VECTOR, fill=fill or tint("muted", 0.8))
    c.circle(p, axle, color="ink", width=style.VECTOR, fill="white")


# ------------------------------------------------------------------------------------------------- the race lab
# The sample record of lab:rolling-race: five times (s) for each body on a board of L = 1.000 m raised by h = 0.174 m.
# The record is computed from a model (the times of race_time made 1.2 percent longer by rolling resistance, plus a
# random scatter of 0.015 s), as the lab says.
LAB_L, LAB_H = 1.000, 0.174
LAB_ANGLE = math.degrees(math.asin(LAB_H / LAB_L))
LAB_RUNS = {
    "full can": [1.15, 1.19, 1.16, 1.16, 1.16],
    "solid ball": [1.30, 1.31, 1.30, 1.29, 1.28],
    "empty can": [1.48, 1.50, 1.51, 1.53, 1.51],
    "ring": [1.56, 1.56, 1.55, 1.52, 1.57],
}


def mean_se(xs):
    """The mean and the standard uncertainty of the mean (the sample standard deviation over sqrt n)."""
    n = len(xs)
    m = sum(xs) / n
    s = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return m, s / math.sqrt(n)


# ------------------------------------------------------------------------------------------------- the Crab pulsar
# The monthly ephemeris of the Crab pulsar of Jodrell Bank (refs/lyne1993.yaml), from the HEASARC copy:
# data/M1/crab-pulsar-ephemeris/extract/crab-monthly.csv, 560 entries from 1982-02-15 to 2026-10-15.
_HERE = os.path.dirname(os.path.abspath(__file__))
CRAB_FILE = os.path.join(_HERE, "..", "..", "data", "M1", "crab-pulsar-ephemeris", "extract", "crab-monthly.csv")
CRAB_I = 1e38           # kg m^2, the moment of inertia taken in the lab
CRAB_GLITCHES = ["1989-09", "2004-03", "2017-11"]


def crab():
    """The year (decimal), f (Hz) and fdot (Hz/s) of each entry, as lists."""
    with open(CRAB_FILE) as fh:
        rows = list(csv.DictReader(fh))
    year = [2000.0 + (int(r["mjd"]) - 51544.5) / 365.25 for r in rows]
    f = [float(r["nu_hz"]) for r in rows]
    fd = [float(r["nu_dot_hz_s"]) for r in rows]
    return year, f, fd
