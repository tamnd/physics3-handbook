"""A1, Chapter 5: the shared code of the figures of Spectra.

Each part of the chapter keeps its helpers in its own block below.
"""

import csv
import math
import os
import re

import numpy as np

from phb.figlib import style

from _a1_01 import not_to_scale, rows, sun  # noqa: F401
from _a1_04 import legend  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# A1 chapter 5, sections 01 and 02 (part A)
# ---------------------------------------------------------------------------------------------- spectrum strips
# The colour scale of wavelength that every spectrum strip of the chapter shares. spectrum_colour(nm) is the usual
# piecewise approximation of the colours of the spectrum (the same scale as wl_rgb of figs/Q1/_q1_01.py, so that the
# strips of A1 and Q1 agree), with the light fading towards 380 nm and 750 nm. It is a picture of the colours, not a
# colorimetric match. Outside 380 to 750 nm it gives a neutral grey. Strips run from blue on the left to red on the
# right (plan, section 3.7); every strip has a wavelength axis in nm (nm_axis), so that it reads in grey print too.
#
#   spectrum_colour(nm)                       the hex colour "#RRGGBB" of the wavelength nm
#   colour_strip(c, f, y0, y1, lo, hi)        a continuous spectrum: a band of colour from lo to hi nm
#   line_strip(c, f, y0, y1, lines, lo, hi)   an emission spectrum: coloured lines on a pale grey band
#   dark_lines(c, f, y0, y1, lines)           absorption lines: ink lines drawn over a colour_strip
#   nm_axis(c, f, y, ticks)                   the ticks and numbers of the wavelength under a strip, with "lambda (nm)"
#
# f is a phb.figlib.physics Frame whose x is the wavelength in nm. lines is a list of wavelengths in nm, or of pairs
# (nm, strength) with the strength from 0 to 1 (the height of an emission line, the darkness of an absorption line).
UV_IR_GREY = "#9CA3AF"


def spectrum_colour(nm: float) -> str:
    """The hex colour of light of the wavelength nm, for drawing; a neutral grey outside 380 to 750 nm."""
    x = float(nm)
    if x < 380 or x > 750:
        return UV_IR_GREY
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
    k = 0.3 + 0.7 * (x - 380) / 40 if x < 420 else (0.3 + 0.7 * (750 - x) / 50 if x > 700 else 1.0)
    return "#" + "".join(f"{round(255 * min(1.0, max(0.0, v * k))):02X}" for v in (r, g, b))


def _strength(line) -> tuple[float, float]:
    return (float(line[0]), float(line[1])) if isinstance(line, tuple | list) else (float(line), 1.0)


def colour_strip(c, f, y0: float, y1: float, lo: float = 380.0, hi: float = 750.0, step: float = 1.0,
                 edge: bool = True):
    """A continuous spectrum from lo to hi nm between the heights y0 and y1 of the frame f, in slices `step` nm wide
    (each slice overlaps the next a little, so that no white seam shows), with a thin ink frame."""
    n = max(1, round((hi - lo) / step))
    w = (hi - lo) / n
    for i in range(n):
        a, b = lo + i * w, lo + (i + 1) * w
        col = spectrum_colour((a + b) / 2)
        b2 = min(hi, b + 0.35 * w)
        c.path([f(a, y0), f(b2, y0), f(b2, y1), f(a, y1)], color=None, closed=True, fill=col, layer=1)
    if edge:
        c.path([f(lo, y0), f(hi, y0), f(hi, y1), f(lo, y1)], color="ink", width=style.AXIS, closed=True)


def line_strip(c, f, y0: float, y1: float, lines, lo: float = 380.0, hi: float = 750.0, width: float = 1.6,
               back: float = 0.9):
    """An emission spectrum: each line a vertical stroke in its own colour, as tall as its strength, on a pale grey
    band (the tint `back` of ink) with an ink frame."""
    c.path([f(lo, y0), f(hi, y0), f(hi, y1), f(lo, y1)], color="ink", width=style.AXIS, closed=True,
           fill=f"ink!{round(100 * (1 - back))}", layer=1)
    for line in lines:
        nm, s = _strength(line)
        if lo <= nm <= hi:
            c.segment(f(nm, y0), f(nm, y0 + max(0.08, min(1.0, s)) * (y1 - y0)), color=spectrum_colour(nm),
                      width=width)


def dark_lines(c, f, y0: float, y1: float, lines, width: float = 0.9):
    """Absorption lines over a colour_strip: each an ink stroke across the strip, darker for a stronger line."""
    for line in lines:
        nm, s = _strength(line)
        c.segment(f(nm, y0), f(nm, y1), color=f"ink!{round(100 * max(0.15, min(1.0, s)))}", width=width)


def nm_axis(c, f, y: float, ticks, lo: float | None = None, hi: float | None = None, label: bool = True,
            gap: float = 2.6):
    """The wavelength axis under a strip at the height y: a line from lo to hi (default the first and last tick),
    ticks with their numbers, and "lambda (nm)" at the right end."""
    ticks = list(ticks)
    lo = ticks[0] if lo is None else lo
    hi = ticks[-1] if hi is None else hi
    c.path([f(lo, y), f(hi, y)], color="ink", width=style.AXIS)
    for t in ticks:
        c.tick(f(t, y), (0, 1))
        c.label(f(t, y), f"{t:g}", pos="below", size="footnotesize", gap=gap, tick=True)
    if label:
        c.label(f(hi, y), r"\lambda\ (\mathrm{nm})", pos="right", gap=4)


# ---------------------------------------------------------------------------------------------- the blackbody
# The constants of constants.yaml (CODATA 2022, exact): h, c, k_B, the Stefan-Boltzmann constant and Wien's b.
H = 6.62607015e-34          # J s
C = 299792458.0             # m/s
K_B = 1.380649e-23          # J/K
SIGMA = 5.670374419e-8      # W m^-2 K^-4
B_WIEN = 2.897771955e-3     # m K
T_SUN = 5772.0              # K, the nominal effective temperature of the Sun (IAU 2015 Resolution B3, prsa2016)


def planck(lam_m: float, t: float) -> float:
    """Planck's law: the spectral radiance of a blackbody per unit wavelength, W m^-2 sr^-1 m^-1."""
    x = H * C / (lam_m * K_B * t)
    if x > 700:
        return 0.0
    return 2 * H * C ** 2 / lam_m ** 5 / math.expm1(x)


def exitance(lam_m: float, t: float) -> float:
    """The power that one square metre of a blackbody sends out per unit wavelength, pi times the radiance,
    W m^-2 m^-1 (W/m^2 per metre of wavelength)."""
    return math.pi * planck(lam_m, t)


def peak_nm(t: float) -> float:
    """The wavelength of the peak of the curve per unit wavelength, Wien's law b / T, in nm."""
    return B_WIEN / t * 1e9


def stefan(t: float) -> float:
    """The power from one square metre of a blackbody, sigma T^4, W/m^2."""
    return SIGMA * t ** 4


def _cie(nm: float) -> tuple[float, float, float]:
    """The CIE 1931 2-degree colour matching functions, by the multi-lobe Gaussian fit of Wyman, Sloan and Shirley
    (2013), good to a few percent: enough for a picture of the colour of a hot body."""
    def g(x, mu, s1, s2):
        return math.exp(-0.5 * ((x - mu) / (s1 if x < mu else s2)) ** 2)
    x = 1.056 * g(nm, 599.8, 37.9, 31.0) + 0.362 * g(nm, 442.0, 16.0, 26.7) - 0.065 * g(nm, 501.1, 20.4, 26.2)
    y = 0.821 * g(nm, 568.8, 46.9, 40.5) + 0.286 * g(nm, 530.9, 16.3, 31.1)
    z = 1.217 * g(nm, 437.0, 11.8, 36.0) + 0.681 * g(nm, 459.0, 26.0, 13.8)
    return x, y, z


def blackbody_colour(t: float) -> str:
    """The hex colour of a blackbody at the temperature t (K) on a screen, scaled to full brightness: the Planck
    curve times the CIE 1931 colour matching functions from 380 to 780 nm, into linear sRGB (D65), the largest
    channel set to 1, then the sRGB gamma. A picture of the colour, not a colorimetric match."""
    xs = ys = zs = 0.0
    for nm in range(380, 781, 2):
        p = planck(nm * 1e-9, t)
        x, y, z = _cie(nm)
        xs, ys, zs = xs + p * x, ys + p * y, zs + p * z
    rgb = (3.2406 * xs - 1.5372 * ys - 0.4986 * zs, -0.9689 * xs + 1.8758 * ys + 0.0415 * zs,
           0.0557 * xs - 0.2040 * ys + 1.0570 * zs)
    rgb = [max(0.0, v) for v in rgb]
    top = max(rgb)
    out = []
    for v in rgb:
        v = v / top
        v = 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
        out.append(round(255 * min(1.0, v)))
    return "#" + "".join(f"{v:02X}" for v in out)


# end of part A ---------------------------------------------------------------------------------------------------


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


# A1 chapter 5, index and sections 05 and 07 (part C) -------------------------------------------------------------
# The colour of a wavelength, the strips of the spectra, and the data of the figures of the index, of the Doppler
# shift (sec:spc-doppler) and of the misconceptions (sec:spc-misconceptions).
#
# WL_COLOUR(nm, light) is the shared colour scale of the chapter, spectrum_colour of part A, mixed with white by the
# share light (0 the full colour, 1 white) for the pale strips. It only draws strips; it is no measurement of colour.
#
# The data: the Balmer lines of H I from data/Q1/nist-h-lines, the Fraunhofer letters from data/A1/nist-lines and
# the Kitt Peak flux atlas of the Sun (Kurucz 2005) from data/A1/solar-spectrum. All wavelengths are in air, in nm.

C_KMS = 299792.458           # km/s, \const{c} of the book
FRAUNHOFER = os.path.join(ROOT, "data", "A1", "nist-lines", "extract", "fraunhofer.csv")
H_ALPHA = 656.28             # nm in air: the H-alpha line that the text of sec:spc-doppler uses (NIST 656.279)


def WL_COLOUR(nm: float, light: float = 0.0) -> str:
    """The colour spectrum_colour(nm) of part A, mixed with white by the share light (0 the full colour, 1 white)."""
    h = spectrum_colour(nm)
    if light <= 0:
        return h
    rgb = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return "#" + "".join(f"{round(255 * (v + (1 - v) * min(1.0, light))):02X}" for v in rgb)


def darker(hexcol: str, k: float) -> str:
    """The colour mixed with black: k = 0 the colour, k = 1 black."""
    return "#" + style.shade(hexcol, k)


def rows_c(path: str) -> list[dict]:
    """The rows of a CSV file after its comment lines (#), as dicts of strings."""
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def balmer_c() -> dict[int, float]:
    """The observed air wavelengths (nm) of the Balmer lines of H I by the upper level n."""
    return {int(r["n_upper"]): float(r["obs_wl_nm"]) for r in rows_c(H_LINES) if r["series"] == "Balmer"}


def fraunhofer_c() -> dict[str, float]:
    """The air wavelengths (nm) of the Fraunhofer letters of data/A1/nist-lines."""
    return {r["letter"]: float(r["obs_wl_air_nm"]) for r in rows_c(FRAUNHOFER)}


def atlas_c() -> tuple[list[float], list[float]]:
    """The residual flux of the Sun as a star, 380 to 700 nm in steps of 0.01 nm (box means)."""
    rs = rows_c(ATLAS)
    return [float(r["wl_air_nm"]) for r in rs], [float(r["residual_flux"]) for r in rs]


def window_c(name: str) -> tuple[list[float], list[float]]:
    """The residual flux at the full step of 0.0005 nm in the window "Na D" or "H-alpha"."""
    rs = [r for r in rows_c(WINDOWS) if r["window"] == name]
    return [float(r["wl_air_nm"]) for r in rs], [float(r["residual_flux"]) for r in rs]


def shifted_c(nm: float, v_kms: float) -> float:
    """The wavelength of a line of rest wavelength nm from a source with the radial velocity v_kms, to first order
    in v/c (eq:spc-radial-velocity)."""
    return nm * (1 + v_kms / C_KMS)


def strip_c(c, f, x0: float, x1: float, y0: float, y1: float, step: float = 0.5, light: float = 0.0):
    """A continuous spectrum from x0 to x1 nm in the Frame f, between the data heights y0 and y1: slices of the
    width step, each filled with the colour of its middle."""
    n = max(1, round((x1 - x0) / step))
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        # each slice reaches a little into the next one, so that no white hairline shows between them
        b2 = min(x1, b + 0.25 * (x1 - x0) / n)
        c.polygon([f(a, y0), f(b2, y0), f(b2, y1), f(a, y1)], fill=WL_COLOUR(0.5 * (a + b), light), color=None)


def dark_line_c(c, f, nm: float, width: float, y0: float, y1: float, k: float = 0.9):
    """A dark line of the width (nm) at nm across a strip: the colour of the strip mixed with black by k."""
    c.polygon([f(nm - width / 2, y0), f(nm + width / 2, y0), f(nm + width / 2, y1), f(nm - width / 2, y1)],
              fill=darker(WL_COLOUR(nm), k), color=None)


def bright_strip_c(c, f, x0: float, x1: float, y0: float, y1: float, lines, width: float):
    """An emission spectrum: a dark strip from x0 to x1 nm with a bright line of its own colour at each nm of
    lines."""
    c.polygon([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], fill="ink", color=None)
    for nm in lines:
        if x0 < nm < x1:
            c.polygon([f(nm - width / 2, y0), f(nm + width / 2, y0), f(nm + width / 2, y1),
                       f(nm - width / 2, y1)], fill=WL_COLOUR(nm), color=None)


def frame_box_c(c, f, x0: float, x1: float, y0: float, y1: float):
    """A thin ink box around a strip."""
    c.path([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], color="ink", width=style.AXIS, closed=True)


def nm_ticks_c(c, f, ticks, y: float, labels: bool = True, length: float = 3.0, fmt: str = "{:g}"):
    """Ticks below a strip at the wavelengths ticks (nm), with their numbers."""
    for t in ticks:
        c.tick(f(t, y), (0, -1), length=length)
        if labels:
            c.label(f(t, y), fmt.format(t), pos="below", size="footnotesize", gap=3.4, tick=True)


def atlas_strip_c(c, f, xs, ys, lo: float, hi: float, box: float, y0: float = 0.0, y1: float = 1.0):
    """The atlas (xs, ys) from lo to hi nm as a strip of colour between the heights y0 and y1 of the Frame f: each box
    of the width box (nm) in WL_COLOUR of its wavelength, mixed with black by 1 - F/F_c. Neighbouring boxes with the
    same darkness (in steps of 0.05) and the same colour (in steps of 1 nm) are drawn as one slice, to keep the file
    small. Gives back the number of slices."""
    out = []
    for x, y in zip(xs, ys):
        if not lo <= x < hi:
            continue
        dark = round(20 * (1 - max(0.0, min(1.0, y)))) / 20
        base = WL_COLOUR(round(x) + 0.5)
        col = darker(base, dark) if dark > 0 else base
        a, b = max(lo, x - box / 2), min(hi, x + box / 2)
        if out and out[-1][2] == col and abs(out[-1][1] - a) < 1e-6:
            out[-1][1] = b
        else:
            out.append([a, b, col])
    for a, b, col in out:
        b2 = min(hi, b + 0.2 * box)
        c.polygon([f(a, y0), f(b2, y0), f(b2, y1), f(a, y1)], fill=col, color=None)
    return len(out)


# A1 chapter 5, section 06, the lab (part D)
#
# The model of lab:spc-dvd-spectroscope. A piece of DVD with the track spacing LAB_D stands across the end of a tube;
# the light of the slit meets it at the angle LAB_ALPHA to its normal, and the phone looks straight through it along
# the normal. The camera is the model phone of the lab of chapter 6: a pinhole camera with photos LAB_W pixels wide
# and a focal length of LAB_F pixels. The first order of the wavelength lambda leaves at the angle theta from the
# normal, on the side the light comes from, with lambda = d (sin alpha + sin theta) (eq:spc-lab-oblique), and lands
# at the pixel x = LAB_X0 + LAB_F tan theta.
#
# The readings are simulated: the model pixel of each line plus a reading error drawn from a normal distribution of
# LAB_SIG pixel (numpy default_rng(LAB_SEED), in the order of lab_simulate), rounded to whole pixels.
#
# lab_colour is the colour of a wavelength for the strips of the lab figures: the colour scale of the whole chapter,
# spectrum_colour of part A (the same scale as wl_rgb of figs/Q1/_q1_01.py).

_LAB_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

LAB_D = 740.0             # nm, the track spacing of a DVD (as in lab:cri-phone-spectrometer of Q1)
LAB_ALPHA = 45.0          # degrees, the angle of the light from the slit to the normal of the DVD
LAB_F = 3000.0            # px, the focal length of the model camera (as in the lab of chapter 6)
LAB_W = 4000.0            # px, the width of a photo
LAB_X0 = 2000.0           # px, the pixel of the axis of the camera
LAB_FWHM = 4.0            # px, the width of the image of the slit at half its height
LAB_SIG = 1.0             # px, the reading error of a line
LAB_SEED = 2026
LAB_SKY_T = T_SUN         # K, the blackbody of the model of the light of the Sun: 5772 K, as in part A
# The simulated readings (px) of the sample record and of the exercise, from lab_simulate():
HG_READ = (1512, 1643, 2091, 2220, 2228)     # the five mercury lines of LAB_HG
NA_READ = 2268                               # the peak of the low-pressure sodium lamp
LED_READ = 1710                              # the blue peak of the white LED
SKY_READ = {"F": 1850, "b": 1974, "D": 2268, "C": 2549}   # dips of the daylight
HE_READ = (1690, 1912, 2262, 2598)           # the helium lamp of the exercise, lines of LAB_HE


def _lab_rows(*parts) -> list[dict]:
    """The rows of a CSV extract under data/ (comment lines start with #), as dictionaries of strings."""
    with open(os.path.join(_LAB_ROOT, "data", *parts), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(ln for ln in fh if not ln.startswith("#")))


def _lab_lines(spectrum: str) -> list[float]:
    return [float(r["obs_wl_air_nm"]) for r in _lab_rows("A1", "nist-lines", "extract", "lines.csv")
            if r["spectrum"] == spectrum]


# Wavelengths in air (nm) from the NIST ASD: mercury (data/Q1/nist-hg-lines), sodium and helium (data/A1/nist-lines),
# the Balmer lines of hydrogen (data/Q1/nist-h-lines)
LAB_HG = tuple(float(r["obs_wl_air_nm"]) for r in _lab_rows("Q1", "nist-hg-lines", "extract", "hg-lines.csv")
               if r["obs_wl_air_nm"] in ("404.6565", "435.8335", "546.0750", "576.9610", "579.0670"))
LAB_NA = tuple(_lab_lines("Na I"))                       # D2, D1
LAB_HE = tuple(w for w in _lab_lines("He I") if 440 < w < 680)   # 447.1, 501.6, 587.6, 667.8
_BALMER = {int(r["n_upper"]): float(r["obs_wl_nm"]) for r in _lab_rows("Q1", "nist-h-lines", "extract", "h-lines.csv")
           if r["series"] == "Balmer"}
LAB_HALPHA, LAB_HBETA = _BALMER[3], _BALMER[4]
assert [round(w, 2) for w in LAB_HG] == [404.66, 435.83, 546.08, 576.96, 579.07]
assert [round(w, 3) for w in LAB_NA] == [588.995, 589.592] and len(LAB_HE) == 4


def lab_pixel(lam_nm: float, order: int = 1) -> float:
    """The model pixel of a wavelength in the first (or second) order."""
    s = order * lam_nm / LAB_D - math.sin(math.radians(LAB_ALPHA))
    return LAB_X0 + LAB_F * math.tan(math.asin(s))


def lab_lambda(x_px: float) -> float:
    """The wavelength (nm) whose first order lands at the pixel x_px in the model, the inverse of lab_pixel."""
    return LAB_D * (math.sin(math.radians(LAB_ALPHA)) + math.sin(math.atan((x_px - LAB_X0) / LAB_F)))


def lab_fit(xs=HG_READ, ys=LAB_HG) -> dict:
    """The least-squares straight line lambda = a + b x through the readings, with equal weights. It gives back a, b,
    the residuals, s (the standard deviation of the residuals, with n - 2 degrees of freedom) and the covariance
    matrix s^2 (A^T A)^-1 of a and b."""
    x = np.asarray(xs, float)
    y = np.asarray(ys, float)
    m = np.vstack([np.ones_like(x), x]).T
    (a, b), *_ = np.linalg.lstsq(m, y, rcond=None)
    res = y - (a + b * x)
    s2 = float(res @ res) / (len(x) - 2)
    return {"a": float(a), "b": float(b), "res": res, "s": math.sqrt(s2), "cov": s2 * np.linalg.inv(m.T @ m)}


def lab_cal(fit: dict, x_px: float, sig_x: float = LAB_SIG) -> tuple[float, float, float, float]:
    """The calibrated wavelength at x_px and its uncertainties: (lambda, from the fit with the covariance, from the
    fit without it, from the fit with the covariance and the reading error b sig_x in quadrature)."""
    cv = fit["cov"]
    full = math.sqrt(cv[0, 0] + x_px ** 2 * cv[1, 1] + 2 * x_px * cv[0, 1])
    nocov = math.sqrt(cv[0, 0] + x_px ** 2 * cv[1, 1])
    return fit["a"] + fit["b"] * x_px, full, nocov, math.hypot(full, fit["b"] * sig_x)


def lab_fit_centred(xs=HG_READ, ys=LAB_HG) -> dict:
    """The same least-squares line written about the mean pixel, lambda = lbar + k (x - xbar), as the text writes
    it. Then lbar is the mean of the wavelengths, and its uncertainty s/sqrt(n) is independent of that of the slope
    k, sigma_k = s / sqrt(sum (x - xbar)^2): the covariance of the two is zero."""
    x = np.asarray(xs, float)
    y = np.asarray(ys, float)
    xbar, lbar = float(x.mean()), float(y.mean())
    sxx = float(((x - xbar) ** 2).sum())
    k = float(((x - xbar) * (y - lbar)).sum()) / sxx
    res = y - (lbar + k * (x - xbar))
    s = math.sqrt(float(res @ res) / (len(x) - 2))
    return {"xbar": xbar, "lbar": lbar, "k": k, "s": s, "sk": s / math.sqrt(sxx), "res": res, "n": len(x)}


def lab_cal_centred(fit: dict, x_px: float, sig_x: float = LAB_SIG) -> tuple[float, float, float]:
    """The calibrated wavelength at x_px and its uncertainties: (lambda, from the fit, from the fit and the reading
    error k sig_x in quadrature)."""
    lam = fit["lbar"] + fit["k"] * (x_px - fit["xbar"])
    sfit = math.hypot(fit["s"] / math.sqrt(fit["n"]), (x_px - fit["xbar"]) * fit["sk"])
    return lam, sfit, math.hypot(sfit, fit["k"] * sig_x)


lab_colour = spectrum_colour   # the one switch for the colour of a wavelength in the lab figures


def lab_dim(hexcol: str, k: float) -> str:
    """The colour hexcol at the brightness k (0 to 1) on white paper: a mix towards white, so that a dark part of a
    photo strip prints pale. Used for strips that show a spectrum as the photo shows it."""
    rgb = [int(hexcol[i:i + 2], 16) for i in (1, 3, 5)]
    k = min(1.0, max(0.0, k))
    return "#" + "".join(f"{round(255 - (255 - v) * k):02X}" for v in rgb)


def camera_response(lam_nm):
    """The model of the relative response of a phone camera of figs/Q1/_q1_01.py: zero below about 390 nm and above
    about 690 nm, where the filter for the infrared cuts. A model for the simulated spectra only."""
    lam = np.asarray(lam_nm, float)
    return 1 / (1 + np.exp(-(lam - 415) / 9)) / (1 + np.exp((lam - 655) / 9))


def _gauss(x, x0, w):
    return np.exp(-4 * math.log(2) * ((np.asarray(x, float) - x0) / w) ** 2)


# The fluorescent tube, as in fig:cri-lab-lamp of Q1: the five mercury lines with model heights, on a phosphor of
# three colours (centre nm, width nm, height)
LAB_HG_H = (0.35, 0.75, 1.0, 0.22, 0.24)
LAB_PHOS = ((450.0, 50.0, 0.10), (487.0, 6.0, 0.22), (543.5, 3.0, 0.55), (587.0, 5.0, 0.12), (611.6, 4.0, 0.85))


def lab_px_width() -> float:
    """The width of a line in nm near the middle of the photo, LAB_FWHM pixels."""
    return LAB_FWHM * LAB_D / LAB_F


def tube(x_px):
    """The simulated row of the photo of a fluorescent tube against the pixel: the mercury lines at the simulated
    readings HG_READ, the phosphor at its model pixels."""
    x = np.asarray(x_px, float)
    lam = np.array([lab_lambda(v) for v in np.atleast_1d(x)])
    s = sum(h * _gauss(x, xr, LAB_FWHM) for xr, h in zip(HG_READ, LAB_HG_H))
    s = s + sum(h * _gauss(lam, w0, math.hypot(fw, lab_px_width())) for w0, fw, h in LAB_PHOS)
    return s


def sodium_low(lam_nm):
    """A low-pressure sodium lamp as the phone sees it: the two D lines, D2 with twice the height of D1 as in the
    intensities of the NIST ASD, each the width of the image of the slit."""
    w = lab_px_width()
    return _gauss(lam_nm, LAB_NA[0], w) + 0.5 * _gauss(lam_nm, LAB_NA[1], w)


def sodium_high(lam_nm):
    """A model of a high-pressure sodium lamp: the D lines broadened by the pressure to some 30 nm, with the middle
    taken out by the cooler sodium near the wall (self-reversal), so that the light comes in a blue and a stronger
    red wing (Nijdam and others 2022, section 2.2.1: most of the visible light lies in the red wings of D2 and D1),
    on a weak continuum, with the lines of sodium near 568.8 nm and 615.8 nm. Shape and heights are a model."""
    lam = np.asarray(lam_nm, float)
    w = lab_px_width()
    half = np.where(lam < 589.3, 8.0, 12.0)
    wings = 1.0 / (1 + ((lam - 589.3) / half) ** 2) * (1 - 0.92 * _gauss(lam, 589.3, 7.0))
    return (1.9 * wings + 0.75 * _gauss(lam, 568.8, 1.5 * w) + 0.55 * _gauss(lam, 615.8, 2.0 * w)
            + 0.05 * _gauss(lam, 600, 120))


def led(lam_nm):
    """The model of a white LED of Q1: the blue chip at 452 nm (FWHM 22 nm) and the phosphor near 560 nm (FWHM
    120 nm). Relative units."""
    return _gauss(lam_nm, 452, 22) + 0.42 * _gauss(lam_nm, 560, 120)


def _planck(lam_nm, t):
    lam = np.asarray(lam_nm, float) * 1e-9
    return 1 / lam ** 5 / np.expm1(1.438776877e-2 / (lam * t))


def sky_atlas() -> tuple[np.ndarray, np.ndarray]:
    """The residual flux of the Sun (data/A1/solar-spectrum, 380 to 700 nm at 0.01 nm), air wavelengths."""
    r = _lab_rows("A1", "solar-spectrum", "extract", "atlas.csv")
    return np.array([float(v["wl_air_nm"]) for v in r]), np.array([float(v["residual_flux"]) for v in r])


def sky(lam_out=None):
    """The daylight of the blue sky as the phone sees it: the residual flux of the atlas times a blackbody at
    LAB_SKY_T times lambda^-4 for the blue of the sky, times the camera response, smoothed to the width of a line.
    Gives back (wavelengths, brightness) on a step of 0.05 nm from 385 to 695 nm, or at lam_out."""
    wl, fx = sky_atlas()
    y = fx * _planck(wl, LAB_SKY_T) * wl ** -4.0
    sig = lab_px_width() / (2 * math.sqrt(2 * math.log(2))) / 0.01   # the width of the smoothing in steps of 0.01 nm
    k = np.arange(-int(5 * sig), int(5 * sig) + 1)
    ker = np.exp(-0.5 * (k / sig) ** 2)
    ys = np.convolve(y, ker / ker.sum(), mode="same")
    out = np.arange(385.0, 695.0001, 0.05) if lam_out is None else np.asarray(lam_out, float)
    v = np.interp(out, wl, ys) * camera_response(out)
    return out, v / v.max()


def lab_simulate() -> dict:
    """The simulated readings: the model pixels plus the reading error, rounded. The order of the draws: the five
    mercury lines, the sodium peak, the blue peak of the LED, the four dips of the daylight, the four helium lines.
    The model pixel of a peak or a dip is where the model spectrum has its maximum or minimum."""
    rng = np.random.default_rng(LAB_SEED)
    out = {"hg": tuple(round(lab_pixel(w) + rng.normal(0, LAB_SIG)) for w in LAB_HG)}
    xs = np.arange(1400.0, 2800.0, 0.05)
    lam = np.array([lab_lambda(x) for x in xs])

    def peak(f, lo, hi, sign=1):
        m = (lam > lo) & (lam < hi)
        y = sign * np.asarray(f(lam[m]))
        return xs[m][int(np.argmax(y))]

    out["na"] = round(peak(sodium_low, 585, 593) + rng.normal(0, LAB_SIG))
    out["led"] = round(peak(led, 430, 480) + rng.normal(0, LAB_SIG))
    out["sky"] = {}
    for name, lo, hi in (("F", 485, 487.5), ("b", 515.5, 519.5), ("D", 588, 590.5), ("C", 655.5, 657)):
        out["sky"][name] = round(peak(lambda v: sky(v)[1], lo, hi, sign=-1) + rng.normal(0, LAB_SIG))
    out["he"] = tuple(round(lab_pixel(w) + rng.normal(0, LAB_SIG)) for w in LAB_HE)
    return out
