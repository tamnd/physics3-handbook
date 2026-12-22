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
