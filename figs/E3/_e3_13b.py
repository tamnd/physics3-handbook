"""E3, Chapter 13, part 2: the shared data and models of the figures of dispersion and absorption (sections 03 and
04). Wavelengths in nm unless the name says um. No scipy.

- GLASSES: the 26 glasses of SCHOTT of data/E3/refractive-index/extract/glasses.csv (refractiveindex.info, CC0;
  SCHOTT 2017), each a dict with nd, Vd and the coefficients B1, C1, B2, C2, B3, C3 (C in um^2), in the order of the
  file. n_glass(name, nm): the Sellmeier formula of the glass (wavelengths in air).
- n_water(nm): water at 20 C, the four-term fit of Daimon and Masumura (2007), from extract/water-daimon-20C.yml,
  valid from 182 to 1129 nm (vacuum wavelengths). n_silica(nm): fused silica, the three-term fit of Malitson (1965),
  from extract/silica-malitson.yml (formula 1, the C are given as wavelengths in um). Asserted against the
  rounded indices of extract/indices.csv at all its 14 wavelengths (water at 12).
- F_NM, D_NM, C_NM: the F, d and C lines, 486.1327, 587.5618 and 656.2725 nm (the wavelengths of fetch.py).
- one_term(name): the one resonance fitted through the F and C indices of a glass, @eq:lim-straight: (B, lambda0 in
  nm). dmin(n, A): the minimum deviation (degrees) of a prism of apex A degrees; spread(name, A): the difference of
  the minimum deviations of the F and C lines, dmin(n_F) - dmin(n_C), which the text calls the spread from C to F.
- SEG: the table of Segelstein (1981) of extract/water-absorption.csv, as arrays (nm, alpha in 1/m).
  seg_alpha(nm): alpha interpolated linearly in log alpha between the rows.
- POPE: the absorption coefficient of pure water of Pope and Fry (1997), R. M. Pope and E. S. Fry, Absorption
  spectrum (380-700 nm) of pure water. II. Integrating cavity measurements, Applied Optics 36, 8710 to 8723 (1997),
  from 380 to 700 nm in steps of 2.5 nm, in 1/m (the paper gives 1/cm; the values here are times 100). The
  numbers are those of the table of the paper, embedded here; the repository has no file of them.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[2] / "data" / "E3" / "refractive-index" / "extract"
F_NM, D_NM, C_NM = 486.1327, 587.5618, 656.2725


def _coefs(name):
    for raw in (DATA / name).read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if s.startswith("coefficients:"):
            return [float(v) for v in s.split()[1:]]
    raise KeyError(name)


_W = _coefs("water-daimon-20C.yml")
_S = _coefs("silica-malitson.yml")
assert len(_W) == 9 and len(_S) == 7 and _W[0] == 0 and _S[0] == 0
WATER_B, WATER_C = tuple(_W[1::2]), tuple(_W[2::2])
SILICA_B, SILICA_C = tuple(_S[1::2]), tuple(c * c for c in _S[2::2])


def _sellmeier(nm, bs, cs):
    L2 = (np.asarray(nm, float) / 1000.0) ** 2
    return np.sqrt(1 + sum(b * L2 / (L2 - c) for b, c in zip(bs, cs, strict=True)))


def n_water(nm):
    return _sellmeier(nm, WATER_B, WATER_C)


def n_silica(nm):
    return _sellmeier(nm, SILICA_B, SILICA_C)


GLASSES = {}
with open(DATA / "glasses.csv", encoding="ascii") as _f:
    for _r in csv.DictReader(_f):
        GLASSES[_r["glass"]] = {k: float(v) for k, v in _r.items() if k != "glass"}
assert len(GLASSES) == 26


def n_glass(name, nm):
    g = GLASSES[name]
    return _sellmeier(nm, (g["B1"], g["B2"], g["B3"]), (g["C1"], g["C2"], g["C3"]))


# the indices of extract/indices.csv, from the same formulas
with open(DATA / "indices.csv", encoding="ascii") as _f:
    for _r in csv.DictReader(_f):
        _nm = float(_r["wavelength_nm"])
        for _key, _fn in (("water_20C", n_water), ("n_bk7", lambda x: n_glass("N-BK7", x)),
                          ("fused_silica", n_silica)):
            if _r[_key]:
                assert abs(float(_fn(_nm)) - float(_r[_key])) < 5.1e-6, (_key, _nm)


def one_term(name):
    """(B, lambda0 in nm) of the one resonance through the F and C indices of a glass."""
    yf, yc = (1 / (float(n_glass(name, x)) ** 2 - 1) for x in (F_NM, C_NM))
    xf, xc = (1e6 / x ** 2 for x in (F_NM, C_NM))
    s = (yf - yc) / (xf - xc)
    b = 1 / (yf - s * xf)
    return b, 1000.0 * math.sqrt(-s * b)


def dmin(n, A=60.0):
    return 2 * math.degrees(math.asin(n * math.sin(math.radians(A / 2)))) - A


def spread(name, A=60.0):
    return dmin(float(n_glass(name, F_NM)), A) - dmin(float(n_glass(name, C_NM)), A)


def _seg():
    nm, al = [], []
    with open(DATA / "water-absorption.csv", encoding="ascii") as f:
        for r in csv.DictReader(f):
            nm.append(float(r["wavelength_nm"]))
            al.append(float(r["alpha_per_m"]))
    return np.array(nm), np.array(al)


SEG = _seg()
assert len(SEG[0]) == 160


def seg_alpha(nm):
    return np.exp(np.interp(np.asarray(nm, float), SEG[0], np.log(SEG[1])))


_POPE = (
    0.01137, 0.01044, 0.00941, 0.00917, 0.00851, 0.00829, 0.00813, 0.00775, 0.00663, 0.00579, 0.0053, 0.00503,
    0.00473, 0.00452, 0.00444, 0.00442, 0.00454, 0.00474, 0.00478, 0.00482, 0.00495, 0.00504, 0.0053, 0.0058,
    0.00635, 0.00696, 0.00751, 0.0083, 0.00922, 0.00969, 0.00962, 0.00957, 0.00979, 0.01005, 0.01011, 0.0102,
    0.0106, 0.0109, 0.0114, 0.0121, 0.0127, 0.0131, 0.0136, 0.0144, 0.015, 0.0162, 0.0173, 0.0191, 0.0204, 0.0228,
    0.0256, 0.028, 0.0325, 0.0372, 0.0396, 0.0399, 0.0409, 0.0416, 0.0417, 0.0428, 0.0434, 0.0447, 0.0452, 0.0466,
    0.0474, 0.0489, 0.0511, 0.0537, 0.0565, 0.0593, 0.0596, 0.0606, 0.0619, 0.064, 0.0642, 0.0672, 0.0695, 0.0733,
    0.0772, 0.0836, 0.0896, 0.0989, 0.11, 0.122, 0.1351, 0.1516, 0.1672, 0.1925, 0.2224, 0.247, 0.2577, 0.2629,
    0.2644, 0.2665, 0.2678, 0.2707, 0.2755, 0.281, 0.2834, 0.2904, 0.2916, 0.2995, 0.3012, 0.3077, 0.3108, 0.322,
    0.325, 0.335, 0.34, 0.358, 0.371, 0.393, 0.41, 0.424, 0.429, 0.436, 0.439, 0.448, 0.448, 0.461, 0.465, 0.478,
    0.486, 0.502, 0.516, 0.538, 0.559, 0.592, 0.624)
POPE = (380.0 + 2.5 * np.arange(len(_POPE)), np.array(_POPE))
assert len(_POPE) == 129 and POPE[0][-1] == 700.0


def pope_alpha(nm):
    return np.interp(np.asarray(nm, float), POPE[0], POPE[1])


_lo = int(POPE[1].argmin())
assert POPE[0][_lo] == 417.5 and round(float(POPE[1][_lo]), 4) == 0.0044
assert [round(float(pope_alpha(x)), 4) for x in (450, 650, 700)] == [0.0092, 0.34, 0.624]
