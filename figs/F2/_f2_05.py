"""F2, Chapter 5: the model of the phone pendulum, its two budgets and the simulated readings that the figures share.

The readings are simulated readings, as the text says. The simulated pendulum has g = 9.8100 m/s^2, a thread of
0.7040 m, its centre of mass 0.0960 m below the top of the bag, r_g^2 = 0.00245 m^2, a mean amplitude of 0.120 rad,
air that acts with 1.4 times the buoyancy of a phone of 1980 kg/m^3, and a phone clock 30 ppm fast. Each of five runs
adds a triangular sampling error of half-width 0.010 s / 20, drawn with random.Random(20261301), and is rounded to
10 microseconds. The reader's model of eq:bdg-pendulum-model and the estimates of sec:bdg-evaluating then give the
budgets before and after the pencil. The asserts check the numbers that the text prints.
"""

import math
import random

PI = math.pi
R3 = math.sqrt(3)


def model(ell, d, T, th, k2, cair):
    """The measurement model of the phone pendulum, eq:bdg-pendulum-model, in SI units."""
    L = ell + d
    return 4 * PI ** 2 * L * (1 + k2 / L ** 2) * (1 + th ** 2 / 16) ** 2 * cair / T ** 2


# ---- the simulated truth, used only to make the readings ----
G_TRUE, ELL_TRUE, D_TRUE, K2_TRUE, TH_TRUE = 9.8100, 0.7040, 0.0960, 0.00245, 0.120
CAIR_TRUE = 1 + 1.4 * 1.20 / 1980.0
_LT = ELL_TRUE + D_TRUE
T_TRUE = 2 * PI * math.sqrt((_LT + K2_TRUE / _LT) / (G_TRUE / CAIR_TRUE)) * (1 + TH_TRUE ** 2 / 16)
_rng = random.Random(20261301)
RUNS = [round(T_TRUE * (1 + 30e-6) + (_rng.random() - _rng.random()) * 0.010 / 20, 5) for _ in range(5)]

N = len(RUNS)
TBAR = sum(RUNS) / N
S = math.sqrt(sum((t - TBAR) ** 2 for t in RUNS) / (N - 1))
S_MEAN = S / math.sqrt(N)
U_CLOCK = TBAR * 50e-6 / R3
U_T = math.hypot(S_MEAN, U_CLOCK)

# ---- the reader's estimates and standard uncertainties ----
K2 = (0.160 ** 2 + 0.075 ** 2) / 12                    # uniform slab 160 mm by 75 mm
U_ELL = math.sqrt(2 * (0.0005 / R3) ** 2 + (0.0005 / R3) ** 2)            # two ends and the class
U_D_BEFORE = 0.010 / R3                                                  # the guess, +-10 mm
U_D_AFTER = math.sqrt((0.002 / R3) ** 2 + 2 * (0.0005 / R3) ** 2 + (0.0005 / R3) ** 2)   # balance, ends, class
NAMES = ("ell", "d", "T", "th", "k2", "cair")
LABELS = {"ell": r"\ell", "d": "d", "T": "T", "th": r"\theta_0", "k2": r"r_\mathrm{g}^2", "cair": r"C_\mathrm{b}"}
AFTER_X = dict(ell=0.7040, d=0.0960, T=TBAR, th=0.120, k2=K2, cair=1 + 1.2 / 1980)
AFTER_U = dict(ell=U_ELL, d=U_D_AFTER, T=U_T, th=0.010 / R3, k2=0.2 * K2, cair=0.5 * 1.2 / 1980)
BEFORE_X = dict(AFTER_X, d=0.1000)
BEFORE_U = dict(AFTER_U, d=U_D_BEFORE)


def budget(x, u):
    """The value of g, the signed change of g for a step of +u(x_i) in each input, and u_c."""
    g = model(**x)
    ch = {k: model(**dict(x, **{k: x[k] + u[k]})) - g for k in NAMES}
    return g, ch, math.sqrt(sum(v * v for v in ch.values()))


def without(ch, uc, k, f):
    """u_c when the contribution of input k is divided by f."""
    return math.sqrt(uc ** 2 - ch[k] ** 2 * (1 - 1 / f ** 2))


G_B, CH_B, UC_B = budget(BEFORE_X, BEFORE_U)
G_A, CH_A, UC_A = budget(AFTER_X, AFTER_U)
SHARE_A = {k: 100 * CH_A[k] ** 2 / UC_A ** 2 for k in NAMES}
G_PLAIN = 4 * PI ** 2 * 0.800 / TBAR ** 2

assert RUNS == [1.80000, 1.80042, 1.80007, 1.80008, 1.80056]
assert (round(TBAR, 6), round(S * 1e3, 3), round(S_MEAN * 1e3, 4)) == (1.800226, 0.248, 0.1109)
assert (round(U_CLOCK * 1e3, 4), round(U_T * 1e3, 4)) == (0.0520, 0.1225)
assert (round(U_ELL * 1e3, 3), round(U_D_BEFORE * 1e3, 2), round(U_D_AFTER * 1e3, 3)) == (0.500, 5.77, 1.258)
assert (round(K2, 6), round(1.2 / 1980 + 1, 6)) == (0.002602, 1.000606)
assert (round(G_B, 6), round(UC_B, 6), round(100 * CH_B["d"] ** 2 / UC_B ** 2, 1)) == (9.857140, 0.071020, 97.8)
assert [round(CH_B[k], 6) for k in NAMES] == [0.006081, 0.070218, -0.001341, 0.001747, 0.007904, 0.002985]
assert (round(G_A, 6), round(UC_A, 6)) == (9.808494, 0.018651)
assert [round(CH_A[k], 6) for k in NAMES] == [0.006081, 0.015303, -0.001334, 0.001738, 0.007943, 0.002970]
assert [round(SHARE_A[k], 1) for k in NAMES] == [10.6, 67.3, 0.5, 0.9, 18.1, 2.5]
assert [round(without(CH_A, UC_A, k, 2), 6) for k in ("d", "k2", "ell")] == [0.013124, 0.017336, 0.017893]
assert [round(without(CH_A, UC_A, k, 1e9), 4) for k in ("d", "k2", "ell")] == [0.0107, 0.0169, 0.0176]
assert round(G_PLAIN, 4) == 9.7453 and abs(G_A - G_TRUE) / UC_A < 0.09
