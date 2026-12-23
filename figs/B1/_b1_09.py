"""B1, Chapter 9: the numbers that the figures of the chapter share.

Sound: the speed of sound in air from data/M2/speed-of-sound-air (extract/speed.csv, computed from the formula of
Cramer 1993 at 101325 Pa), dry and at the relative humidity 100 percent, for each whole degree from 0 to 30 °C. The
model of eq:mus-sound-speed is v = 331.45 m/s sqrt(T / 273.15 K), fitted at 0 °C.

Strings: a guitar of swinging length L = 650 mm in standard tuning, E2 A2 D3 G3 B3 E4, each string at the tension
70 N for tbl:mus-strings, with mu = F_T / (2 L f_1)^2 (eq:mus-fundamental) and the width of a plain steel wire of
density 7850 kg/m^3 with that mass per length. The stiff string follows eq:mus-stiff, f_n = n f_1 sqrt(1 + B n^2) with
B = pi^3 E d^4 / (64 F_T L^2) and E = 200 GPa.

A plucked string: the string of length L plucked to a height h at the point beta L has the modes
y_n = b_n sin(n pi x / L) cos(2 pi n f_1 t) with b_n = 2 h sin(n pi beta) / (n^2 pi^2 beta (1 - beta)).
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M2", "speed-of-sound-air", "extract", "speed.csv")


def table() -> list[dict]:
    with open(DATA, newline="", encoding="utf-8") as fh:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(ln for ln in fh if not ln.startswith("#"))]


SPEED = table()
assert len(SPEED) == 31
DRY = {int(r["t_C"]): r["c_dry"] for r in SPEED}
WET = {int(r["t_C"]): r["c_rh100"] for r in SPEED}
assert DRY[0] == 331.45 and DRY[20] == 343.36 and DRY[30] == 349.15 and WET[30] == 351.47


def model(t_c: float) -> float:
    """The speed of sound in dry air at t_c in °C, eq:mus-sound-speed."""
    return 331.45 * math.sqrt((t_c + 273.15) / 273.15)


assert round(model(30.0), 2) == 349.18 and round(model(35.0), 1) == 352.0

# The guitar of tbl:mus-strings.
L = 0.650
FT = 70.0
RHO_STEEL = 7850.0
E_STEEL = 200e9
NOTES = [("E2", 82.41), ("A2", 110.00), ("D3", 146.83), ("G3", 196.00), ("B3", 246.94), ("E4", 329.63)]


def mu_of(f1: float, ft: float = FT, length: float = L) -> float:
    """The mass per length in kg/m of a string of length `length` tuned to f1 at the tension ft."""
    return ft / (2 * length * f1) ** 2


def width_of(mu: float) -> float:
    """The width in m of a plain steel wire with the mass per length mu."""
    return math.sqrt(4 * mu / (math.pi * RHO_STEEL))


MU = {name: mu_of(f) for name, f in NOTES}
assert [round(MU[n] * 1000, 3) for n, _ in NOTES] == [6.099, 3.423, 1.921, 1.078, 0.679, 0.381]
assert [round(width_of(MU[n]) * 1000, 3) for n in ("E4", "B3", "G3")] == [0.249, 0.332, 0.418]


def stiffness(d: float, ft: float = FT, length: float = L) -> float:
    """The number B of eq:mus-stiff for a steel wire of width d."""
    return math.pi ** 3 * E_STEEL * d ** 4 / (64 * ft * length ** 2)


B_HIGH = stiffness(0.254e-3, 73.1)       # the plain high E string of ex:mus-high-e
B_LOW = stiffness(0.995e-3)              # a plain steel wire tuned to low E at 70 N
assert round(B_HIGH * 1e5, 1) == 1.3 and round(B_LOW * 1e3, 1) == 3.2
assert round(width_of(MU["E2"]) * 1000, 3) == 0.995


def stretch(n: int, b: float) -> float:
    """f_n / (n f_1) for a stiff string, eq:mus-stiff."""
    return math.sqrt(1 + b * n * n)


assert stretch(10, B_HIGH) < 1.001 and round(stretch(10, B_LOW), 2) == 1.15


def pluck(n: int, beta: float = 0.2, h: float = 1.0) -> float:
    """The amplitude b_n of mode n of a string plucked to the height h at beta L."""
    return 2 * h * math.sin(n * math.pi * beta) / (n * n * math.pi ** 2 * beta * (1 - beta))


assert abs(pluck(5)) < 1e-12 and round(pluck(1), 3) == 0.744
