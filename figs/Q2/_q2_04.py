"""Q2, Chapter 4: the states of the harmonic oscillator, for the figures of the chapter.

Lengths in units of x_0 and energies in units of hbar omega, unless a name says otherwise. state(n, x) is psi_n of
eq:qho-states, by the recursion of the normalized states. shot(eps, x, odd) is the solution of eq:qho-unitless for
any energy, summed from the series of eq:qho-recursion, with a_0 = 1 (or a_1 = 1). outside(n) is the chance beyond the
turning points and between(f, a, b) an integral by Simpson's rule. CO holds the constants of carbon monoxide from
data/Q2/nist-co-levels: OMEGA in rad/s, K in N/m, STEP in eV and X0 in pm.
Asserted: the numbers that the text prints.
"""

import csv
import math
import os

HB, QE, CL = 1.054571817e-34, 1.602176634e-19, 299792458.0           # SI, CODATA 2022
U, KB = 1.66053906892e-27, 1.380649e-23
WAVE = 2 * math.pi * HB * CL * 100 / QE                              # eV for 1/cm

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/Q2/nist-co-levels/extract")


def rows(name):
    with open(os.path.join(DATA, name), encoding="utf8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


CO = {r["name"]: float(r["value"]) for r in rows("constants.csv")}
LEVELS = [(float(r["above_n0"]), float(r["B_n"])) for r in rows("levels.csv")]
MASS = {"H": 1.00782503, "D": 2.01410178, "C": 12.0, "13C": 13.00335484, "O": 15.99491462}


def reduced(a, b):
    return MASS[a] * MASS[b] / (MASS[a] + MASS[b])


MU = reduced("C", "O") * U
OMEGA = 2 * math.pi * CL * CO["w_e"] * 100
K, STEP, X0 = MU * OMEGA ** 2, HB * OMEGA / QE, math.sqrt(HB / (MU * OMEGA)) * 1e12


def state(n, x):
    a, b = 0.0, math.pi ** -0.25 * math.exp(-x * x / 2)
    for j in range(n):
        a, b = b, math.sqrt(2 / (j + 1)) * x * b - math.sqrt(j / (j + 1)) * a
    return b


def shot(eps, x, odd=0):
    total, term, j = 0.0, x if odd else 1.0, odd
    while True:
        total += term
        term *= (2 * j + 1 - 2 * eps) / ((j + 2) * (j + 1)) * x * x
        j += 2
        if j > 2 * x * x + 60 or term == 0:
            return total * math.exp(-x * x / 2)


def between(f, a, b, n=4000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def outside(n):
    a = math.sqrt(2 * n + 1)
    return 2 * between(lambda x: state(n, x) ** 2, a, a + 9)


assert (f"{MU / U:.3f}", f"{OMEGA:.3e}", f"{K:.0f}") == ("6.856", "4.087e+14", "1902")
assert (f"{STEP:.3f}", f"{X0:.2f}", f"{2e15 * math.pi / OMEGA:.1f}") == ("0.269", "4.76", "15.4")
assert [f"{LEVELS[n + 1][0] - LEVELS[n][0]:.0f}" for n in (0, 1, 2)] == ["2143", "2117", "2090"]
assert (f"{LEVELS[1][0] * WAVE:.3f}", f"{1e4 / LEVELS[1][0]:.2f}") == ("0.266", "4.67")
HEAVY = math.sqrt(reduced("C", "O") / reduced("13C", "O"))
assert (f"{reduced('13C', 'O'):.3f}", f"{HEAVY:.4f}", f"{HEAVY * LEVELS[1][0]:.0f}") == ("7.172", "0.9777", "2095")
assert [f"{outside(n):.3f}" for n in (0, 1, 2, 3, 10, 20)] == ["0.157", "0.112", "0.095", "0.085", "0.060", "0.048"]
assert abs(shot(2.5, 1.3) - (1 - 2 * 1.69) * math.exp(-0.845)) < 1e-12
assert f"{2 * between(lambda x: state(20, x) ** 2, 0, math.sqrt(41) / 2):.3f}" == "0.344"
assert f"{100 * math.erf(0.5):.0f}" == "52"
