"""F1, Chapter 3: the shared numbers, data and drawings of the figures of units and dimensions.

The stopping distances come from data/S14/highway-code-stopping, the table of rule 126 of the Highway Code. The
constants of the rule d = v + v^2/20 (feet, mph) are converted here to SI units with the exact foot and mile, and the
fits of the lab are computed here: the thinking time from the metre column and the slope of the braking distance on
log-log axes by least squares. colbars() draws the dimension of a quantity as a column of three bars, the exponents of
L, M and T, with the number of each exponent and the name of the quantity under it.
"""

from __future__ import annotations

import csv
import math
import os

from phb.figlib import style, tint

HERE = os.path.dirname(os.path.abspath(__file__))
STOP = os.path.join(HERE, "..", "..", "data", "S14", "highway-code-stopping", "extract", "stopping.csv")
FT, MPH = 0.3048, 1609.344 / 3600            # exact, in m and m/s


# ------------------------------------------------------------------------------------------ the data
def stopping():
    """The rows of highway-code-stopping: (mph, thinking m, braking m, stopping m, stopping ft)."""
    with open(STOP, encoding="utf-8") as fh:
        return [(int(r["speed_mph"]), float(r["thinking_m"]), float(r["braking_m"]), float(r["stopping_m"]),
                 float(r["stopping_ft"])) for r in csv.DictReader(line for line in fh if not line.startswith("#"))]


ROWS = stopping()
assert [r[0] for r in ROWS] == [20, 30, 40, 50, 60, 70] and ROWS[-1][3] == 96 and ROWS[2][4] == 118

# the constants of the rule in SI units
T_R = 1 * FT / MPH                       # 0.6818 s
K2 = 0.05 * FT / MPH**2                  # 0.07626 s^2/m
A_B = 1 / (2 * K2)                       # 6.557 m/s^2
assert abs(T_R - 0.6818) < 1e-4 and abs(K2 - 0.07626) < 1e-5 and abs(A_B - 6.557) < 1e-3

# the thinking time of the metre column, and the slope of the braking distance on log-log axes
T_THINK = sum(t / (m * MPH) for m, t, *_ in ROWS) / len(ROWS)
_x = [math.log10(m * MPH) for m, *_ in ROWS]
_y = [math.log10(b) for _, _, b, *_ in ROWS]
_mx, _my = sum(_x) / 6, sum(_y) / 6
_sxx = sum((x - _mx) ** 2 for x in _x)
SLOPE = sum((x - _mx) * (y - _my) for x, y in zip(_x, _y)) / _sxx
ICPT = _my - SLOPE * _mx
_res = [y - (ICPT + SLOPE * x) for x, y in zip(_x, _y)]
SLOPE_ERR = math.sqrt(sum(r * r for r in _res) / 4 / _sxx)
assert abs(T_THINK - 0.6711) < 1e-4 and abs(SLOPE - 2.008) < 1e-3 and abs(SLOPE_ERR - 0.014) < 1e-3


def rule_ft(v_mph: float) -> float:
    """The rule of thumb: the stopping distance in feet for a speed in mph."""
    return v_mph + v_mph**2 / 20


# ------------------------------------------------------------------------------------------ columns of exponents
QUANTITIES = {"length": (1, 0, 0), "volume": (3, 0, 0), "mass": (0, 1, 0), "time": (0, 0, 1),
              "frequency": (0, 0, -1), "speed": (1, 0, -1), "acceleration": (1, 0, -2), "force": (1, 1, -2),
              "energy": (2, 1, -2), "power": (2, 1, -3)}
BASE = (r"\mathsf{L}", r"\mathsf{M}", r"\mathsf{T}")
UNIT = 0.11          # the height of a bar for an exponent of 1, in inches
BAR = 0.13           # the width of a bar


def colbars(c, x, y, col, name="", step=0.2, color="accent", math_name=False, base_labels=True):
    """The column col = (a, b, g) of a quantity as three bars from the base line at height y, centred at x: the
    exponents of L, M and T, up for positive and down for negative, with the number at the end of each bar. The
    letters L, M and T go under the base line, and the name under them."""
    xs = [x - step, x, x + step]
    c.path([(xs[0] - BAR, y), (xs[2] + BAR, y)], color="muted", width=style.AXIS)
    for xi, e in zip(xs, col):
        if e:
            h = e * UNIT
            c.path([(xi - BAR / 2, y), (xi + BAR / 2, y), (xi + BAR / 2, y + h), (xi - BAR / 2, y + h)],
                   color=color, width=0.5, closed=True, fill=tint(color, 0.7))
        top = y + e * UNIT if e > 0 else y
        if e >= 0:
            c.label((xi, top), str(e), pos="above", gap=1.5)
        else:
            c.label((xi, y), str(e), pos="above", gap=1.5)
    low = min(min(col), 0) * UNIT
    if base_labels:
        for xi, b in zip(xs, BASE):
            c.label((xi, y + low), b, pos="below", gap=2.0, color="mutedtext")
    if name:
        yy = y + low - (0.2 if base_labels else 0.02)
        if math_name:
            c.label((x, yy), name, pos="below", gap=2.0)
        else:
            c.text((x, yy), name, pos="below", gap=2.0)
