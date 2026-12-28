"""Q2, Chapter 4, second part: moved Gaussians, the weights of the levels, the real molecule and the data lab.

poisson(m, n) is eq:qho-poisson with the mean m. hill(x, d) is the density of the lowest state with its top at d, in
units of x_0. CHI is the anharmonicity of carbon monoxide and DEPTH the depth of the well of eq:qho-morse in eV, by
eq:qho-depth. RHO is the factor of the frequency for carbon 13. STEPS are the measured steps of CO from
data/Q2/nist-co-levels in 1/cm. line(xs, ys) is the straight line of least squares, (value at 0, slope).
band(rho) gives the lines (wave number, strength) of the band 0 to 1 at 300 K for a molecule whose frequency is rho
times that of 12C16O. Asserted: the numbers that the text prints.
"""

import math

from _q2_04 import CO, HB, HEAVY, K, KB, LEVELS, QE, STEP, WAVE, X0


def poisson(m, n):
    return math.exp(-m) * m ** n / math.factorial(n)


def hill(x, d):
    return math.exp(-(x - d) ** 2) / math.sqrt(math.pi)


def line(xs, ys):
    a, b = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - a) * (y - b) for x, y in zip(xs, ys)) / sum((x - a) ** 2 for x in xs)
    return b - slope * a, slope


CHI, RHO = -CO["a2"] / CO["w_e"], HEAVY
DEPTH = STEP / (4 * CHI)                                             # eV
BEND = math.sqrt(K / (2 * DEPTH * QE)) * 1e-12                       # b of eq:qho-morse, 1/pm
STEPS = [b[0] - a[0] for a, b in zip(LEVELS, LEVELS[1:])]
FIT = line(range(1, 11), STEPS[:10])


def morse(x):
    return DEPTH * (1 - math.exp(-BEND * x)) ** 2


def rung(n):
    return STEP * ((n + 0.5) - CHI * (n + 0.5) ** 2)                 # eV


def band(rho):
    first = CO["w_e"] * rho + 2 * CO["a2"] * rho ** 2 + 3.25 * CO["a3"] * rho ** 3

    def turn(n, j):
        b = CO["B_e"] * rho ** 2 + CO["b1"] * rho ** 3 * (n + 0.5)
        return b * j * (j + 1) - CO["D_e"] * rho ** 4 * (j * (j + 1)) ** 2

    lines = [(first + turn(1, k) - turn(0, j), max(j, k) * math.exp(-turn(0, j) * WAVE * QE / (KB * 300)))
             for j in range(41) for k in (j - 1, j + 1) if k >= 0]
    top = max(nu * s for nu, s in lines)
    return first, [(nu, nu * s / top) for nu, s in lines if nu * s > 0.004 * top]


assert [f"{poisson(4.5, n):.3f}" for n in (0, 4)] == ["0.011", "0.190"]
assert (f"{CHI:.5f}", f"{DEPTH:.2f}", f"{1 / (2 * CHI):.0f}") == ("0.00612", "10.98", "82")
assert (f"{RHO:.5f}", f"{-CO['a2'] * RHO ** 2:.3f}") == ("0.97771", "12.702")
assert f"{CO['w_e'] * RHO + 2 * CO['a2'] * RHO ** 2:.2f}" == "2096.04"
assert (f"{FIT[0]:.2f}", f"{FIT[1]:.2f}", f"{-FIT[1] / 2 / FIT[0]:.5f}") == ("2169.05", "-26.20", "0.00604")
assert f"{FIT[0] * RHO + FIT[1] * RHO ** 2:.1f}" == "2095.7"
assert f"{2 * LEVELS[1][0] - LEVELS[2][0]:.2f}" == "26.48"
assert (f"{1.5 * 0.0230 * X0 ** 2 / 2:.2f}", f"{1.5 * 0.0230 * X0 ** 2:.2f}") == ("0.39", "0.78")
assert abs(band(1.0)[0] - LEVELS[1][0]) < 0.01 and f"{band(RHO)[0]:.1f}" == "2096.1"
assert f"{HB * 2 * math.pi * 1e6 / QE:.1e}" == "4.1e-09"
