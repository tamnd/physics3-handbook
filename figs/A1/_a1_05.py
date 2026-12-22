"""A1, Chapter 5: the shared code of the figures of Spectra.

Each part of the chapter keeps its helpers in its own block below.
"""

import csv
import os

from phb.figlib import style

from _a1_01 import not_to_scale  # noqa: F401
from _a1_04 import legend  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# A1 chapter 5, index and sections 05 and 07 (part C) -------------------------------------------------------------
# The colour of a wavelength, the strips of the spectra, and the data of the figures of the index, of the Doppler
# shift (sec:spc-doppler) and of the misconceptions (sec:spc-misconceptions).
#
# colour_c: the usual piecewise-linear approximation of the colours of the spectrum (after D. Bruton), from 380 to
# 780 nm, with the light falling off at the two ends of the range of the eye and a gamma of 0.8. It only draws
# strips; it is no measurement of colour. The figures of part C take it through the one name WL_COLOUR, so that the
# chapter can switch to a shared colour scale by changing the line WL_COLOUR = colour_c.
#
# The data: the Balmer lines of H I from data/Q1/nist-h-lines, the Fraunhofer letters from data/A1/nist-lines and
# the Kitt Peak flux atlas of the Sun (Kurucz 2005) from data/A1/solar-spectrum. All wavelengths are in air, in nm.

C_KMS = 299792.458           # km/s, \const{c} of the book
H_LINES = os.path.join(ROOT, "data", "Q1", "nist-h-lines", "extract", "h-lines.csv")
FRAUNHOFER = os.path.join(ROOT, "data", "A1", "nist-lines", "extract", "fraunhofer.csv")
ATLAS = os.path.join(ROOT, "data", "A1", "solar-spectrum", "extract", "atlas.csv")
WINDOWS = os.path.join(ROOT, "data", "A1", "solar-spectrum", "extract", "windows.csv")
H_ALPHA = 656.28             # nm in air: the H-alpha line that the text of sec:spc-doppler uses (NIST 656.279)


def colour_c(nm: float, light: float = 0.0) -> str:
    """A hex colour that looks like light of the wavelength nm (380 to 780 nm), mixed with white by the share light
    (0 the full colour, 1 white). Outside 380 to 780 nm it gives a grey."""
    x = nm
    if x < 380 or x > 780:
        r, g, b = 0.3, 0.3, 0.3
    elif x < 440:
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
    if 380 <= x < 420:
        f = 0.3 + 0.7 * (x - 380) / 40
    elif 700 < x <= 780:
        f = 0.3 + 0.7 * (780 - x) / 80
    else:
        f = 1.0
    out = []
    for v in (r, g, b):
        v = (v * f) ** 0.8 if v > 0 else 0.0
        out.append(v + (1 - v) * light)
    return "#" + "".join(f"{round(255 * min(1.0, max(0.0, v))):02X}" for v in out)


WL_COLOUR = colour_c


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
