"""A1, Chapter 6: the shared code of the figures of Distances to the stars.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

import numpy as np

from _a1_01 import not_to_scale, rows, star, star_r, sun  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# A1 chapter 6, sections 01 and 02 and index (part A) -------------------------------------------------------------
# The parallax, the aberration and the parsec (fig:dst-thumb to fig:dst-parsec), and the Gaia DR3 map of the sky in
# star counts (fig:dst-opening) from data/A1/gaia-dr3-sky-counts.
SKY = os.path.join(ROOT, "data", "A1", "gaia-dr3-sky-counts", "extract")

ARCSEC = 180 / math.pi * 3600             # arcseconds in a radian, 206264.806
AU = 149597870700.0                       # m, constants.yaml (IAU 2012 Resolution B2)
C_LIGHT = 299792458.0                     # m/s, constants.yaml
PC_AU = 648000 / math.pi                  # au in a parsec, exact (IAU 2015 Resolution B2, refs/mamajek2015.yaml)
PC_M = PC_AU * AU                         # 3.0857e16 m
JULIAN_YEAR = 365.25 * 86400              # s, the year of the light-year
LY_M = C_LIGHT * JULIAN_YEAR              # 9.4607e15 m
PC_LY = PC_M / LY_M                       # 3.2616
SIDEREAL_YEAR = 365.256363 * 86400        # s, one orbit of the Earth
V_EARTH = 2 * math.pi * AU / SIDEREAL_YEAR    # m/s, the mean speed of the Earth on its orbit, 29.78 km/s
KAPPA = V_EARTH / C_LIGHT * ARCSEC        # arcsec, the constant of aberration, 20.49
assert abs(PC_AU - 206264.806) < 1e-3 and abs(PC_LY - 3.2616) < 1e-4 and abs(KAPPA - 20.49) < 0.01

NSIDE5 = 32                               # HEALPix level 5
PIX5_DEG2 = 4 * math.pi * (180 / math.pi) ** 2 / (12 * NSIDE5 ** 2)    # 3.357 square degrees


def gaia_stars() -> dict[str, dict]:
    """The three stars of the data set: name, source_id, ra_deg, dec_deg, parallax_mas, parallax_error_mas, g_mag."""
    return {r["name"]: r for r in rows(os.path.join(SKY, "stars.csv"))}


def sky_counts() -> np.ndarray:
    """The number of Gaia DR3 sources in each of the 12288 HEALPix pixels of level 5 (nested, ICRS)."""
    n = np.zeros(12 * NSIDE5 ** 2, dtype=np.int64)
    for r in rows(os.path.join(SKY, "sky-counts-hpx5.csv")):
        n[int(r["hpx5"])] = int(r["n"])
    return n


def _spread(v: np.ndarray) -> np.ndarray:
    """Put the bits of v in the even places: b0 b1 b2 ... -> b0 0 b1 0 b2 ..."""
    out = np.zeros_like(v)
    for i in range(16):
        out |= ((v >> i) & 1) << (2 * i)
    return out


def ang2pix_nest(nside: int, ra_deg, dec_deg) -> np.ndarray:
    """The HEALPix pixel (nested scheme) of the directions (ra, dec) in degrees, as in Gorski et al. (2005)."""
    ra = np.radians(np.asarray(ra_deg, float)) % (2 * math.pi)
    z = np.sin(np.radians(np.asarray(dec_deg, float)))
    tt = ra / (math.pi / 2)                                           # 0 to 4
    za = np.abs(z)
    face = np.zeros(z.shape, dtype=np.int64)
    ix = np.zeros(z.shape, dtype=np.int64)
    iy = np.zeros(z.shape, dtype=np.int64)
    eq = za <= 2 / 3
    # the equatorial belt
    t1 = nside * (0.5 + tt[eq])
    t2 = nside * z[eq] * 0.75
    jp = (t1 - t2).astype(np.int64)
    jm = (t1 + t2).astype(np.int64)
    ifp, ifm = jp // nside, jm // nside
    face[eq] = np.where(ifp == ifm, ifp | 4, np.where(ifp < ifm, ifp, ifm + 8))
    ix[eq] = jm & (nside - 1)
    iy[eq] = nside - (jp & (nside - 1)) - 1
    # the polar caps
    po = ~eq
    ntt = np.minimum(3, tt[po].astype(np.int64))
    tp = tt[po] - ntt
    tmp = nside * np.sqrt(3 * (1 - za[po]))
    jp = np.minimum(nside - 1, (tp * tmp).astype(np.int64))
    jm = np.minimum(nside - 1, ((1 - tp) * tmp).astype(np.int64))
    north = z[po] >= 0
    face[po] = np.where(north, ntt, ntt + 8)
    ix[po] = np.where(north, nside - jm - 1, jp)
    iy[po] = np.where(north, nside - jp - 1, jm)
    return face * nside * nside + _spread(ix) + (_spread(iy) << 1)


# The rotation from ICRS to galactic coordinates, the matrix A_G' of the Gaia documentation (Section 4.1.7) and of
# the Hipparcos catalogue: r_gal = A @ r_icrs.
A_GAL = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
                  [+0.4941094278755837, -0.4448296299600112, +0.7469822444972189],
                  [-0.8676661490190047, -0.1980763734312015, +0.4559837761750669]])


def gal_to_icrs(l_deg, b_deg):
    """Right ascension and declination in degrees of the galactic longitude and latitude (l, b) in degrees."""
    l, b = np.radians(np.asarray(l_deg, float)), np.radians(np.asarray(b_deg, float))
    v = np.stack([np.cos(b) * np.cos(l), np.cos(b) * np.sin(l), np.sin(b)])
    r = np.tensordot(A_GAL.T, v, axes=1)
    return np.degrees(np.arctan2(r[1], r[0])) % 360, np.degrees(np.arcsin(np.clip(r[2], -1, 1)))


def icrs_to_gal(ra_deg, dec_deg):
    """Galactic longitude and latitude in degrees of (ra, dec) in degrees."""
    a, d = np.radians(np.asarray(ra_deg, float)), np.radians(np.asarray(dec_deg, float))
    v = np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    r = np.tensordot(A_GAL, v, axes=1)
    return np.degrees(np.arctan2(r[1], r[0])) % 360, np.degrees(np.arcsin(np.clip(r[2], -1, 1)))


def mollweide(lon_deg, lat_deg):
    """The Mollweide projection, equal in area: x from -2 sqrt 2 to 2 sqrt 2, y from -sqrt 2 to sqrt 2. The
    longitude grows to the left, as on a map of the sky seen from inside; lon is taken from -180 to 180."""
    lon = np.radians((np.asarray(lon_deg, float) + 180) % 360 - 180)
    lat = np.radians(np.asarray(lat_deg, float))
    t = lat.copy()
    for _ in range(50):
        f = 2 * t + np.sin(2 * t) - math.pi * np.sin(lat)
        t = t - f / np.where(np.abs(np.cos(t)) < 1e-12, 1e-12, 2 + 2 * np.cos(2 * t))
    return -2 * math.sqrt(2) / math.pi * lon * np.cos(t), math.sqrt(2) * np.sin(t)


def mollweide_inv(x, y):
    """The longitude (-180 to 180, growing to the left) and latitude in degrees of the point (x, y) of the
    Mollweide map; NaN outside the ellipse."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    inside = (x / (2 * math.sqrt(2))) ** 2 + (y / math.sqrt(2)) ** 2 <= 1
    t = np.arcsin(np.clip(y / math.sqrt(2), -1, 1))
    lat = np.degrees(np.arcsin(np.clip((2 * t + np.sin(2 * t)) / math.pi, -1, 1)))
    lon = np.degrees(-math.pi * x / (2 * math.sqrt(2) * np.cos(t)))
    return np.where(inside, lon, np.nan), np.where(inside, lat, np.nan)


def sun_longitude(day: float) -> float:
    """The ecliptic longitude of the Sun in degrees, day days after 2000 January 1.5 (the low-precision formula of
    the Astronomical Almanac, good to 0.01 degree)."""
    g = math.radians(357.528 + 0.9856003 * day)
    return (280.460 + 0.9856474 * day + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g)) % 360


def parallax_shift(lam_sun: float, lam: float, beta: float, plx: float) -> tuple[float, float]:
    """The shift of a star at ecliptic longitude lam and latitude beta (degrees) by its parallax plx, when the Sun is
    at the longitude lam_sun: (east, north) along the ecliptic and towards its north pole, in the unit of plx. The
    star moves towards the Sun, by plx times the part of the Sun's direction across the line of sight."""
    d = math.radians(lam_sun - lam)
    return plx * math.sin(d), -plx * math.sin(math.radians(beta)) * math.cos(d)


def aberration_shift(lam_sun: float, lam: float, beta: float, kappa: float = KAPPA) -> tuple[float, float]:
    """The shift of the same star by the aberration of light: towards the point to which the Earth moves, 90 degrees
    west of the Sun on the ecliptic, by kappa times the part of that direction across the line of sight."""
    d = math.radians(lam_sun - lam)
    return -kappa * math.cos(d), -kappa * math.sin(math.radians(beta)) * math.sin(d)


def day_of(year: int, month: int, day: int) -> float:
    """Days from 2000 January 1.5 to 0 h of the date (Gregorian)."""
    a = (14 - month) // 12
    y, m = year + 4800 - a, month + 12 * a - 3
    jdn = day + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045
    return jdn - 0.5 - 2451545.0
