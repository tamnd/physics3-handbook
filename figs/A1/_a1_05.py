"""A1, Chapter 5: the shared code of the figures of Spectra.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os
import re

from _a1_01 import not_to_scale, rows, sun  # noqa: F401
from _a1_04 import legend  # noqa: F401


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# A1 chapter 5, sections 03 and 04 (part B)
# ---------------------------------------------------------------------------------------------- lines and the Sun
# The lines of the atoms from the NIST ASD (kramida2026): H and Hg from the data sets of Q1, He I, Na I, Mg I, Ca II
# and Fe I and the Fraunhofer letters from data/A1/nist-lines. All wavelengths in air in nm, except the Lyman lines
# of hydrogen (below 200 nm), which NIST gives in vacuum. The solar atlas of Kurucz (2005) is data/A1/solar-spectrum:
# the residual flux of the Sun as a star, 1 at the continuum, air wavelengths in nm.
H_LINES = os.path.join(ROOT, "data", "Q1", "nist-h-lines", "extract", "h-lines.csv")
HG_LINES = os.path.join(ROOT, "data", "Q1", "nist-hg-lines", "extract", "hg-lines.csv")
LINES = os.path.join(ROOT, "data", "A1", "nist-lines", "extract", "lines.csv")
LETTERS = os.path.join(ROOT, "data", "A1", "nist-lines", "extract", "fraunhofer.csv")
ATLAS = os.path.join(ROOT, "data", "A1", "solar-spectrum", "extract", "atlas.csv")
WINDOWS = os.path.join(ROOT, "data", "A1", "solar-spectrum", "extract", "windows.csv")
RYDBERG_EV = 13.6        # eV, the binding energy of hydrogen in its ground state in the Bohr model of the text
HC_EV_NM = 1239.84198    # eV nm, h c from the exact SI values of h, c and e


def wl_colour_b(lam_nm: float) -> str:
    """The colour of light of wavelength lam_nm (nm) for a spectrum strip, as #RRGGBB: the scale of
    figs/Q1/_q1_01.py (wl_rgb), dimmed towards 380 nm and 750 nm. The figures of part B import it as wl_colour,
    so one line in each switches them to the shared scale of the chapter."""
    x = lam_nm
    if x < 440:
        r, g, b = (440 - x) / 60, 0.0, 1.0
    elif x < 490:
        r, g, b = 0.0, (x - 440) / 50, 1.0
    elif x < 510:
        r, g, b = 0.0, 1.0, (510 - x) / 20
    elif x < 580:
        r, g, b = (x - 510) / 70, 1.0, 0.0
    elif x < 645:
        r, g, b = 1.0, (645 - x) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    f = 0.3 + 0.7 * (x - 380) / 40 if x < 420 else (0.3 + 0.7 * (750 - x) / 50 if x > 700 else 1.0)
    return "#" + "".join(f"{round(255 * min(1.0, max(0.0, v * f))):02X}" for v in (r, g, b))


def strength(s) -> float:
    """The relative intensity of a NIST line as a number: the digits of 500*, (51000) or 80000."""
    m = re.search(r"\d+(\.\d+)?", str(s))
    return float(m.group(0)) if m else 0.0


def h_lines(series: str) -> list[dict]:
    """The lines of one series of hydrogen (Lyman, Balmer or Paschen), with n_lower, n_upper, obs_wl_nm."""
    return [r for r in rows(H_LINES) if r["series"] == series]


def hg_lines(lo: float = 380.0, hi: float = 700.0) -> list[tuple[float, float]]:
    """(wavelength in air, relative intensity) of the lines of Hg I from lo to hi nm."""
    return [(r["obs_wl_air_nm"], strength(r["intensity"])) for r in rows(HG_LINES) if lo <= r["obs_wl_air_nm"] <= hi]


def element_lines(spectrum: str) -> list[tuple[float, float]]:
    """(wavelength in air, relative intensity) of the lines of one spectrum of data/A1/nist-lines, as He I."""
    return [(r["obs_wl_air_nm"], strength(r["intensity"])) for r in rows(LINES) if r["spectrum"] == spectrum]


def letters() -> dict[str, float]:
    """The Fraunhofer letter of a line and its wavelength in air (nm), from data/A1/nist-lines."""
    return {r["letter"]: r["obs_wl_air_nm"] for r in rows(LETTERS)}


def atlas(lo: float, hi: float, box: float = 0.01) -> tuple[list[float], list[float]]:
    """The solar atlas from lo to hi nm, averaged over boxes of `box` nm (a multiple of the 0.01 nm of the file)."""
    k = max(1, round(box / 0.01))
    wl, fl = [], []
    for r in rows(ATLAS):
        if lo <= r["wl_air_nm"] <= hi:
            wl.append(r["wl_air_nm"])
            fl.append(r["residual_flux"])
    xs, ys = [], []
    for i in range(0, len(wl) - k + 1, k):
        xs.append(sum(wl[i:i + k]) / k)
        ys.append(sum(fl[i:i + k]) / k)
    return xs, ys


def balmer_b(n: int, lam: float) -> float:
    """Balmer's constant B (nm) from the line n of wavelength lam: lam = B n^2 / (n^2 - 4)."""
    return lam * (n * n - 4) / (n * n)


def level(n: float) -> float:
    """The energy of the level n of hydrogen in the Bohr model, in eV."""
    return -RYDBERG_EV / (n * n) if math.isfinite(n) else 0.0
