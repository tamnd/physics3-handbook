"""E3, Chapter 13: the models of the figures of the blue sky (fig:lim-sky) and of the water prism lab
(fig:lim-lab-setup, fig:lim-lab-fit), from the writer's sky0.py, lab13.py and lab13b.py. Wavelengths in nm.

The sky (der:lim-air, eq:lim-zenith):
- edlen(nm): n - 1 of standard air at 15 C and 1 atm by Edlen (1966), with the vacuum wavenumber s = 1/lambda in
  1/um: (n - 1) 1e8 = 8342.13 + 2406030/(130 - s^2) + 15997/(38.9 - s^2). Asserted: 2.778e-4 at 550 nm, 2.805e-4 at
  450 nm and 2.758e-4 at 700 nm, as the text gives.
- sigma_air(nm) = (32 pi^3/3) (n - 1)^2/(N^2 lambda^4), eq:lim-rayleigh-air, with N = 2.547e25 m^-3. Asserted:
  4.30e-31 m^2 at 550 nm and 1.59e-30 m^2 at 400 nm; beta = N sigma = 1.10e-5 1/m, 91 km of air.
- tau(nm): the optical depth straight up, COLUMN sigma_air KING, with the column COLUMN = 2.15e29 m^-2 (101325 N over
  m g with m = 4.81e-26 kg: 2.148e29, asserted) and the factor KING = 1.05 of Bodhaine et al. Asserted: COLUMN
  sigma = 0.092 at 550 nm (the text), and tau = 0.097 at 550 nm with the factor. The ratio of the cross-sections at
  450 and 700 nm is 6.06 (ex:lim-blue-red).
- airmass(h): the air mass of Kasten and Young (1989), m = 1/(sin h + 0.50572 (h + 6.07995)^-1.6364), h in degrees.
  Asserted: m(90) = 1.000, m(60) = 1.154, m(5) = 10.31, m(0) = 37.92.
- sun(nm): the Sun as a black body at T_SUN = 5772 K, Planck's law in wavelength, in arbitrary units.
- zenith(nm, h): eq:lim-zenith, S (1 + sin^2 h) tau e^-tau (1 - e^-((m - 1) tau))/((m - 1) tau), the last factor 1 at
  m = 1. disc(nm, h) = S e^-(tau m), the light of the disc of the Sun at the ground.
- colour(s): the colour of the spectrum s on LAMS (380 to 780 nm in steps of 5 nm) by the CIE 1931 functions of
  _e3_07 (Wyman, Sloan and Shirley) and the matrix to linear sRGB, each channel divided by its value for the Sun
  above the air, so that sunlight itself is white (an eye adapted to daylight), then scaled so that the largest
  channel is 1: every square has the same brightness in the sense of HSB (the largest channel), and only the
  colour changes. hexcol(c) clips the negative
  channels (outside the gamut) to 0 and gamma encodes the colour.

The lab (sec:lim-prism-lab, tbl:lim-lab-record), a simulated record, not a measurement:
- LAB_NM: the four lines of mercury in air, 404.66, 435.83, 546.07 and 578.0 nm (the mean of 576.961 and 579.067
  nm, read as one line); LAB_X: the pixels 2675.5, 2664.5, 2640.5 and 2635.8; F_PX = 3 x 1004.6 = 3013.8 px (the
  metre rule at 3.000 m spans 1004.6 px; the text rounds f to 3014, and the rows of the table follow from 3013.8:
  with 3014 each delta_m would be 0.001 to 0.002 deg and each n 2e-5 smaller), X0_PX = 2016, the slit
  at X_SLIT = 1370.2 (psi_s = -12.094 deg), the apex angle read as A_LAB = 60.3 deg. lab_record() gives delta_m and n
  by tan psi = (x - x0)/f and eq:rfr-min-deviation, asserted equal to the rows of the table.
- daimon(um): the index of water at 20 C relative to vacuum, from the formula of
  data/E3/refractive-index/extract/water-daimon-20C.yml (Daimon and Masumura 2007), at the vacuum wavelength in um;
  ref_air(nm): the reference of the table, daimon at VAC = 1.000277 times the wavelength in air, divided by
  N_AIR = 1.00027; for the yellow line the mean of the two lines. Asserted: 1.34275, 1.34022, 1.33446, 1.33334.
- line_fit(ns): the straight line 1/(n^2 - 1) = (1 - lambda0^2/lambda^2)/B through the four points, by least
  squares against 1/lambda^2 with lambda in vacuum (um); gives (B, lambda0 in nm, slope, intercept). Asserted:
  B = 0.7530, lambda0 = 98.3 nm for the record, B = 0.7551, lambda0 = 98.9 nm for the reference, residuals of the
  record below 4e-5 in n.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from _e3_07 import CMF, LAMS, XYZ_TO_RGB

# ---------------------------------------------------------------------------------------------- the sky
N_MOL = 2.547e25
COLUMN = 2.15e29
KING = 1.05
T_SUN = 5772.0


def edlen(nm):
    s2 = (1000.0 / np.asarray(nm, float)) ** 2
    return (8342.13 + 2406030.0 / (130.0 - s2) + 15997.0 / (38.9 - s2)) * 1e-8


def sigma_air(nm):
    lam = np.asarray(nm, float) * 1e-9
    return 32 * math.pi ** 3 / 3 * edlen(nm) ** 2 / (N_MOL ** 2 * lam ** 4)


def tau(nm):
    return COLUMN * KING * sigma_air(nm)


assert [round(float(edlen(x)) * 1e4, 3) for x in (550, 450, 700)] == [2.778, 2.805, 2.758]
assert round(float(sigma_air(550)) * 1e31, 2) == 4.30 and round(float(sigma_air(400)) * 1e30, 2) == 1.59
assert round(N_MOL * float(sigma_air(550)) * 1e5, 2) == 1.10 and round(1e-3 / (N_MOL * float(sigma_air(550)))) == 91
assert round(101325 / (4.81e-26 * 9.80665) / 1e29, 2) == 2.15
assert round(COLUMN * float(sigma_air(550)), 3) == 0.092 and round(float(tau(550)), 3) == 0.097
assert round(float(sigma_air(450) / sigma_air(700)), 2) == 6.06


def airmass(h):
    return 1.0 / (math.sin(math.radians(h)) + 0.50572 * (h + 6.07995) ** -1.6364)


assert [round(airmass(h), 3) for h in (90, 60)] == [1.000, 1.154]
assert round(airmass(5), 2) == 10.31 and round(airmass(0), 2) == 37.92


def sun(nm):
    lam = np.asarray(nm, float) * 1e-9
    c2 = 6.62607015e-34 * 2.99792458e8 / 1.380649e-23
    return 1.0 / (lam ** 5 * (np.exp(c2 / (lam * T_SUN)) - 1)) * 1e-30


def zenith(nm, h):
    t = tau(nm)
    m = airmass(h)
    x = (m - 1) * t
    last = np.where(x > 1e-9, -np.expm1(-x) / np.where(x > 1e-9, x, 1.0), 1.0)
    return sun(nm) * (1 + math.sin(math.radians(h)) ** 2) * t * np.exp(-t) * last


def disc(nm, h):
    return sun(nm) * np.exp(-tau(nm) * airmass(h))


def _lin(s):
    return XYZ_TO_RGB @ (CMF * np.asarray(s, float)[:, None]).sum(axis=0)


SUN_LIN = _lin(sun(LAMS))


def colour(s):
    """Linear sRGB of the spectrum s on LAMS, with the Sun above the air as white, scaled so that its largest
    channel is 1."""
    lin = _lin(s) / SUN_LIN
    return lin / float(lin.max())


def _encode(v):
    v = min(1.0, max(0.0, float(v)))
    return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055


def hexcol(c):
    """The colour c of colour(), negative channels (outside the gamut) clipped to 0, gamma encoded."""
    return "#" + "".join(f"{round(255 * _encode(v)):02X}" for v in c)


assert hexcol(colour(sun(LAMS))) == "#FFFFFF"


# ---------------------------------------------------------------------------------------------- the lab
LAB_NM = (404.66, 435.83, 546.07, 578.0)
LAB_LINES = ((404.6565,), (435.8335,), (546.0750,), (576.9610, 579.0670))
LAB_X = (2675.5, 2664.5, 2640.5, 2635.8)
RULE_PX = 1004.6
F_PX, X0_PX, X_SLIT, A_LAB = 3.0 * RULE_PX, 2016.0, 1370.2, 60.3   # f = 3013.8, which the text rounds to 3014
VAC, N_AIR = 1.000277, 1.00027
LAB_SIGMA = 0.0017
TABLE_D = (24.438, 24.238, 23.801, 23.716)
TABLE_N = (1.34172, 1.33916, 1.33353, 1.33243)
TABLE_REF = (1.34275, 1.34022, 1.33446, 1.33334)

PSI_S = math.degrees(math.atan((X_SLIT - X0_PX) / F_PX))
assert round(PSI_S, 3) == -12.094


def lab_record():
    ds, ns = [], []
    for x in LAB_X:
        d = math.degrees(math.atan((x - X0_PX) / F_PX)) - PSI_S
        ds.append(d)
        ns.append(math.sin(math.radians(A_LAB + d) / 2) / math.sin(math.radians(A_LAB) / 2))
    return ds, ns


_DATA = Path(__file__).resolve().parents[2] / "data" / "E3" / "refractive-index" / "extract"


def _daimon_coef():
    for raw in (_DATA / "water-daimon-20C.yml").read_text().splitlines():
        s = raw.strip()
        if s.startswith("coefficients:"):
            return [float(v) for v in s.split()[1:]]
    raise ValueError("no coefficients")


_DC = _daimon_coef()
assert len(_DC) == 9 and _DC[0] == 0


def daimon(um):
    L2 = np.asarray(um, float) ** 2
    return np.sqrt(1 + sum(_DC[1 + 2 * i] * L2 / (L2 - _DC[2 + 2 * i]) for i in range(4)))


def ref_air(nm):
    """The index of water at 20 C relative to air, at the wavelength nm in air."""
    return daimon(np.asarray(nm, float) * VAC / 1000.0) / N_AIR


def lab_ref():
    return [float(np.mean([ref_air(x) for x in ls])) for ls in LAB_LINES]


def lab_vac_um():
    return [float(np.mean(ls)) * VAC / 1000.0 for ls in LAB_LINES]


def line_fit(ns):
    X = np.array([1 / u ** 2 for u in lab_vac_um()])
    Y = np.array([1 / (n * n - 1) for n in ns])
    slope, icept = np.polyfit(X, Y, 1)
    B = 1 / icept
    l0 = math.sqrt(-slope * B)
    return B, 1000 * l0, float(slope), float(icept)


def one_term(um, B, l0_nm):
    L2 = np.asarray(um, float) ** 2
    return np.sqrt(1 + B * L2 / (L2 - (l0_nm / 1000) ** 2))


_d, _n = lab_record()
assert [round(v, 3) for v in _d] == list(TABLE_D) and [round(v, 5) for v in _n] == list(TABLE_N)
assert [round(v, 5) for v in lab_ref()] == list(TABLE_REF)
_B, _l0, _, _ = line_fit(_n)
assert round(_B, 4) == 0.7530 and round(_l0, 1) == 98.3
assert max(abs(n - float(one_term(u, _B, _l0))) for n, u in zip(_n, lab_vac_um(), strict=True)) < 4e-5
_Br, _l0r, _, _ = line_fit(lab_ref())
assert round(_Br, 4) == 0.7551 and round(_l0r, 1) == 98.9
assert all(-0.0011 < a - b < -0.0009 for a, b in zip(_n, lab_ref(), strict=True))
