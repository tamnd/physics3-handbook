"""E3, Chapter 13: the shared models and numbers of the figures of light in matter (the writer's c13a.py, c13b.py and
c13c.py, on numpy arrays). No scipy. Wavelengths in nm unless the name says um.

- W(w), root, maxima, wl_hex, wl_rgb, tint_hex: from _e3_10 and _e3_12.
- BK7_B, BK7_C: the three terms of the Sellmeier formula of SCHOTT for N-BK7 (C in um^2), read from
  data/E3/refractive-index/extract/n-bk7-schott.yml (refractiveindex.info, CC0; SCHOTT 2017), and asserted equal to
  those of n_bk7 of _e3_07. n_bk7(nm) is that formula, valid from 300 to 2500 nm (wavelengths in air).
  Asserted: n_d = 1.51680 at 587.56 nm, n_F = 1.52238 at 486.13 nm, n_C = 1.51432 at 656.27 nm, 1.50065 at 1550 nm.
  BK7_RES: the wavelengths of the three resonances, sqrt(C) = 77.5 nm, 141.5 nm and 10.18 um.
- BK7_K: the tabulated extinction index k of the same file, as two arrays (nm, k), from 300 to 2500 nm.
  bk7_k(nm): k interpolated linearly in log k (between the points of the table). bk7_T(nm, mm): the internal
  transmittance exp(-4 pi k d/lambda) of a plate d mm thick. Asserted for 10 mm: 0.302 at 300 nm, 0.574 at 310 nm,
  0.770 at 320 nm, 0.967 at 350 nm, more than 0.99 at 400 nm.
- One resonance through the F and C lines (ex:lim-bk7-resonance): ONE_B = 1.26460 and ONE_L0 = 97.53 nm from the
  rounded indices of the text. n_one(nm) = sqrt(1 + B lambda^2/(lambda^2 - lambda0^2)). Asserted: n_d 1.51672,
  1.50653 at 1550 nm, within 4e-4 of n_bk7 from 400 to 700 nm.
- chi(w, wp, g): the Lorentz susceptibility of eq:lim-chi with damping, wp^2/(1 - w^2 + i g w), with w, wp, g in units
  of omega_0 (waves as e^{i omega t}, so chi = chi' - i chi'' with chi'' >= 0).
- nk(chi): the complex index n - i kappa = sqrt(1 + chi), the root with n >= 0 and kappa >= 0; returns (n, kappa).
- refl(n, k): the reflectance at normal incidence from air, ((n - 1)^2 + k^2)/((n + 1)^2 + k^2).
- The dense model of fig:lim-complex-index, DENSE = (wp, g) = (0.6, 0.1): asserted n(0) = 1.166, the top of n 1.80
  near 0.964, its bottom 0.42 near 1.136, the top of kappa 1.28 near 1.021, R from 0.010 at 0.5 to 0.32 near 1.08.
- line(x): the index minus 1 and the extinction index of a dilute gas near its line, eq:lim-line, in units of
  kappa_max, against x = (omega - omega0)/gamma. With Delta = omega0 - omega = -x gamma, eq:lim-line gives
  n - 1 = -2x/(1 + 4 x^2) and kappa = 1/(1 + 4 x^2). Asserted: the extremes +-1/2 of n - 1 lie at x = -+1/2.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from _e3_07 import n_bk7 as _n_bk7_07
from _e3_10 import W, root  # noqa: F401
from _e3_12 import maxima, tint_hex, wl_hex, wl_rgb  # noqa: F401

DATA = Path(__file__).resolve().parents[2] / "data" / "E3" / "refractive-index" / "extract"


def _read_bk7():
    coef, ks, on = None, [], False
    for raw in (DATA / "n-bk7-schott.yml").read_text().splitlines():
        s = raw.strip()
        if s.startswith("coefficients:") and coef is None:
            coef = [float(v) for v in s.split()[1:]]
        elif s.startswith("- type: tabulated k"):
            on = True
        elif on and s.startswith("data:"):
            continue
        elif on:
            p = s.split()
            if len(p) == 2:
                try:
                    ks.append((1000.0 * float(p[0]), float(p[1])))
                    continue
                except ValueError:
                    pass
            on = False
    return coef, ks


_coef, _ks = _read_bk7()
BK7_B = (_coef[1], _coef[3], _coef[5])
BK7_C = (_coef[2], _coef[4], _coef[6])
assert BK7_B == (1.03961212, 0.231792344, 1.01046945) and BK7_C == (0.00600069867, 0.0200179144, 103.560653)
BK7_RES = tuple(1000.0 * math.sqrt(c) for c in BK7_C)
assert [round(BK7_RES[0], 1), round(BK7_RES[1], 1), round(BK7_RES[2] / 1000, 2)] == [77.5, 141.5, 10.18]
BK7_K = (np.array([p[0] for p in _ks]), np.array([p[1] for p in _ks]))
assert len(_ks) == 25 and BK7_K[0][0] == 300.0 and BK7_K[0][-1] == 2500.0


def n_bk7(nm):
    """N-BK7, the Sellmeier formula of SCHOTT; nm may be an array."""
    L2 = (np.asarray(nm, float) / 1000.0) ** 2
    return np.sqrt(1 + sum(b * L2 / (L2 - c) for b, c in zip(BK7_B, BK7_C, strict=True)))


assert abs(float(n_bk7(587.56)) - float(_n_bk7_07(587.56))) < 1e-15
assert [round(float(n_bk7(x)), 5) for x in (587.56, 486.13, 656.27, 1550.0)] == [1.51680, 1.52238, 1.51432, 1.50065]


def bk7_k(nm):
    """k of N-BK7, linear in log k between the points of the table."""
    return np.exp(np.interp(np.asarray(nm, float), BK7_K[0], np.log(BK7_K[1])))


def bk7_T(nm, mm):
    """The internal transmittance of a plate of N-BK7 mm thick."""
    nm = np.asarray(nm, float)
    return np.exp(-4 * np.pi * bk7_k(nm) * (mm * 1e6) / nm)


assert [round(float(bk7_T(x, 10)), 3) for x in (300, 310, 320, 350)] == [0.302, 0.574, 0.770, 0.967]
assert float(bk7_T(400, 10)) > 0.99

# one resonance through the F and C lines, from the rounded numbers of ex:lim-bk7-resonance
ONE_B = 1.26460
ONE_L0 = 1000.0 * math.sqrt(0.0095122)


def n_one(nm):
    L2 = (np.asarray(nm, float) / 1000.0) ** 2
    return np.sqrt(1 + ONE_B * L2 / (L2 - (ONE_L0 / 1000.0) ** 2))


assert round(ONE_L0, 2) == 97.53
assert round(float(n_one(587.56)), 5) == 1.51672 and round(float(n_one(1550.0)), 5) == 1.50653
_v = np.linspace(400, 700, 301)
assert float(np.abs(n_one(_v) - n_bk7(_v)).max()) < 4e-4


def chi(w, wp, g):
    """The Lorentz susceptibility, everything in units of omega_0."""
    w = np.asarray(w, float)
    return wp ** 2 / (1 - w ** 2 + 1j * g * w)


def nk(x):
    """(n, kappa) of n - i kappa = sqrt(1 + chi), with n >= 0 and kappa >= 0."""
    s = np.sqrt(1 + np.asarray(x, complex))      # the principal root has a real part >= 0
    return s.real, -s.imag


def refl(n, k):
    return ((n - 1) ** 2 + k ** 2) / ((n + 1) ** 2 + k ** 2)


DENSE = (0.6, 0.1)
_w = np.linspace(0.0005, 2.0, 4000)
_n, _k = nk(chi(_w, *DENSE))
_R = refl(_n, _k)
assert float(_k.min()) >= 0 and round(float(_n[0]), 3) == 1.166
_i, _j, _m, _r = int(_n.argmax()), int(_n.argmin()), int(_k.argmax()), int(_R.argmax())
assert round(float(_n[_i]), 2) == 1.80 and round(float(_w[_i]), 2) == 0.96
assert round(float(_n[_j]), 2) == 0.42 and round(float(_w[_j]), 2) == 1.14
assert round(float(_k[_m]), 2) == 1.28 and round(float(_w[_m]), 2) == 1.02
assert round(float(_R[_r]), 2) == 0.32 and 1.05 < float(_w[_r]) < 1.10
assert round(float(refl(*nk(chi(0.5, *DENSE)))), 3) == 0.010


def line(x):
    """(n - 1, kappa) near the line of a dilute gas, in units of kappa_max, at x = (omega - omega0)/gamma."""
    x = np.asarray(x, float)
    d = 1 + 4 * x ** 2
    return -2 * x / d, 1 / d


_x = np.linspace(-3, 3, 60001)
_a, _b = line(_x)
assert round(float(_a.max()), 6) == 0.5 and round(float(_x[_a.argmax()]), 3) == -0.5
assert round(float(_a.min()), 6) == -0.5 and round(float(_x[_a.argmin()]), 3) == 0.5
