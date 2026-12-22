"""F1, Chapter 4: the shared numbers, data and fits of the figures of dimensional analysis.

The orbits come from data/F1/nasa-planets (the NSSDCA fact sheets) and the speed of sound in dry air from
data/M2/speed-of-sound-air (the formula of Cramer). The factor of the period of a pendulum at a large amplitude is the
exact one, 2K(k)/pi with k = sin(theta0/2), and K is computed by the arithmetic-geometric mean. The readings of the lab
and of the exercise on a spring are simulated, as the text says, and their fits by least squares on log-log axes are
computed here, with asserts against the numbers of the text.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PLANETS_CSV = os.path.join(HERE, "..", "..", "data", "F1", "nasa-planets", "extract", "planets.csv")
SOUND_CSV = os.path.join(HERE, "..", "..", "data", "M2", "speed-of-sound-air", "extract", "speed.csv")

G_N = 9.80665                     # m/s^2, standard gravity
P_ATM = 101325.0                  # Pa
R_GAS = 8.314462618               # J/(mol K)
M_AIR = 0.028964                  # kg/mol, dry air
GAMMA_AIR = 1.40
GS, RHO_W = 0.0728, 998.0         # water at 20 degrees C: N/m, kg/m^3, as M2 Chapter 10


def _rows(path):
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def fit(xs, ys):
    """The line y = a + b x by least squares: (b, the uncertainty of b, a, the uncertainty of a)."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    s2 = sum((y - a - b * x) ** 2 for x, y in zip(xs, ys)) / (n - 2)
    return b, math.sqrt(s2 / sxx), a, math.sqrt(s2 * (1 / n + mx * mx / sxx))


# ------------------------------------------------------------------------------------------ the pendulum
def amp_factor(theta0_deg: float) -> float:
    """The period at the amplitude theta0 divided by the period for small swings, 2K(k)/pi."""
    k = math.sin(math.radians(theta0_deg) / 2)
    a, b = 1.0, math.sqrt(1 - k * k)
    for _ in range(40):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return 1 / a


assert abs(amp_factor(10) - 1.00191) < 1e-5 and abs(amp_factor(90) - 1.18034) < 1e-5
assert abs(amp_factor(20) - 1.00767) < 1e-5


def period(L: float) -> float:
    """The period of a pendulum of length L in m for small swings, 2 pi sqrt(L/g)."""
    return 2 * math.pi * math.sqrt(L / G_N)


# ------------------------------------------------------------------------------------------ the speed of sound
SOUND = [(int(r["t_C"]), float(r["c_dry"])) for r in _rows(SOUND_CSV)]
assert SOUND[0] == (0, 331.45) and dict(SOUND)[20] == 343.36 and dict(SOUND)[30] == 349.15


def newton(t_c: float) -> float:
    """sqrt(p/rho) for dry air at t_c degrees C, which is sqrt(R T/M) for an ideal gas."""
    return math.sqrt(R_GAS * (t_c + 273.15) / M_AIR)


def laplace(t_c: float) -> float:
    return math.sqrt(GAMMA_AIR) * newton(t_c)


RHO_AIR = P_ATM * M_AIR / (R_GAS * 293.15)
assert abs(RHO_AIR - 1.204) < 5e-4 and abs(math.sqrt(P_ATM / RHO_AIR) - 290.1) < 0.05

# ------------------------------------------------------------------------------------------ the orbits
_B = {r["body"]: r for r in _rows(PLANETS_CSV)}
PLANET_NAMES = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
MOON_NAMES = ["Io", "Europa", "Ganymede", "Callisto"]


def orbit(name: str) -> tuple[float, float]:
    """(a in m, T in s) of a body of nasa-planets."""
    r = _B[name]
    return float(r["a_km"]) * 1e3, float(r["period_d"]) * 86400


PLANETS = [orbit(n) for n in PLANET_NAMES]
MOONS = [orbit(n) for n in MOON_NAMES]
P_SLOPE, P_ERR, P_ICPT, _ = fit([math.log10(a) for a, _ in PLANETS], [math.log10(t) for _, t in PLANETS])
M_SLOPE, M_ERR, M_ICPT, _ = fit([math.log10(a) for a, _ in MOONS], [math.log10(t) for _, t in MOONS])
assert abs(P_SLOPE - 1.498) < 5e-4 and abs(P_ERR - 0.001) < 5e-4
assert abs(M_SLOPE - 1.5002) < 5e-5 and abs(M_ERR - 0.0001) < 5e-5
_EARTH = orbit("Earth")
K_EARTH = _EARTH[1] / _EARTH[0] ** 1.5
K_MOONS = sum(t / a**1.5 for a, t in MOONS) / 4
RATIO = K_MOONS / K_EARTH
assert abs(RATIO - 32.36) < 5e-3 and round(RATIO**2) == 1047
assert round(float(_B["Sun"]["mass_kg"]) / float(_B["Jupiter"]["mass_kg"])) == 1048
assert abs(PLANETS[-1][0] / PLANETS[0][0] - 78) < 0.5

# ------------------------------------------------------------------------------------------ the water waves
def gravity_term(lam: float) -> float:
    return math.sqrt(G_N * lam / (2 * math.pi))


def ripple_term(lam: float) -> float:
    return math.sqrt(2 * math.pi * GS / (RHO_W * lam))


def wave_speed(lam: float) -> float:
    """The speed of a wave of wavelength lam in m on water deeper than half a wavelength."""
    return math.sqrt(G_N * lam / (2 * math.pi) + 2 * math.pi * GS / (RHO_W * lam))


LAM_X = 2 * math.pi * math.sqrt(GS / (RHO_W * G_N))
V_MIN = wave_speed(LAM_X)
assert abs(LAM_X - 0.0171) < 5e-5 and abs(V_MIN - 0.231) < 5e-4 and abs(wave_speed(100) - 12.5) < 0.05

# ------------------------------------------------------------------------------------------ the lab, simulated
LAB = [(0.200, (9.09, 9.08, 9.05)), (0.500, (14.14, 14.15, 14.21)), (0.800, (17.94, 17.92, 18.03)),
       (1.100, (21.20, 21.10, 21.05)), (1.500, (24.71, 24.69, 24.70))]
LAB_T = [(L, round(sum(r) / 3, 2) / 10) for L, r in LAB]
assert [round(10 * t, 2) for _, t in LAB_T] == [9.07, 14.17, 17.96, 21.12, 24.70]
L_SLOPE, L_ERR, L_ICPT, L_ICPT_ERR = fit([math.log10(L) for L, _ in LAB_T], [math.log10(t) for _, t in LAB_T])
T1 = 10**L_ICPT
G_LAB = 4 * math.pi**2 / T1**2
G_LAB_ERR = G_LAB * 2 * math.log(10) * L_ICPT_ERR
assert abs(L_SLOPE - 0.497) < 5e-4 and abs(L_ERR - 0.003) < 5e-4
assert abs(T1 - 2.012) < 5e-4 and abs(G_LAB - 9.75) < 5e-3 and abs(G_LAB_ERR - 0.05) < 5e-3

# ------------------------------------------------------------------------------------------ the spring, simulated
SPRING = [(0.05, 0.313), (0.10, 0.446), (0.20, 0.634), (0.30, 0.781), (0.50, 0.983)]
S_SLOPE, S_ERR, S_ICPT, _ = fit([math.log10(m) for m, _ in SPRING], [math.log10(t) for _, t in SPRING])
assert abs(S_SLOPE - 0.500) < 5e-4 and abs(S_ERR - 0.006) < 5e-4 and abs(10**S_ICPT - 1.409) < 5e-4
