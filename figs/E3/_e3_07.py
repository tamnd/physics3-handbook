"""E3, Chapter 7: the shared models, numbers and colours of the figures of interference.

- cie(nm), LAMS, CMF, XYZ_TO_RGB, WHITE, hexcol: the CIE 1931 2-degree colour matching functions by the analytic
  multi-lobe Gaussian fit of Wyman, Sloan and Shirley (2013), the same fit as _cie of figs/A1/_a1_05.py and cie of
  _e3_05b.py (copied here), good to a few percent: enough for a picture of a colour, not a colorimetric match; and
  XYZ to linear sRGB by the matrix of IEC 61966-2-1, for an equal-power white source from 380 to 780 nm in steps of
  5 nm, each channel divided by its value for the source itself (so that the source is white, (1, 1, 1)), clipped
  to 0..1 and gamma encoded;
- spectrum_rgb(s, gain): the colour of light with the spectrum s(lambda) times the source, times gain;
- film_R(lam, d, n, n1, n3): the exact reflectance of a film of index n and thickness d between n1 (in front) and
  n3 (behind) at normal incidence, with no dispersion unless n is given per wavelength,
    R = (r1^2 + r2^2 + 2 r1 r2 cos D) / (1 + r1^2 r2^2 + 2 r1 r2 cos D),  D = 4 pi n d / lambda,
  r1 = (n1 - n)/(n1 + n), r2 = (n - n3)/(n + n3); for the soap film (n = 1.333 in air) r1 = -0.1427 and the
  reflectance of one face is R1 = 0.02037 (asserted);
- film_rgb(d, n, n1, n3): the colour of white light reflected by the film, as spectrum_rgb with gain 1/R_top, where
  R_top = (|r1| + |r2|)^2 / (1 + |r1 r2|)^2 is the largest reflectance the film can have, so that the brightest
  colour a film can show is near white and a very thick film (R about R1 + R2) is a pale grey;
- n_bk7(nm), n_mgf2(nm): N-BK7 by the Sellmeier formula of Schott, n(550) = 1.51852; MgF2 (ordinary ray) by Dodge
  (1984), n(550) = 1.37851; the quarter-wave layer for 550 nm is D_MGF2 = 550 / (4 n) = 99.75 nm (asserted with the
  reflectances of the text: coated 0.01247 at 550, 0.02264 at 400, 0.01579 at 700 nm, bare N-BK7 0.04239 at 550);
- the numbers of the experiments: Young (d = 0.25 mm, L = 2.0 m, 632.8 nm, spacing 5.0624 mm), Lloyd (h = 0.50 mm,
  L = 1.0 m, spacing 0.633 mm), Newton (R = 91 in = 2.3114 m, 570.8 nm = 2/89000 in, r_5 = 2.568 mm, r_10 = 3.632
  mm), and Young's table of 1802 (YOUNG_TABLE, inches times 2.54e7 gives nm);
- vlambda(): the photopic V(lambda) of the CIE from data/E3/cie-vlambda, read as e3-01-vlambda.py reads it.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

from _e3_06 import W, ray  # noqa: F401


# ---------------------------------------------------------------------------------------------- colour
def cie(nm):
    """The CIE 1931 2-degree colour matching functions (x, y, z) at nm, by the multi-lobe Gaussian fit of Wyman,
    Sloan and Shirley (2013). Works on arrays."""
    nm = np.asarray(nm, float)

    def g(mu, s1, s2):
        return np.exp(-0.5 * ((nm - mu) / np.where(nm < mu, s1, s2)) ** 2)
    x = 1.056 * g(599.8, 37.9, 31.0) + 0.362 * g(442.0, 16.0, 26.7) - 0.065 * g(501.1, 20.4, 26.2)
    y = 0.821 * g(568.8, 46.9, 40.5) + 0.286 * g(530.9, 16.3, 31.1)
    z = 1.217 * g(437.0, 11.8, 36.0) + 0.681 * g(459.0, 26.0, 13.8)
    return np.stack([x, y, z], axis=-1)


assert abs(float(cie(555.0)[1]) - 1.0) < 0.01

LAMS = np.arange(380.0, 781.0, 5.0)
CMF = cie(LAMS)
XYZ_TO_RGB = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
WHITE = XYZ_TO_RGB @ CMF.sum(axis=0)          # linear sRGB of the equal-power source
assert np.all(WHITE > 0)


def _encode(v):
    v = min(1.0, max(0.0, float(v)))
    return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055


def spectrum_rgb(s, gain=1.0):
    """The colour (r, g, b), each 0..1 and gamma encoded, of the equal-power source times s(LAMS) times gain."""
    lin = gain * (XYZ_TO_RGB @ (CMF * np.asarray(s, float)[:, None]).sum(axis=0)) / WHITE
    return tuple(_encode(v) for v in lin)


def hexcol(rgb):
    return "#" + "".join(f"{round(255 * v):02X}" for v in rgb)


def grey(v):
    """A grey for an irradiance v from 0 (black) to 1 (white), gamma encoded as the colours are."""
    return hexcol((_encode(v),) * 3)


assert hexcol(spectrum_rgb(np.ones(len(LAMS)))) == "#FFFFFF" and spectrum_rgb(np.zeros(len(LAMS))) == (0.0, 0.0, 0.0)


# ---------------------------------------------------------------------------------------------- thin films
N_SOAP, N_OIL, N_WATER = 1.333, 1.47, 1.333


def film_R(lam, d, n, n1=1.0, n3=1.0):
    """The reflectance of a film of index n and thickness d (nm) between n1 and n3, at the wavelength lam (nm), at
    normal incidence: the exact sum of all the reflections. n, n1 and n3 may be arrays over lam."""
    lam = np.asarray(lam, float)
    r1 = (n1 - n) / (n1 + n)
    r2 = (n - n3) / (n + n3)
    c = np.cos(4 * math.pi * n * d / lam)
    return (r1 ** 2 + r2 ** 2 + 2 * r1 * r2 * c) / (1 + r1 ** 2 * r2 ** 2 + 2 * r1 * r2 * c)


def r_top(n, n1=1.0, n3=1.0):
    a, b = abs((n1 - n) / (n1 + n)), abs((n - n3) / (n + n3))
    return (a + b) ** 2 / (1 + a * b) ** 2


def film_rgb(d, n=N_SOAP, n1=1.0, n3=1.0):
    """The colour of white light reflected by the film, scaled by 1 / r_top (see the docstring of the module)."""
    return spectrum_rgb(film_R(LAMS, d, n, n1, n3), 1.0 / r_top(n, n1, n3))


R_SOAP1 = ((1 - N_SOAP) / (1 + N_SOAP)) ** 2
assert round((1 - N_SOAP) / (1 + N_SOAP), 4) == -0.1427 and round(R_SOAP1, 5) == 0.02037
assert film_R(550.0, 0.0, N_SOAP) < 1e-15                       # a film far thinner than the light is black
assert abs(film_R(550.0, 550 / (4 * N_SOAP), N_SOAP) - r_top(N_SOAP)) < 1e-12   # a quarter wave reflects most


# ---------------------------------------------------------------------------------------------- the coating
def n_bk7(nm):
    """N-BK7, the Sellmeier formula of Schott; nm may be an array."""
    L2 = (np.asarray(nm, float) / 1000.0) ** 2
    B = (1.03961212, 0.231792344, 1.01046945)
    C = (0.00600069867, 0.0200179144, 103.560653)
    return np.sqrt(1 + sum(b * L2 / (L2 - c) for b, c in zip(B, C)))


def n_mgf2(nm):
    """MgF2, the ordinary ray, by Dodge (1984); nm may be an array."""
    L2 = (np.asarray(nm, float) / 1000.0) ** 2
    terms = ((0.48755108, 0.04338408), (0.39875031, 0.09461442), (2.3120353, 23.793604))
    return np.sqrt(1 + sum(a * L2 / (L2 - b ** 2) for a, b in terms))


D_MGF2 = 550.0 / (4 * float(n_mgf2(550.0)))


def coated_R(nm, d=D_MGF2):
    """The reflectance of N-BK7 with one layer of MgF2 of thickness d, both with their dispersion."""
    return film_R(nm, d, n_mgf2(nm), 1.0, n_bk7(nm))


def bare_R(nm):
    n = n_bk7(nm)
    return ((n - 1) / (n + 1)) ** 2


assert round(float(n_bk7(550.0)), 5) == 1.51852 and round(float(n_mgf2(550.0)), 5) == 1.37851
assert round(D_MGF2, 2) == 99.75
assert [round(float(coated_R(x)), 5) for x in (550.0, 400.0, 700.0)] == [0.01247, 0.02264, 0.01579]
assert round(float(bare_R(550.0)), 5) == 0.04239


# ---------------------------------------------------------------------------------------------- the experiments
LAM_HENE = 632.8
YOUNG_D, YOUNG_L = 0.25, 2000.0              # mm
YOUNG_DY = LAM_HENE * 1e-6 * YOUNG_L / YOUNG_D   # mm
assert round(YOUNG_DY, 4) == 5.0624

LLOYD_H, LLOYD_L = 0.50, 1000.0              # mm
LLOYD_DY = LAM_HENE * 1e-6 * LLOYD_L / (2 * LLOYD_H)
assert round(LLOYD_DY, 3) == 0.633

NEWTON_R = 91 * 0.0254                       # m, half of the 182 inches of the sphere
NEWTON_LAM = 2 / 89000 * 2.54e7              # nm
assert round(NEWTON_R, 4) == 2.3114 and round(NEWTON_LAM, 1) == 570.8


def newton_r(m):
    """The radius (mm) of the m-th dark ring in reflection, sqrt(m lambda R)."""
    return math.sqrt(m * NEWTON_LAM * 1e-9 * NEWTON_R) * 1000


assert round(newton_r(5), 3) == 2.568 and round(newton_r(10), 3) == 3.632

# Young (1802), Phil. Trans. 92, p. 39: the length of an undulation in air, in millionths of an inch... given in the
# table as inches; here already times 2.54e7 (nm)
YOUNG_TABLE = [("Extreme", 675.6), ("Red", 650.2), ("Intermediate", 624.8), ("Orange", 609.6),
               ("Intermediate", 596.9), ("Yellow", 576.6), ("Intermediate", 556.3), ("Green", 535.9),
               ("Intermediate", 515.6), ("Blue", 497.8), ("Intermediate", 480.1), ("Indigo", 469.9),
               ("Intermediate", 459.7), ("Violet", 442.0), ("Extreme", 424.2)]
assert len(YOUNG_TABLE) == 15

_HERE = os.path.dirname(os.path.abspath(__file__))
V_FILE = os.path.join(_HERE, "..", "..", "data", "E3", "cie-vlambda", "extract", "CIE_sle_photopic.csv")


def vlambda():
    """The photopic V(lambda) of the CIE, {nm: V} from 360 to 830 nm in steps of 1 nm."""
    with open(V_FILE, newline="", encoding="utf-8") as fh:
        return {int(a): float(b) for a, b in csv.reader(fh)}
