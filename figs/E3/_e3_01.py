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
  of radii 1 au and 5.203 au and the synodic period 398.9 d;
- EPS0, H: the electric constant (CODATA 2022) and the Planck constant (exact);
- field(I): the amplitude E0 = sqrt(2 I / (c eps0)) of a plane wave of the irradiance I (eq:lit-irradiance);
- the simulated torch lab (sec:lit-torch-lab): the model E = I_v/(r + r0)^2 + E_b with I_v = 28.0 cd, r0 = 9 mm,
  E_b = 0.8 lx, the readings R_LAB, E_LAB, TH_LAB, EA_LAB (made once with the seed 7, a random error of 2 percent of
  the signal plus 0.2 lx, rounded to 0.1 lx), their errors, and the weighted straight-line fit of y = 1/sqrt(E - E_b)
  against r (FIT_LAB), with the numbers of the text asserted.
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

EPS0 = 8.8541878188e-12
H = 6.62607015e-34


def field(irr):
    return np.sqrt(2 * np.asarray(irr, float) / (C * EPS0))


assert round(float(field(1.0e-3 / (math.pi * 0.5e-3**2)))) == 979            # ex:lit-pointer-field
assert round(1.0e-3 / (H * C / 650e-9) / 1e15, 2) == 3.27                     # ex:lit-photon-rate

IV_LAB, R0_LAB, EB_LAB = 28.0, 0.009, 0.8
R_LAB = np.array([0.20, 0.25, 0.30, 0.40, 0.50, 0.60, 0.80, 1.00, 1.20, 1.50])
E_LAB = np.array([641.8, 420.8, 292.4, 165.0, 107.8, 74.6, 43.6, 29.3, 19.7, 12.8])
TH_LAB = np.array([0.0, 15.0, 30.0, 45.0, 60.0, 75.0])
EA_LAB = np.array([110.0, 106.0, 94.6, 75.3, 53.4, 26.5])
ES_LAB = E_LAB - EB_LAB                                    # the signal, with the background subtracted
SE_LAB = 0.02 * ES_LAB + 0.2                               # its error
Y_LAB = 1 / np.sqrt(ES_LAB)
SY_LAB = 0.5 * Y_LAB * SE_LAB / ES_LAB
RATIO_LAB = (EA_LAB - EB_LAB) / (EA_LAB[0] - EB_LAB)


def lab_fit():
    from phb.figlib import physics as ph
    return ph.linear_fit(R_LAB, Y_LAB, SY_LAB)


def _lab_checks():
    fit = lab_fit()
    iv, r0 = 1 / fit.slope**2, fit.intercept / fit.slope
    assert [round(v, 4) for v in Y_LAB] == [0.0395, 0.0488, 0.0586, 0.0780, 0.0967, 0.1164, 0.1529, 0.1873, 0.2300,
                                            0.2887]
    assert round(fit.slope, 5) == 0.18975 and round(fit.slope_err, 5) == 0.00151
    assert round(fit.intercept, 5) == 0.00158 and round(fit.intercept_err, 5) == 0.00052
    assert round(iv, 1) == 27.8 and round(2 * fit.slope_err / fit.slope**3, 1) == 0.4
    assert round(r0 * 1e3, 1) == 8.3 and round(fit.chi2, 1) == 4.1 and fit.dof == 8
    assert round(float(np.polyfit(np.log(R_LAB), np.log(ES_LAB), 1)[0]), 2) == -1.97
    assert round(float(np.polyfit(np.log(R_LAB + r0), np.log(ES_LAB), 1)[0]), 2) == -2.00
    assert [round(v, 3) for v in RATIO_LAB] == [1.0, 0.963, 0.859, 0.682, 0.482, 0.235]
    return fit, iv, r0
