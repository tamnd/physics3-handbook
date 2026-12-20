"""Shared numbers and models for M2, Chapter 10 (Dispersion), Sections 10.3 and 10.4 (worker B).

Each figure and the text use the numbers of this file, so that they agree. The asserts check the numbers that the
text prints.

The stiff string: omega^2 = v^2 k^2 + beta k^4. With hinged ends, f_n = n (v/2L) sqrt(1 + B n^2), so that
f_n/(n f_1) = sqrt((1 + B n^2)/(1 + B)), B = pi^3 Y d^4/(64 F_T L^2).
Water: omega^2 = (g k + gamma_s k^3/rho) tanh(k h), stated in the text, derived in M5.
"""

import math

G = 9.81                 # m/s^2, \const{g} of the text
GAMMA_S = 0.0728         # N/m, surface tension of clean water at 20 C
RHO_W = 998.0            # kg/m^3, density of water at 20 C

CENTS = 1200 / math.log(2)          # cents per unit of ln(f2/f1)

# ------------------------------------------------------------------------------------------------- the stiff string
Y_STEEL = 2.0e11         # Pa: Q/rho = 25.5e10 (cm/s)^2 of young1952 times rho = 7860 kg/m^3 of stulov2008
RHO_STEEL = 7860.0       # kg/m^3, stulov2008


def B_wire(d, L, FT, Y=Y_STEEL):
    """The inharmonicity of a round wire of diameter d, length L and tension FT."""
    return math.pi ** 3 * Y * d ** 4 / (64 * FT * L ** 2)


def ratio(n, B):
    """f_n/(n f_1) of a stiff string with hinged ends."""
    return math.sqrt((1 + B * n * n) / (1 + B))


def cents(r):
    return CENTS * math.log(r)


# Plain steel strings of the Estonia-Minion grand piano, Table 1 of stulov2008: (f in Hz, L in m, F_T in N, d in m)
STULOV = {"D3": (146.8, 0.9641, 626.0, 1.125e-3), "A4": (440.0, 0.3993, 687.0, 0.950e-3),
          "A5": (880.0, 0.2083, 672.0, 0.900e-3)}
SEMI = {"D3": -10, "A4": 9, "A5": 21}           # semitones above middle C (C4)
B_STULOV = {k: B_wire(v[3], v[1], v[2]) for k, v in STULOV.items()}
B_A4 = B_STULOV["A4"]
assert f"{B_A4:.1e}" == "7.2e-04" and f"{B_STULOV['A5']:.2e}" == "2.18e-03" and f"{B_STULOV['D3']:.1e}" == "2.7e-04"
# the tension agrees with F_T = pi rho (L f d)^2 for each plain string
for _f, _L, _T, _d in STULOV.values():
    assert abs(math.pi * RHO_STEEL * (_L * _f * _d) ** 2 / _T - 1) < 0.002

# young1952: the second mode of the middle C string is about 1.2 cents sharp of the stiffness-free mode (his
# "basic inharmonicity", CENTS/2 * B n^2), and above middle C the inharmonicity doubles every eight semitones.
B_C4 = 1.2 / (CENTS / 2 * 4)
assert f"{B_C4:.1e}" == "3.5e-04"


def B_young(s):
    """Young's rule: B of the plain string s semitones above middle C (s >= 0)."""
    return B_C4 * 2 ** (s / 8)


assert f"{B_young(9):.1e}" == "7.6e-04" and f"{B_young(21):.2e}" == "2.14e-03"
assert f"{cents(ratio(2, B_A4)):.1f}" == "1.9" and round(cents(ratio(8, B_A4))) == 38
assert f"{cents(ratio(2, B_C4)):.1f}" == "0.9"

# fletcher1962, Table I: the observed frequencies (Hz) of the partials n = 1 to 49 of the lowest note of a good
# upright piano (A0), and the B of their fit.
FBS_A0 = [27.5, 55, 83, 111, 138, 166, 193, 222, 251, 281, 311, 340, 371, 402, 435, 467, 501, 534, 569, 605, 641,
          677, 715, 753, 793, 835, 876, 917, 959, 1003, 1049, 1094, 1144, 1189, 1237, 1287, 1336, 1386, 1440, 1495,
          1550, 1602, 1659, 1716, 1776, 1834, 1884, 1940, 1997]
FBS_A0_B = 0.00053
# fletcher1962, Table III: the partials n = 1 to 20 of G2 (98 Hz) of the same piano; their fit gives B = 0.00015.
FBS_G2 = [98, 196, 294, 392, 492, 590, 689, 788, 889, 989, 1087, 1189, 1291, 1392, 1494, 1599, 1701, 1805, 1913,
          2019]
FBS_G2_B = 0.00015
assert len(FBS_A0) == 49 and len(FBS_G2) == 20
assert round(cents(FBS_A0[15] / (16 * FBS_A0[0]))) == 103 and round(cents(FBS_A0[48] / (49 * FBS_A0[0]))) == 681


def fit_B(fs):
    """The least-squares slope of (f_n/(n f_1))^2 - 1 against n^2 - 1 (a line through the first point)."""
    xs = [n * n - 1 for n in range(1, len(fs) + 1)]
    ys = [(f / (n * fs[0])) ** 2 - 1 for n, f in enumerate(fs, 1)]
    return sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)


assert f"{fit_B(FBS_G2):.1e}" == "1.5e-04"

# ---------------------------------------------------------------------------------------------------- water waves


def omega_w(k, h=math.inf, gamma=GAMMA_S):
    """omega(k) of waves on water of depth h."""
    t = 1.0 if h == math.inf else math.tanh(k * h)
    return math.sqrt((G * k + gamma * k ** 3 / RHO_W) * t)


def vp_w(k, h=math.inf, gamma=GAMMA_S):
    return omega_w(k, h, gamma) / k


def vg_w(k, h=math.inf, gamma=GAMMA_S, dk=1e-6):
    return (omega_w(k * (1 + dk), h, gamma) - omega_w(k * (1 - dk), h, gamma)) / (2 * k * dk)


K_MIN = math.sqrt(RHO_W * G / GAMMA_S)            # rad/m, where the two terms of deep water are equal
LAM_MIN = 2 * math.pi / K_MIN                     # m
V_MIN = (4 * G * GAMMA_S / RHO_W) ** 0.25         # m/s, the least phase speed
assert f"{100 * LAM_MIN:.2f}" == "1.71" and f"{V_MIN:.3f}" == "0.231"
assert abs(vp_w(K_MIN) - V_MIN) < 1e-12 and abs(vg_w(K_MIN) / vp_w(K_MIN) - 1) < 1e-6

# deep water, period 10 s
T_SWELL = 10.0
W_SWELL = 2 * math.pi / T_SWELL
K_SWELL = W_SWELL ** 2 / G
assert f"{W_SWELL:.3f}" == "0.628" and f"{K_SWELL:.4f}" == "0.0402" and round(2 * math.pi / K_SWELL) == 156
assert f"{W_SWELL / K_SWELL:.1f}" == "15.6" and f"{W_SWELL / K_SWELL / 2:.1f}" == "7.8"

# tsunami
H_OCEAN = 4000.0
V_TSUNAMI = math.sqrt(G * H_OCEAN)
assert round(V_TSUNAMI) == 198 and round(3.6 * V_TSUNAMI) == 713
assert f"{math.sqrt(G * 10):.1f}" == "9.9" and f"{math.sqrt(G * 100):.1f}" == "31.3"
