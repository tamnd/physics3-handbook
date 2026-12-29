"""E3, Chapter 13: the models of the figures of the group index, metals and scattering (sections 05 to 07).

- n_silica(um): fused silica, the Sellmeier formula of Malitson (1965), read from
  data/E3/refractive-index/extract/silica-malitson.yml (refractiveindex.info, CC0), "formula 1" with the resonance
  wavelengths lambda_i in um: n^2 - 1 = sum B_i lambda^2/(lambda^2 - lambda_i^2). Valid from 0.21 to 3.71 um.
  Asserted: n = 1.44402 at 1550 nm and dn/dlambda = -1.198e-5 per nm there (ex:lim-silica-group).
- ng_silica(um) = n - lambda dn/dlambda (eq:lim-group-index) and D_silica(um) = -(lambda/c) d2n/dlambda2
  (eq:lim-fibre-spread) in ps/(nm km), by central differences of the formula.
  Asserted: n_g = 1.46260 at 1550 nm (the text, from the rounded dn/dlambda, has 1.46259); n_g - n is 0.044 at
  400 nm and 0.019 at 1550 nm; the least n_g is 1.4616 at 1.273 um (NG_MIN, LAM_ZERO); D = 21.9 ps/(nm km) at
  1550 nm, and D = 0 at LAM_ZERO.
- free(w, g): (n, kappa) of a gas of free electrons, eq:lim-free with damping, chi = -1/(w^2 - i g w), with w and g
  in units of omega_p.
- lam_p(N): the plasma wavelength 2 pi c/omega_p in nm for N free electrons per m^3. FP_COEF = 8.98 Hz and
  TEC_COEF = 40.3 m^3/s^2 of eq:lim-fp and eq:lim-tec.
- sigma(w, g): the scattering cross-section of a bound electron over sigma_T, eq:lim-scatter, w = omega/omega_0.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from _e3_13 import nk

C = 299792458.0
E = 1.602176634e-19
ME = 9.1093837015e-31
EPS0 = 8.8541878128e-12
DATA = Path(__file__).resolve().parents[2] / "data" / "E3" / "refractive-index" / "extract"


def _read_silica():
    for raw in (DATA / "silica-malitson.yml").read_text().splitlines():
        s = raw.strip()
        if s.startswith("coefficients:"):
            return [float(v) for v in s.split()[1:]]
    raise ValueError("no coefficients in silica-malitson.yml")


_c = _read_silica()
SIO2_B = (_c[1], _c[3], _c[5])
SIO2_L = (_c[2], _c[4], _c[6])
assert SIO2_B == (0.6961663, 0.4079426, 0.8974794) and SIO2_L == (0.0684043, 0.1162414, 9.896161)


def n_silica(um):
    L2 = np.asarray(um, float) ** 2
    return np.sqrt(1 + sum(b * L2 / (L2 - l * l) for b, l in zip(SIO2_B, SIO2_L, strict=True)))


_H = 1e-4  # um, the step of the differences


def dn_silica(um):
    """dn/dlambda per um."""
    um = np.asarray(um, float)
    return (n_silica(um + _H) - n_silica(um - _H)) / (2 * _H)


def ng_silica(um):
    um = np.asarray(um, float)
    return n_silica(um) - um * dn_silica(um)


def D_silica(um):
    """The dispersion parameter in ps/(nm km)."""
    um = np.asarray(um, float)
    d2 = (n_silica(um + _H) - 2 * n_silica(um) + n_silica(um - _H)) / _H ** 2   # per um^2
    return -(um * 1e-6 / C) * d2 * 1e12 * 1e12 * 1e-9 * 1e3       # s/m^2 to ps/(nm km)


def _zero():
    lo, hi = 1.2, 1.4
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if float(D_silica(m)) < 0 else (lo, m)
    return (lo + hi) / 2


LAM_ZERO = _zero()
_x = np.linspace(0.4, 2.0, 160001)
_g = ng_silica(_x)
NG_MIN, LAM_NG_MIN = float(_g.min()), float(_x[_g.argmin()])
assert round(float(n_silica(1.55)), 5) == 1.44402 and round(float(dn_silica(1.55)) / 1000, 8) == -1.198e-5
assert round(float(ng_silica(1.55)), 5) == 1.46260
assert round(float(ng_silica(0.4) - n_silica(0.4)), 3) == 0.044
assert round(float(ng_silica(1.55) - n_silica(1.55)), 3) == 0.019
assert round(NG_MIN, 4) == 1.4616 and round(LAM_NG_MIN, 3) == 1.273 and round(LAM_ZERO, 3) == 1.273
assert round(float(D_silica(1.55)), 1) == 21.9


def free(w, g):
    """(n, kappa) of free electrons, w and g in units of omega_p."""
    w = np.asarray(w, float)
    return nk(-1.0 / (w ** 2 - 1j * g * w))


def lam_p(N):
    return 2 * math.pi * C / math.sqrt(N * E * E / (EPS0 * ME)) * 1e9


FP_COEF = math.sqrt(E * E / (EPS0 * ME)) / (2 * math.pi)
TEC_COEF = E * E / (8 * math.pi ** 2 * EPS0 * ME)
assert round(FP_COEF, 2) == 8.98 and round(TEC_COEF, 1) == 40.3
assert round(lam_p(2.65e28)) == 205 and round(lam_p(1.40e28)) == 282 and round(lam_p(8.47e28)) == 115


def sigma(w, g):
    w = np.asarray(w, float)
    return w ** 4 / ((1 - w ** 2) ** 2 + (g * w) ** 2)
