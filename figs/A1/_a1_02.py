"""A1, Chapter 2: the shared drawings and the data of the figures of Earth, Moon and Sun.

It adds to the house sky style of _a1_01 (the Sun, the horizon, "not to scale", the compass) the Moon as it looks
from the Earth at a phase angle, the sizes of the bodies, the two shadows of a sphere (@eq:ems-umbra-length and
@eq:ems-shadow-radii) and the data loaders.

The data: the positions of the Sun and the Moon from JPL Horizons (data/A1/horizons-moon, geocentric, apparent, UT;
angles in degrees, distances in au) and the daily table of the simulation sims/A1/skychart (out/days.csv: the local
noon, the declination and the noon altitude of the Sun, and the elongation, the phase angle and the lit fraction
of the Moon, for Hanoi).
"""

import math
import os

import numpy as np

from phb.figlib import style
from phb.figlib.tikz import tint

import _a1_01 as k1
from _a1_01 import (HERE, ROOT, PLACES, OBLIQUITY, rows, sun, horizon, not_to_scale, compass, star,  # noqa: F401
                    sun_place, sun_altaz, jd)

HORIZONS = os.path.join(ROOT, "data", "A1", "horizons-moon", "extract", "moon-sun.csv")
DAYS = os.path.join(ROOT, "sims", "A1", "skychart", "out", "days.csv")

# Sizes in km: the mean and the equatorial radius of the Earth (GRS80), the radius of the Moon, the nominal radius
# of the Sun (IAU 2015 B3) and the astronomical unit (IAU 2012 B2).
R_E = 6371.0088
R_EQ = 6378.137
R_M = 1737.4
R_SUN = 695700.0
AU = 149597870.7
D_MOON = 384400.0       # the mean distance of the Moon, km

_FLOATS = ("jd_ut", "sun_ra", "sun_dec", "sun_dist", "moon_ra", "moon_dec", "moon_dist", "moon_lit",
           "moon_elong", "moon_phase")


def horizons(run: str | None = None) -> list[dict]:
    """The rows of the Horizons extract, with the numbers as floats. run is "year" (every 6 h over 2026 and 2027),
    "le2025" (every 2 min through the eclipse of the Moon of 7 September 2025), "se2026" or "se2027" (every minute
    through the eclipses of the Sun of 12 August 2026 and 2 August 2027), or None for all. The distances are in au;
    moon_lit is in percent; date_ut is the text of Horizons, as "2026-Jan-01 00:00"."""
    out = []
    for r in rows(HORIZONS):
        if run is not None and r["run"] != run:
            continue
        d = dict(r)
        for key in _FLOATS:
            d[key] = float(r[key])
        out.append(d)
    return out


def days() -> list[dict]:
    """The rows of sims/A1/skychart/out/days.csv (Hanoi, 2027): date, noon_local (hh:mm:ss), noon_dec_deg,
    noon_alt_deg, moon_elong_deg, moon_phase_deg, moon_lit (0 to 1), as text."""
    return rows(DAYS)


def sep(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    """The angle in degrees between two directions given by right ascension and declination in degrees."""
    a1, d1, a2, d2 = map(math.radians, (ra1, dec1, ra2, dec2))
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2)
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


def lit_fraction(psi: float) -> float:
    """The lit fraction of the disc at the phase angle psi in degrees, (1 + cos psi)/2 (@eq:ems-lit-fraction)."""
    return (1 + math.cos(math.radians(psi))) / 2


def ang_diam(D: float, d: float) -> float:
    """The angular diameter in degrees of a sphere of diameter D at the distance d of its centre (same unit)."""
    return math.degrees(2 * math.asin(D / (2 * d)))


def umbra_length(d: float, R: float, R_sun: float = R_SUN) -> float:
    """The length of the umbra of a sphere of radius R at the distance d from the centre of the Sun
    (@eq:ems-umbra-length): L = d R/(R_sun - R)."""
    return d * R / (R_sun - R)


def shadow_radii(x: float, d: float, R: float, R_sun: float = R_SUN) -> tuple[float, float]:
    """The radii of the umbra and of the penumbra at the distance x behind a sphere of radius R at the distance d
    from the Sun (@eq:ems-shadow-radii). A negative umbra radius means the umbra has ended: the shadow there is
    annular."""
    return R - x * (R_sun - R) / d, R + x * (R_sun + R) / d


def moon_face(c, p, r: float, psi: float, waxing: bool = True, dark: str = "muted", k: float = 0.55,
              edge: str = "ink", width: float = style.VECTOR, tilt: float = 0.0, n: int = 90):
    """The Moon as it looks from the Earth at the phase angle psi in degrees (0 full, 180 new): a disc of radius r
    at p whose dark part is a tint of `dark` and whose lit part is white. The terminator is half an ellipse with
    the semi-axis r cos(psi) across the line of the horns, the horns at the ends of a diameter. waxing=True puts
    the lit side on the right (west, the evening Moon seen from the north); tilt turns the line of the horns by
    that many degrees counterclockwise from the vertical."""
    p = np.asarray(p, float)
    c.circle(p, r, color=None, fill=tint(dark, k))
    s = 1.0 if waxing else -1.0
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    limb = np.stack([s * r * np.cos(t), r * np.sin(t)], axis=1)
    term = np.stack([-s * r * math.cos(math.radians(psi)) * np.cos(t[::-1]), r * np.sin(t[::-1])], axis=1)
    pts = np.vstack([limb, term])
    a = math.radians(tilt)
    rot = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    pts = pts @ rot.T + p
    c.path(pts, color=None, closed=True, fill="white")
    c.circle(p, r, color=edge, width=width)
    return pts
