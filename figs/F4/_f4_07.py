"""F4, Chapter 7: the shared numbers and tools of the figures of separation of variables (sections 1 to 4).

- the aluminium rod: k = 237 W/(m K), rho = 2700 kg/m^3, c_p = 897 J/(kg K), so D = 9.7857e-5 m^2/s, rounded to
  D_AL = 9.79e-5 m^2/s; L = 0.30 m; with both ends at 0 C the first mode has tau1 = L^2/(pi^2 D) = 93.145 s (asserted);
- fixed(x, t, b): the sum of the sine modes b_n sin(n pi x/L) exp(-n^2 t/tau1) on the aluminium rod;
- the tent of ex:sep-tent: u0 = 60 K, b_n = 8 u0 sin(n pi/2)/(n^2 pi^2), b1 = 48.634 K, the middle 25.554 C after 60 s
  (asserted);
- the rod with its ends at 0 C and 100 C from 20 C: the line 100 C x/L plus the sine modes of
  b_n = 40 K (1 - (-1)^n)/(n pi) + 200 K (-1)^n/(n pi);
- the insulated rod with its halves at 60 C and 20 C: a0 = 40 C and a_n = 80 K sin(n pi/2)/(n pi);
- the rod of the opening: the lower end at 70 C, the top insulated, the start 20 C; quarter(x, t) from the modes
  sin(kappa_n x), kappa_n = (2n - 1) pi/(2L), with the weights -200 K/((2n - 1) pi); tau1 = 4 L^2/(pi^2 D) = 372.58 s,
  the sensors at 7.5, 15, 22.5 and 30 cm, the top within 1 K after 1547.5 s (asserted);
- the guitar string of ex:pde-guitar: L = 0.648 m, f1 = 329.63 Hz, c = 427.20 m/s, mu = 3.9777e-4 kg/m, F_T = 72.592 N;
  pluck(n, d, h), the weight of mode n of a pluck of height h at d; share(n, d), the share of the energy in mode n,
  sin^2(n pi d/L)/n^2 divided by pi^2 (d/L)(1 - d/L)/2 (asserted against the sum).
"""

from __future__ import annotations

import math

import numpy as np

K_AL, RHO_AL, C_AL = 237.0, 2700.0, 897.0
assert round(K_AL / (RHO_AL * C_AL), 9) == 9.7857e-5
D_AL, L_AL = 9.79e-5, 0.30
TAU1 = L_AL ** 2 / (math.pi ** 2 * D_AL)
assert round(TAU1, 3) == 93.145


def fixed(x, t, b, L=L_AL, tau=TAU1):
    """The sum of b_n sin(n pi x/L) exp(-n^2 t/tau) for n = 1, 2, ...; x in m, t in s, b in K."""
    x = np.asarray(x, float)
    return sum(bn * np.sin(n * math.pi * x / L) * math.exp(-n * n * t / tau) for n, bn in enumerate(b, 1))


U0_TENT = 60.0


def tent_b(n, u0=U0_TENT):
    return 8 * u0 * math.sin(n * math.pi / 2) / (n * n * math.pi ** 2) if n % 2 else 0.0


B_TENT = [tent_b(n) for n in range(1, 100)]
assert [round(B_TENT[k], 4) for k in (0, 2, 4)] == [48.6342, -5.4038, 1.9454]
assert round(float(fixed(L_AL / 2, 60.0, B_TENT)), 3) == 25.554


def tent0(x, u0=U0_TENT, L=L_AL):
    x = np.asarray(x, float)
    return np.where(x < L / 2, 2 * u0 * x / L, 2 * u0 * (L - x) / L)


def hot_b(n):
    """The weights of the transient of the rod with its ends at 0 C and 100 C, from 20 C."""
    return 40 * (1 - (-1) ** n) / (n * math.pi) + 200 * (-1) ** n / (n * math.pi)


B_HOT = [hot_b(n) for n in range(1, 400)]
assert [round(B_HOT[k], 3) for k in range(3)] == [-38.197, 31.831, -12.732]


def hot(x, t):
    return 100.0 * np.asarray(x, float) / L_AL + fixed(x, t, B_HOT)


assert round(float(hot(L_AL / 2, 60.0)), 1) == 30.0 and round(float(hot(L_AL / 2, 300.0)), 1) == 48.5


def even_a(n):
    return 80 * math.sin(n * math.pi / 2) / (n * math.pi)


A_EVEN = [even_a(n) for n in range(1, 400)]


def even(x, t):
    x = np.asarray(x, float)
    return 40.0 + sum(an * np.cos(n * math.pi * x / L_AL) * math.exp(-n * n * t / TAU1)
                      for n, an in enumerate(A_EVEN, 1))


assert round(A_EVEN[0], 3) == 25.465 and round(TAU1 * math.log(A_EVEN[0]), 1) == 301.5

T_WATER, T_ROOM = 70.0, 20.0
TAUQ = 4 * L_AL ** 2 / (math.pi ** 2 * D_AL)
assert round(TAUQ, 2) == 372.58
X_SENS = (0.075, 0.15, 0.225, 0.30)


def quarter(x, t, n_modes=400, L=L_AL, D=D_AL, top=T_WATER, start=T_ROOM):
    """The rod with the end x = 0 held at `top` and the end x = L insulated, from `start`."""
    x = np.asarray(x, float)
    s = np.zeros_like(x)
    for n in range(1, n_modes + 1):
        k = (2 * n - 1) * math.pi / (2 * L)
        s = s + 4 / ((2 * n - 1) * math.pi) * np.sin(k * x) * math.exp(-D * k * k * t)
    return top - (top - start) * s


assert [round(float(quarter(x, 600.0)), 1) for x in X_SENS] == [65.1, 61.0, 58.2, 57.3]
assert round(TAUQ * math.log(200 / math.pi), 1) == 1547.5

L_G, F_E = 0.648, 329.63
MU_G = 7850.0 * math.pi * 0.254e-3 ** 2 / 4
C_G = 2 * L_G * F_E
FT_G = MU_G * C_G ** 2
assert round(C_G, 2) == 427.20 and round(FT_G, 3) == 72.592
H_PL = 2.0e-3


def pluck(n, d, h=H_PL, L=L_G):
    """The weight of mode n of a string plucked to the height h at d."""
    return 2 * h * L * L / (n * n * math.pi ** 2 * d * (L - d)) * math.sin(n * math.pi * d / L)


def share(n, frac):
    """The share of the energy of a pluck at d = frac L in mode n."""
    return math.sin(n * math.pi * frac) ** 2 / (n * n) / (math.pi ** 2 * frac * (1 - frac) / 2)


assert abs(sum(share(n, 0.2) for n in range(1, 200001)) - 1) < 1e-5
assert [round(100 * share(n, 0.2), 2) for n in range(1, 5)] == [43.76, 28.64, 12.73, 2.73]
assert round(pluck(1, L_G / 5) * 1e3, 4) == 1.4889 and round(pluck(3, L_G / 5) * 1e3, 5) == 0.26767
E_PL = FT_G * H_PL ** 2 * L_G / (2 * (L_G / 5) * (L_G * 4 / 5))
assert round(E_PL * 1e3, 4) == 1.4003
assert abs(MU_G * L_G / 4 * (2 * math.pi * F_E) ** 2 * pluck(1, L_G / 5) ** 2 - share(1, 0.2) * E_PL) < 1e-9


def string_shape(x, t, frac, n_modes=400, h=H_PL, L=L_G):
    """The plucked string at the time t, from the series."""
    x = np.asarray(x, float)
    return sum(pluck(n, frac * L, h, L) * np.sin(n * math.pi * x / L) * math.cos(2 * math.pi * n * F_E * t)
               for n in range(1, n_modes + 1))
