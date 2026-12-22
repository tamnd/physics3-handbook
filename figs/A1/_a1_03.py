"""A1, Chapter 3: the shared data and drawings of the figures of Planets and Kepler's laws.

The data: the three extracts of the planets in data/A1/horizons-sky (JPL Horizons, DE441), made by its fetch.py:
planets-2024-2027.csv (the geocentric places of the five planets that the eye sees, one row a day or every five days),
events-2010-2035.csv (the oppositions, the conjunctions, the quadratures and the greatest elongations, found from
daily rows) and earth-mars-2024-2025.csv (the heliocentric vectors of the Earth and Mars in the ecliptic of J2000).

The orbits: the mean elements of J2000 of the planets (Standish and Williams, JPL, valid from 1800 to 2050), the
semi-major axis a in au and the sidereal period in days. The house sky style is that of Chapter 1 (_a1_01).
"""

import math
import os
from datetime import date

import numpy as np

import _a1_01 as k

ROOT = k.ROOT
HS = os.path.join(ROOT, "data", "A1", "horizons-sky", "extract")

# the obliquity of the ecliptic of J2000, in degrees (IAU 2006)
EPS2000 = 23.43928

# the semi-major axes (au) of the mean J2000 orbits and the sidereal periods (days)
A = {"Mercury": 0.38710, "Venus": 0.72334, "Earth": 1.00000, "Mars": 1.52371, "Jupiter": 5.20289,
     "Saturn": 9.53668, "Uranus": 19.18916, "Neptune": 30.06992}
P = {"Mercury": 87.969, "Venus": 224.701, "Earth": 365.256, "Mars": 686.980, "Jupiter": 4332.59,
     "Saturn": 10759.22, "Uranus": 30685.4, "Neptune": 60189.0}
# the eccentricities of the mean J2000 orbits
E = {"Mercury": 0.20563, "Venus": 0.00678, "Earth": 0.01671, "Mars": 0.09339, "Jupiter": 0.04839,
     "Saturn": 0.05386}
YEAR = P["Earth"]

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def day(s: str) -> date:
    """The date of a string as 2024-Jul-01 (the form of the Horizons tables)."""
    y, m, d = s.split("-")
    return date(int(y), MONTHS.index(m) + 1, int(d))


def jd_of(d: date, hour: float = 12.0) -> float:
    """The Julian date of a calendar date at an hour of UT."""
    return k.jd(d.year, d.month, d.day, hour, tz=0.0)


def planets(body: str) -> list[dict]:
    """The rows of planets-2024-2027.csv for one planet, each with the date (a datetime.date) and the Julian date
    jd at 12:00 UT added: ra_j2000, dec_j2000 (degrees), delta_au, elong_deg and the flag L (morning) or T (evening)."""
    out = []
    for r in k.rows(os.path.join(HS, "planets-2024-2027.csv")):
        if r["body"] == body:
            r["date"] = day(r["date_ut"])
            r["jd"] = jd_of(r["date"])
            out.append(r)
    assert out, body
    return out


def at(body: str, d: date) -> dict:
    """The row of planets() of a planet on one date."""
    for r in planets(body):
        if r["date"] == d:
            return r
    raise KeyError((body, d))


def events(body: str | None = None, kind: str | None = None) -> list[dict]:
    """The rows of events-2010-2035.csv (body, event, jd_ut, delta_au, elong_deg), of one planet and one kind of
    event if asked, in the order of time."""
    rs = k.rows(os.path.join(HS, "events-2010-2035.csv"))
    rs = [r for r in rs if (body is None or r["body"] == body) and (kind is None or r["event"] == kind)]
    return sorted(rs, key=lambda r: r["jd_ut"])


def earth_mars() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The Julian dates (TDB) and the heliocentric vectors (au, ecliptic of J2000) of the Earth and Mars every two
    days from 1 September 2024 to 31 May 2025."""
    rs = k.rows(os.path.join(HS, "earth-mars-2024-2025.csv"))
    t = np.array([r["jd_tdb"] for r in rs if r["body"] == "Earth"])
    e = np.array([[r["x_au"], r["y_au"], r["z_au"]] for r in rs if r["body"] == "Earth"])
    m = np.array([[r["x_au"], r["y_au"], r["z_au"]] for r in rs if r["body"] == "Mars"])
    assert len(t) == len(m)
    return t, e, m


def date_of(t: float) -> date:
    """The calendar date (UT) of a Julian date."""
    return date.fromordinal(int(math.floor(t + 0.5 - 1721424.5)))


def ecliptic_radec(lam: float, eps: float = EPS2000) -> tuple[float, float]:
    """The right ascension and declination (J2000, degrees) of the point of the ecliptic at the longitude lam."""
    return k.sun_radec(lam, eps)


def ecliptic_of(ra: float, dec: float, eps: float = EPS2000) -> tuple[float, float]:
    """The ecliptic longitude and latitude (degrees) of a place given by its right ascension and declination, all in
    the frame of J2000."""
    a, d, e = math.radians(ra), math.radians(dec), math.radians(eps)
    b = math.asin(math.sin(d) * math.cos(e) - math.cos(d) * math.sin(e) * math.sin(a))
    lam = math.atan2(math.sin(a) * math.cos(e) + math.tan(d) * math.sin(e), math.cos(a))
    return math.degrees(lam) % 360, math.degrees(b)


def sun_longitude(t: float) -> float:
    """The geometric ecliptic longitude of the Sun (degrees) at the Julian date t, in the frame of J2000: the
    low-accuracy formula of Meeus, chapter 25 (good to about 0.01 degree), less the precession since J2000."""
    c = (t - k.J2000) / 36525
    L0 = 280.46646 + 36000.76983 * c + 0.0003032 * c * c
    M = math.radians(357.52911 + 35999.05029 * c - 0.0001537 * c * c)
    C = ((1.914602 - 0.004817 * c - 0.000014 * c * c) * math.sin(M) + (0.019993 - 0.000101 * c) * math.sin(2 * M)
         + 0.000289 * math.sin(3 * M))
    return (L0 + C - 1.396971 * c) % 360


def unwrap(ra) -> np.ndarray:
    """Right ascensions without the jump from 360 to 0 degrees."""
    return np.degrees(np.unwrap(np.radians(np.asarray(ra, float))))


def r_quadrature(dt: float, syn: float) -> float:
    """The radius of the orbit of an outer planet, in au, from the time dt between an opposition and the next
    quadrature and the synodic period syn (both in days): the Sun-Earth line turns by theta = 360 dt/syn degrees
    against the Sun-planet line, and cos theta = 1/r (circular orbits)."""
    return 1.0 / math.cos(math.radians(360.0 * dt / syn))


def synodic(p: float, year: float = YEAR) -> float:
    """The synodic period of a planet of sidereal period p (both in days): 1/T_syn = |1/p - 1/year|."""
    return 1.0 / abs(1.0 / p - 1.0 / year)


def planet(c, p, r: float = 0.06, label: str | None = None, pos="auto", color: str = "ink", gap: float = 2.0):
    """A planet seen from above: a small ink disk, with an optional name (words)."""
    c.circle(p, r, color=color, width=0.6, fill=color)
    if label:
        c.text(p, label, pos=pos, gap=gap)
