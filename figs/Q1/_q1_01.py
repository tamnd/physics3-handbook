"""Q1, Chapter 1: the shared numbers and tools of the figures of The problems of 1900.

The constants are the CODATA 2022 values of constants.yaml. The tables come from the extracts of the data sets of
the chapter in data/Q1/ (janaf-heat-capacities, webbook-h2, cobe-firas, nist-h-lines, nist-hg-lines).
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "Q1")

# Constants from constants.yaml (CODATA 2022)
H = 6.62607015e-34              # J s, exact
C = 299792458.0                 # m/s, exact
K_B = 1.380649e-23              # J/K, exact
E = 1.602176634e-19             # C, exact
N_A = 6.02214076e23             # 1/mol, exact
R = 8.314462618                 # J/(mol K)
M_E = 9.1093837139e-31          # kg
M_U = 1.66053906892e-27         # kg
A_0 = 5.29177210544e-11         # m
EPS_0 = 8.8541878188e-12        # F/m

T_CMB = 2.725                   # K, the blackbody of the FIRAS file (Fixsen and Mather 2002)
MJY = 1e-20                     # W m^-2 Hz^-1 sr^-1 in one MJy/sr


def rows(name: str, file: str) -> list[dict]:
    """The rows of data/Q1/<name>/extract/<file>.csv as dictionaries of strings (the first line is a comment)."""
    with open(os.path.join(DATA, name, "extract", file + ".csv")) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def intensity(s: str) -> float:
    """The relative intensity of the NIST ASD, without its letter codes (1200bl gives 1200)."""
    return float("".join(ch for ch in s if ch.isdigit() or ch == "."))


def planck_lambda(lam: float, t: float) -> float:
    """The spectral radiance per unit wavelength of a black body, W m^-2 sr^-1 m^-1."""
    return 2 * H * C ** 2 / lam ** 5 / math.expm1(H * C / (lam * K_B * t))


def rj_nu(nu: float, t: float) -> float:
    """The Rayleigh-Jeans radiance per unit frequency, 2 nu^2 k T / c^2, in W m^-2 Hz^-1 sr^-1."""
    return 2 * nu ** 2 * K_B * t / C ** 2


def firas() -> list[tuple[float, float, float]]:
    """The FIRAS points: frequency (GHz), radiance (MJy/sr) and its one-sigma uncertainty (MJy/sr)."""
    out = []
    for r in rows("cobe-firas", "firas-monopole"):
        nu = float(r["wavenumber_per_cm"]) * 100 * C / 1e9
        out.append((nu, float(r["intensity_MJy_sr"]), float(r["sigma_kJy_sr"]) / 1000))
    return out


def wl_rgb(lam_nm: float) -> str:
    """A hex colour that looks like the light of the wavelength lam_nm (380 to 750 nm), after the usual piecewise
    approximation of the colours of the spectrum. Only for drawing the visible band."""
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


def log_ticks(c, f, lo: int, hi: int, at: float, which: str = "x", minor: bool = True, labels=None):
    """Decade ticks 10^lo .. 10^hi on the x axis (at = the y of the axis) or the y axis of a Frame f whose data are
    log10 of the values, with minor ticks at 2..9. labels maps a decade to its text (default 10^k)."""
    for k in range(lo, hi + 1):
        p = f(k, at) if which == "x" else f(at, k)
        d = (0, 1) if which == "x" else (1, 0)
        c.tick(p, d, length=3.0)
        lab = labels.get(k, f"10^{{{k}}}") if labels else f"10^{{{k}}}"
        c.label(p, lab, pos="below" if which == "x" else "left", size="footnotesize", gap=2.6, tick=True)
        if minor and k < hi:
            for m in range(2, 10):
                q = f(k + math.log10(m), at) if which == "x" else f(at, k + math.log10(m))
                c.tick(q, d, length=1.6)
