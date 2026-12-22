"""Q1, Chapter 3: the shared numbers and tools of the figures of Heat radiation and Planck's law.

The constants are the CODATA 2022 values of constants.yaml. The tables come from the extracts of the data sets of
the chapter in data/Q1/ (cobe-firas, solar-am0, rubens-kurlbaum1901).
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "Q1")

H = 6.62607015e-34              # J s, exact
C = 299792458.0                 # m/s, exact
K_B = 1.380649e-23              # J/K, exact
SIGMA = 2 * math.pi ** 5 * K_B ** 4 / (15 * H ** 3 * C ** 2)    # W m^-2 K^-4
C2 = H * C / K_B                # m K, the second radiation constant
B_WIEN = 2.897771955e-3         # m K, the constant of Wien's displacement law
NU_WIEN = 5.878925757e10        # Hz/K, the peak of B_nu over T
T_SUN = 5772.0                  # K, the nominal effective temperature of the Sun (IAU 2015)
R_SUN = 6.957e8                 # m, the nominal radius of the Sun (IAU 2015)
AU = 1.495978707e11             # m
T_CMB = 2.72548                 # K, Fixsen 2009
MJY = 1e-20                     # W m^-2 Hz^-1 sr^-1 in one MJy/sr


def b_lambda(lam: float, t: float) -> float:
    """The spectral radiance per unit wavelength of a black body, W m^-2 sr^-1 m^-1 (0 where it underflows)."""
    x = C2 / (lam * t)
    return 0.0 if x > 700 else 2 * H * C ** 2 / lam ** 5 / math.expm1(x)


def b_nu(nu: float, t: float) -> float:
    """The spectral radiance per unit frequency of a black body, W m^-2 sr^-1 Hz^-1."""
    x = H * nu / (K_B * t)
    return 0.0 if x > 700 else 2 * H * nu ** 3 / C ** 2 / math.expm1(x)


def rows(name: str, file: str) -> list[dict]:
    """The rows of data/Q1/<name>/extract/<file>.csv as dictionaries of strings (lines with # are comments)."""
    with open(os.path.join(DATA, name, "extract", file + ".csv")) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def firas() -> list[tuple[float, float, float]]:
    """The FIRAS points: frequency (GHz), radiance (MJy/sr) and its one-sigma uncertainty (MJy/sr)."""
    return [(float(r["wavenumber_per_cm"]) * 100 * C / 1e9, float(r["intensity_MJy_sr"]),
             float(r["sigma_kJy_sr"]) / 1000) for r in rows("cobe-firas", "firas-monopole")]


def e490() -> list[tuple[float, float]]:
    """The ASTM E-490 spectrum: wavelength (um) and spectral irradiance (W m^-2 um^-1)."""
    return [(float(r["wavelength_um"]), float(r["irradiance_W_m2_um"])) for r in rows("solar-am0", "e490")]


def sun_planck(lam_um: float, t: float = T_SUN) -> float:
    """The irradiance at 1 au of a black-body sphere of the radius of the Sun, W m^-2 um^-1: pi B_lambda (R/d)^2."""
    return math.pi * b_lambda(lam_um * 1e-6, t) * (R_SUN / AU) ** 2 * 1e-6


def rubens(crystal: str = "rocksalt") -> list[dict]:
    """The rows of Rubens and Kurlbaum with an observation: T (K) and the deflections of all columns as floats."""
    out = []
    for r in rows("rubens-kurlbaum1901", crystal):
        if r["E_obs"] == "":
            continue
        out.append({k: float(v) for k, v in r.items()})
    return out


def isochromat(f, t: float) -> float:
    """A law f(T) at one wavelength on the scale of Rubens and Kurlbaum: zero at 293 K and 132 at 1273 K."""
    return 132 * (f(t) - f(293.0)) / (f(1273.0) - f(293.0))
