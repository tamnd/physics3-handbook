"""F4, Chapter 6: the shared numbers and tools of the figures of diffusion and waves (sections 1 and 2).

- the drop of the opening: a food dye in set gelatine with D = 4.0e-10 m^2/s and the starting width sigma0 = 1.0 mm,
  sigma^2 = sigma0^2 + 2 D t: 3.88, 70.12 and 208.36 mm^2 at 1 h, 1 day and 3 days (asserted);
- the hot spot on a thin copper rod: D = 1.16e-4 m^2/s (401 / (8960 * 385) = 1.1625e-4, rounded), a Gaussian bump
  40 K high and sigma0 = 2.0 mm wide at t = 0; widths 3.95, 7.10 and 13.8 mm and peaks 20.3, 11.3 and 5.81 K at 0.05,
  0.2 and 0.8 s (asserted);
- the guitar string: plain steel 0.254 mm across, density 7850 kg/m^3, length 0.648 m, E at 329.63 Hz, so
  mu = 3.9777e-4 kg/m, c = 2 L f = 427.20 m/s and F_T = 72.592 N (asserted);
- air at 20 C: gamma = 1.400, p0 = 101325 Pa, rho0 = 1.204 kg/m^3, c = 343.25 m/s (asserted);
- gauss(x, s, h): the bump h exp(-x^2 / (2 s^2)); width(s0, d, t): sqrt(s0^2 + 2 d t).
"""

from __future__ import annotations

import math

import numpy as np

D_DYE, S0_DYE = 4.0e-10, 1.0e-3
T_DYE = (3600.0, 86400.0, 3 * 86400.0)


def width(s0, d, t):
    return np.sqrt(s0 * s0 + 2 * d * np.asarray(t, float))


S_DYE = [float(width(S0_DYE, D_DYE, t)) for t in T_DYE]
assert [round(s * s * 1e6, 2) for s in S_DYE] == [3.88, 70.12, 208.36]
assert [round(s * 1e3, 1) for s in S_DYE] == [2.0, 8.4, 14.4]

D_CU, S0_CU, H_CU = 1.16e-4, 2.0e-3, 40.0
assert round(401 / (8960 * 385), 6) == 0.000116
T_CU = (0.0, 0.05, 0.2, 0.8)
S_CU = [float(width(S0_CU, D_CU, t)) for t in T_CU]
P_CU = [H_CU * S0_CU / s for s in S_CU]
assert [round(s * 1e3, 2) for s in S_CU[1:3]] == [3.95, 7.10] and round(S_CU[3] * 1e3, 1) == 13.8
assert [round(p, 1) for p in P_CU[1:3]] == [20.3, 11.3] and round(P_CU[3], 2) == 5.81

RHO_ST, D_WIRE, L_G, F_E = 7850.0, 0.254e-3, 0.648, 329.63
MU_G = RHO_ST * math.pi * D_WIRE ** 2 / 4
C_G = 2 * L_G * F_E
FT_G = MU_G * C_G ** 2
assert round(MU_G, 8) == 3.9777e-4 and round(C_G, 2) == 427.20 and round(FT_G, 3) == 72.592

GAMMA, P0, RHO_AIR = 1.400, 101325.0, 1.204
C_AIR = math.sqrt(GAMMA * P0 / RHO_AIR)
assert round(C_AIR, 2) == 343.25


def gauss(x, s, h=1.0):
    x = np.asarray(x, float)
    return h * np.exp(-x * x / (2 * s * s))
