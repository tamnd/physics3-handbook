"""E1, Chapter 11: the simulated run of lab:lac-nail-transformer and lab:lac-nail-lc. Not a measurement.

The numbers come from the formulas of the text with random errors, from a fixed seed, so that the figures and the text
agree. Part 1: a primary of N1 = 200 turns on an iron nail, with L1 = 1.19 mH and the wire resistance 1.07 ohm, in
series with Rs = 33.0 ohm, driven by the phone at 400 Hz with 0.500 V rms. A secondary of 400 turns, wound over the
primary, has taps at 50, 100 and 200 turns; 95 percent of the flux of the primary passes through its turns. The meter
reads to 0.1 mV, with a random error of 0.3 mV. Part 2: the whole secondary (L2 = 4.70 mH, wire resistance 2.4 ohm)
in parallel with a capacitor, fed through 1.00 kilohm; the peak of the voltage across the pair is found to 1 percent.
"""

from __future__ import annotations

import math

import numpy as np

RNG = np.random.default_rng(1832)

# ------------------------------------------------------------------------------------------ part 1: the ratio
F1 = 400.0                      # Hz
W1 = 2 * math.pi * F1
N1 = 200
N2 = np.array([50, 100, 200, 400])
L1, R1, RS, VOUT, K = 1.19e-3, 1.07, 33.0, 0.500, 0.95
R1_READ = 1.1                   # ohm, the multimeter on its 200 ohm range
I1 = VOUT / abs(RS + R1 + 1j * W1 * L1)
Z1 = abs(R1 + 1j * W1 * L1)


def _read(v, err=0.3e-3, digits=4):
    return np.round(v + RNG.normal(0, err, np.shape(v)), digits)


VR = _read(np.full(4, I1 * RS), 1e-3, 3)              # V, across Rs on the 2 V range, one reading with each tap
V1 = _read(np.full(4, I1 * Z1))
V2 = _read(K * N2 / N1 * W1 * L1 * I1)
X = N2 / N1
Y = V2 / V1
SLOPE = float((X * Y).sum() / (X * X).sum())        # the line through the origin, least squares
SLOPE_ERR = float(math.sqrt(((Y - SLOPE * X) ** 2).sum() / (len(X) - 1) / (X * X).sum()))

I_MEAN = float(VR.mean() / RS)
Z1_MEAN = float(V1.mean() / I_MEAN)
WL1 = math.sqrt(Z1_MEAN ** 2 - R1_READ ** 2)
L1_FOUND = WL1 / W1
FRAC = WL1 / Z1_MEAN                                    # the part of V1 that is the emf of the primary
K_FOUND = SLOPE / FRAC

# ------------------------------------------------------------------------------------------ part 2: LC
L2, R2, RF = 4.70e-3, 2.4, 1000.0
C_READ = np.array([4.62, 10.3, 21.5, 48.1]) * 1e-6     # F, the capacitance range of the multimeter


def tank(f, C):
    """|V across the pair| / V_out for the coil (L2, R2) in parallel with C, fed through RF."""
    w = 2 * math.pi * np.asarray(f, float)
    zl = R2 + 1j * w * L2
    zc = 1 / (1j * w * C)
    zp = zl * zc / (zl + zc)
    return np.abs(zp / (zp + RF))


def peak(C):
    fs = np.linspace(100, 3000, 290001)
    return float(fs[np.argmax(tank(fs, C))])


F_TRUE = np.array([peak(C) for C in C_READ])
F_PEAK = np.round(F_TRUE * (1 + RNG.normal(0, 0.01, 4)))
F_ERR = np.round(0.01 * F_PEAK, 0)
XC = 1 / C_READ                                         # 1/F
YC = F_PEAK ** 2                                        # Hz^2
_w = 1 / (2 * F_PEAK * F_ERR) ** 2
SLOPE2 = float((_w * XC * YC).sum() / (_w * XC * XC).sum())
SLOPE2_ERR = float(1 / math.sqrt((_w * XC * XC).sum()))
L2_FOUND = 1 / (4 * math.pi ** 2 * SLOPE2)
L2_ERR = L2_FOUND * SLOPE2_ERR / SLOPE2

# the numbers that the text prints
assert list(VR) == [0.481, 0.482, 0.482, 0.482]
assert [round(v * 1e3, 1) for v in V1] == [46.6, 46.1, 46.5, 46.4]
assert [round(v * 1e3, 1) for v in V2] == [11.0, 20.7, 41.5, 83.1]
assert [round(float(y), 3) for y in Y] == [0.236, 0.449, 0.892, 1.791]
assert (round(SLOPE, 3), round(SLOPE_ERR, 3)) == (0.896, 0.003)
assert abs(float(VR.mean()) - 0.48175) < 1e-12 and round(I_MEAN * 1e3, 2) == 14.60     # the text rounds 0.48175 up
assert (round(Z1_MEAN, 3), round(WL1, 3), round(L1_FOUND * 1e3, 2), round(FRAC, 3)) == (3.178, 2.982, 1.19, 0.938)
assert round(K_FOUND, 3) == 0.955 and round(float(V1.mean()) * 1e3, 1) == 46.4
assert list(F_PEAK) == [1078, 718, 500, 333] and list(F_ERR) == [11, 7, 5, 3]
assert (round(SLOPE2, 2), round(SLOPE2_ERR, 2)) == (5.35, 0.05)
assert (round(L2_FOUND * 1e3, 2), round(L2_ERR * 1e3, 2)) == (4.74, 0.05)
assert round(round(L2_FOUND * 1e3, 2) / round(L1_FOUND * 1e3, 2), 2) == 3.98     # the text divides the rounded 4.74 by 1.19

if __name__ == "__main__":
    print("I1", I1, "Z1", Z1, "wL1", W1 * L1)
    print("VR", VR, "V1", V1, "V2", V2)
    print("Y", Y, "slope", SLOPE, SLOPE_ERR)
    print("I", I_MEAN, "Z1", Z1_MEAN, "wL1", WL1, "L1", L1_FOUND, "frac", FRAC, "k", K_FOUND)
    print("f ideal", 1 / (2 * math.pi * np.sqrt(L2 * C_READ)), "peak", F_TRUE, "read", F_PEAK, F_ERR)
    print("slope2", SLOPE2, SLOPE2_ERR, "L2", L2_FOUND, L2_ERR)
    print("tank peak height", [float(tank(peak(C), C)) for C in C_READ], "Q", [2*math.pi*peak(C)*L2/R2 for C in C_READ])
    print("M", K_FOUND * math.sqrt(L1_FOUND * L2_FOUND), "ratio L2/L1", L2_FOUND / L1_FOUND)
