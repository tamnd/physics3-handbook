"""A1, Chapter 9: the shared code of the figures of How stars die.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

import numpy as np

from phb.figlib import style

from _a1_01 import not_to_scale, rows, sun  # noqa: F401
from _a1_04 import legend  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "data", "A1")


# A1 chapter 9, sections 01 to 03 (part A) -----------------------------------------------------------------------
# The numbers of the Sun (the IAU 2015 nominal values, prsa2016) and the constants of the book (constants.yaml).
AU = 149597870700.0          # m, exact
L_SUN = 3.828e26             # W, the nominal luminosity
R_SUN = 6.957e8              # m, the nominal radius
T_SUN = 5772.0               # K, the nominal effective temperature
GM_SUN = 1.3271244e20        # m^3/s^2, the nominal GM of the Sun
G = 6.67430e-11              # m^3/(kg s^2)
M_SUN = GM_SUN / G           # kg, 1.98841e30
SIGMA = 5.670374419e-8       # W/(m^2 K^4)
HBAR = 1.054571817e-34       # J s
C = 299792458.0              # m/s
M_E = 9.1093837015e-31       # kg
M_P = 1.67262192369e-27      # kg
M_U = 1.66053906660e-27      # kg
K_B = 1.380649e-23           # J/K
R_EARTH = 6.371e6            # m, the mean radius of the Earth
YEAR = 365.25 * 86400        # s, the Julian year

# Stars of the text. Arcturus: Ramirez and Allende Prieto 2011 (ramirez2011). Sirius A and B: Bond et al. 2017
# (bond2017).
ARCTURUS = dict(m=1.08, r=25.4, teff=4286.0)
SIRIUS_A = dict(r=1.7144, teff=9845.0, lum=24.74)
SIRIUS_B = dict(m=1.018, r=0.008098, teff=25369.0, lum=0.02448)

MIST = os.path.join(DATA, "mist-tracks", "extract")
STAGES = os.path.join(DATA, "burning-stages", "extract", "burning-stages.csv")


def lum(r: float, t: float) -> float:
    """eq:str-luminosity-radius in units of the Sun: L/L_sun = (R/R_sun)^2 (T/T_sun)^4."""
    return r * r * (t / T_SUN) ** 4


def track(mass: float) -> dict[str, np.ndarray]:
    """A MIST v1.2 track of data/A1/mist-tracks (choi2016, dotter2016), as arrays by column name."""
    d = rows(os.path.join(MIST, f"track-{mass:.1f}.csv"))
    return {k: np.array([r[k] for r in d]) for k in d[0]}


def events(mass: float) -> dict[str, dict]:
    """The state of a MIST track at its primary EEPs and turning points (events.csv), by event name."""
    return {r["event"]: r for r in rows(os.path.join(MIST, "events.csv")) if r["initial_mass"] == mass}


def stages(mass: float) -> list[dict]:
    """The burning stages of a star in Table I of Woosley, Heger and Weaver 2002 (woosley2002), in order: stage,
    T_c_K, rho_c_kg_m3, mass_msun, L_lsun, R_rsun, duration, duration_unit, duration_yr."""
    return [r for r in rows(STAGES) if r["mass_initial_msun"] == mass]


def hr_frame(c, box, t_hot: float, t_cool: float, l_lo: float, l_hi: float, tticks, lticks, ph):
    """An HR diagram: log L against log T_eff, hot on the left, in the box (x0, y0, x1, y1). The x of the frame is
    -log10 T, so that the hot side is on the left. Returns the frame and the map (T, L) -> point."""
    f = ph.Frame(c, (-math.log10(t_hot), -math.log10(t_cool)), (l_lo, l_hi), box=box)
    f.axes("", "", xticks=[-math.log10(t) for t in tticks], xticklabels=[f"{t:,.0f}".replace(",", r"\,")
                                                                      for t in tticks],
           yticks=lticks, yticklabels=[f"10^{{{k}}}" if k not in (0, 1) else ("1" if k == 0 else "10")
                                       for k in lticks], grid=False)

    def at(t: float, lum_: float):
        return f(-math.log10(t), math.log10(lum_))
    return f, at


# The images of data/A1/jwst-images: the Crab Nebula and the Ring Nebula by the JWST (esawebb2023crab,
# esawebb2023ring) and Betelgeuse by the VLT (montarges2021), as grey grids of 0 to 255, row 0 at the top.
IMAGES = os.path.join(DATA, "jwst-images", "extract")


def grey(name: str) -> np.ndarray:
    """The grey grid `name` (as ring-weic2320b.csv) as an array of 0 to 255, row 0 at the top."""
    info = image_info(name)
    img = np.zeros((int(info["grid_h"]), int(info["grid_w"])), dtype=float)
    with open(os.path.join(IMAGES, name), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("row"):
                continue
            r, c0, h = line.strip().split(",")
            v = list(bytes.fromhex(h))
            img[int(r), int(c0): int(c0) + len(v)] = v
    return img


def image_info(name: str) -> dict:
    """The row of images.csv for the grid `name`: its size, scale, north angle and the place of its target."""
    for r in rows(os.path.join(IMAGES, "images.csv")):
        if r["file"] == name:
            return r
    raise KeyError(name)


def shrink(img: np.ndarray, k: int) -> np.ndarray:
    """The means of k x k blocks of an image; the rows and columns left over at the bottom and right are dropped."""
    h, w = img.shape[0] // k * k, img.shape[1] // k * k
    return img[:h, :w].reshape(h // k, k, w // k, k).mean(axis=(1, 3))


def runs(levels: np.ndarray):
    """The runs of equal level along each row of an image of levels: (row, first column, last column, level), for
    the levels of 0 and up (a level below 0 is left out)."""
    out = []
    for j, row in enumerate(levels):
        i, n = 0, len(row)
        while i < n:
            s = row[i]
            e = i
            while e + 1 < n and row[e + 1] == s:
                e += 1
            if s >= 0:
                out.append((j, i, e, int(s)))
            i = e + 1
    return out


NEGATIVE = (0.9, 0.78, 0.64, 0.5, 0.36, 0.2, 0.05)   # the tints of ink, from the faintest level to the brightest


def negative(c, img: np.ndarray, edges, x0: float = 0.0, y0: float = 0.0, step: float = 1.0):
    """Draw an image as a negative in levels of grey: a pixel at or above edges[k] (and below edges[k + 1]) is filled
    with the tint NEGATIVE[k] of ink, so that the brighter the light, the darker the fill; below edges[0] stays white.
    Pixel (j, i) covers the square from (x0 + i step, y0 - j step) to the right and down."""
    from phb.figlib import tint
    assert len(edges) <= len(NEGATIVE)
    lev = np.searchsorted(np.asarray(edges, float), img, side="right") - 1
    for j, i, e, s in runs(lev):
        top = y0 - j * step
        a, b = x0 + i * step, x0 + (e + 1) * step + 0.3 * step
        c.polygon([(a, top - 1.3 * step), (b, top - 1.3 * step), (b, top), (a, top)],
                  fill=tint("ink", NEGATIVE[len(NEGATIVE) - len(edges) + s]), color=None)
