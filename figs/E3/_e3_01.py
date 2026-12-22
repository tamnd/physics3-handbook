"""E3, Chapter 1: the shared models and numbers of the figures of What light is.

- C: the speed of light, exact (constants.yaml); AU: the astronomical unit, exact (IAU 2012);
- SUN_ANGLE: the angle of the Sun's disc, 1.392e9 m / 1.496e11 m = 9.30 mrad;
- pinhole_blur(a, d, lam): the blur of a point in a pinhole camera, the hole a plus the diffraction spot 2.44 lam d / a;
- fresnel(w): the Fresnel integrals C(w) and S(w), by Simpson's rule on a fine grid (no scipy);
- edge(x, lam, L): the irradiance behind a straight edge, relative to the open beam, x > 0 on the lit side;
- slit(x, a, lam, L): the irradiance behind a slit of width a, relative to the open beam, by direct quadrature of the
  Fresnel integral over the slit;
- fizeau(f): the fraction of the light that comes back through Fizeau's wheel (N = 720 teeth, L = 8633 m) at f turns
  per second, for a narrow beam and teeth as wide as the gaps: 1 - 2 |s - round(s)| with s = 2 L N f / c;
- io_delay(t): the extra light time of an eclipse of Io, t days after Jupiter is opposite the Sun, for circular orbits
  of radii 1 au and 5.203 au and the synodic period 398.9 d.
"""

from __future__ import annotations

import math

import numpy as np

C = 299792458.0
AU = 1.495978707e11
SUN_ANGLE = 1.392e9 / 1.496e11
assert round(SUN_ANGLE * 1e3, 2) == 9.30


def pinhole_blur(a, d=1.0, lam=550e-9):
    return a + 2.44 * lam * d / a


A_BEST = math.sqrt(2.44 * 550e-9 * 1.0)
assert round(A_BEST * 1e3, 2) == 1.16 and round(pinhole_blur(A_BEST) * 1e3, 2) == 2.32

_T = np.linspace(0.0, 10.0, 200001)
_CI = np.concatenate([[0.0], np.cumsum((np.cos(np.pi * _T**2 / 2)[1:] + np.cos(np.pi * _T**2 / 2)[:-1]) / 2)])
_SI = np.concatenate([[0.0], np.cumsum((np.sin(np.pi * _T**2 / 2)[1:] + np.sin(np.pi * _T**2 / 2)[:-1]) / 2)])
_CI *= _T[1]
_SI *= _T[1]


def fresnel(w):
    w = np.asarray(w, float)
    s = np.sign(w)
    a = np.abs(w)
    return s * np.interp(a, _T, _CI), s * np.interp(a, _T, _SI)


assert abs(fresnel(1.0)[0] - 0.779893) < 1e-5 and abs(fresnel(1.0)[1] - 0.438259) < 1e-5


def edge(x, lam=650e-9, L=2.0):
    cc, ss = fresnel(np.asarray(x, float) * math.sqrt(2 / (lam * L)))
    return 0.5 * ((cc + 0.5) ** 2 + (ss + 0.5) ** 2)


_W = np.linspace(0.5, 2.0, 15001)
_I = edge(_W * math.sqrt(650e-9 * 2.0 / 2))
W1, I1 = _W[np.argmax(_I)], _I.max()
assert abs(W1 - 1.217) < 0.002 and abs(I1 - 1.370) < 0.002          # the first bright fringe
X1 = W1 * math.sqrt(650e-9 * 2.0 / 2)
assert round(X1 * 1e3, 2) == 0.98
assert abs(edge(0.0) - 0.25) < 1e-9                                  # a quarter at the edge of the shadow


def slit(x, a, lam=650e-9, L=2.0, n=8001):
    xi = np.linspace(-a / 2, a / 2, n)
    wts = np.ones(n)
    wts[1:-1:2], wts[2:-1:2] = 4, 2
    wts *= (xi[1] - xi[0]) / 3
    x = np.atleast_1d(np.asarray(x, float))
    ph = np.exp(-1j * np.pi * (x[:, None] - xi[None, :]) ** 2 / (lam * L))
    u = ph @ wts
    return np.abs(u) ** 2 / (lam * L)


_s = slit(np.array([0.0, 650e-9 * 2.0 / 0.05e-3]), 0.05e-3)
assert abs(_s[1] / _s[0]) < 1e-3                                     # far field: the first zero at lam L / a = 26 mm


N_TEETH, L_FIZ = 720, 8633.0
F_DARK = C / (4 * N_TEETH * L_FIZ)
assert round(F_DARK, 2) == 12.06


def fizeau(f):
    s = 2 * L_FIZ * N_TEETH * np.asarray(f, float) / C
    return 1 - 2 * np.abs(s - np.round(s))


assert abs(fizeau(F_DARK)) < 1e-12 and abs(fizeau(2 * F_DARK) - 1) < 1e-12

R_J, T_SYN = 5.203, 1 / (1 - 1 / 11.86) * 365.25
assert round(T_SYN, 1) == 398.9


def io_delay(t):
    d = np.sqrt(1 + R_J**2 - 2 * R_J * np.cos(2 * np.pi * np.asarray(t, float) / T_SYN))
    return (d - (R_J - 1)) * AU / C


assert round(io_delay(T_SYN / 2) / 60, 1) == 16.6
