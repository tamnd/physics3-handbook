"""A1, Chapter 5: the shared code of the figures of Spectra.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

from phb.figlib import style

from _a1_01 import not_to_scale, rows  # noqa: F401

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
