"""B2, Chapter 2: the simulated readings of the lab of Section 6 (lab:ebl-black-can), which the text and the figures
share. No reading here was measured.

Two matt black cans of 330 mL, full of water, lie on their sides with their axes level and square to the direction
of the Sun, so that the Sun sees the rectangle d x h of each can at any height of the Sun. One can is in full sun,
the other in the shade of a board. A DS18B20 probe in each reads every 10 s, to the 0.0625 K of its 12 bits.

The model: the can in the sun takes in ABS * AREA * DNI of the direct sunlight; both cans take in PD of light from
the sky and lose U (T - T_AIR) to the air. The direct sunlight follows a model of a clear day, DNI = S0 * 0.7^m
with the air mass m = 1/sin(e), for Hanoi (21.03 N) on 15 April, day 105. The heights e of the Sun come from the
declination of _b2_02.orbit at solar hours 7, 8, 9, 10 and 12.
"""

from __future__ import annotations

import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_02 import S0, orbit  # noqa: E402

D, H = 0.066, 0.115             # m, the diameter and the height of a can of 330 mL
AREA = D * H                    # m^2, the rectangle that the Sun sees
MC = 0.330 * 4180               # J/K, the water of the can
ABS = 0.95                      # the absorptance of matt black paint, a model value
T_AIR = 30.0                    # degrees C, the air and the water at the start
U = 10 * (math.pi * D * H + 2 * math.pi * (D / 2) ** 2)   # W/K, a loss of 10 W/(m^2 K) over the can
PD = 0.8                        # W, the light of the sky that each can takes in
LAT, DAY, TRANS = 21.03, 105, 0.7
HOURS = (7, 8, 9, 10, 12)
STICK = 0.300                   # m, the ruler that casts the shadow
DEC = orbit(DAY)[0]


def elevation(hour: float) -> float:
    """The height of the Sun (degrees) at the solar hour `hour` in Hanoi on 15 April."""
    p, d, h = math.radians(LAT), math.radians(DEC), math.radians(15 * (hour - 12))
    return math.degrees(math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(h)))


def dni(e: float) -> float:
    """The direct sunlight (W/m^2) on a surface square to the Sun at the height e, on the model clear day."""
    return S0 * TRANS ** (1 / math.sin(math.radians(e)))


def run(hour: int, minutes: int = 15) -> tuple[list[int], list[float], list[float]]:
    """The simulated record of one run: times (s) every 10 s, and the readings of the can in the sun and in the
    shade (degrees C), rounded to the 0.0625 K of the probe."""
    rng = random.Random(hour)
    flux = dni(elevation(hour))
    ta = tb = T_AIR
    ts, sun, shade = [], [], []
    for k in range(minutes * 60 + 1):
        if k % 10 == 0:
            ts.append(k)
            sun.append(round((ta + rng.gauss(0, 0.01)) / 0.0625) * 0.0625)
            shade.append(round((tb + rng.gauss(0, 0.01)) / 0.0625) * 0.0625)
        ta += (ABS * AREA * flux + PD - U * (ta - T_AIR)) / MC
        tb += (PD - U * (tb - T_AIR)) / MC
    return ts, sun, shade


def minutes(hour: int) -> tuple[list[float], list[float]]:
    """The readings of each whole minute, 0 to 15, rounded to 0.01 K as the table of the text prints them."""
    _, sun, shade = run(hour)
    return [round(sun[6 * k], 2) for k in range(16)], [round(shade[6 * k], 2) for k in range(16)]


def slope(xs, ys) -> float:
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)


def result(hour: int) -> dict:
    """The analysis of the text for one run: the rates (K/min) over the first five minutes of the table, and the
    direct sunlight they give, MC (r_sun - r_shade) / (ABS AREA)."""
    sun, shade = minutes(hour)
    ra, rb = round(slope(range(6), sun[:6]), 3), round(slope(range(6), shade[:6]), 3)
    e = elevation(hour)
    return {"e": e, "shadow": STICK / math.tan(math.radians(e)), "m": 1 / math.sin(math.radians(e)),
            "sun": ra, "shade": rb, "S": MC * (ra - rb) / 60 / (ABS * AREA)}


def langley() -> tuple[float, float]:
    """The straight line through ln S against the air mass: S at no air (W/m^2), and the share that one air mass
    lets through."""
    rs = [result(h) for h in HOURS]
    xs, ys = [r["m"] for r in rs], [math.log(r["S"]) for r in rs]
    b = slope(xs, ys)
    a = sum(ys) / len(ys) - b * sum(xs) / len(xs)
    return math.exp(a), math.exp(b)
