"""A1, Chapter 7: the shared code of the figures of The Sun as a star.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

import numpy as np

from _a1_01 import not_to_scale, rows, sun  # noqa: F401
from _a1_04 import legend  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# A1 chapter 7, sections 01 to 03 (part A) -----------------------------------------------------------------------
# The numbers of the Sun that the text uses: the IAU 2015 nominal values (prsa2016), the astronomical unit, and the
# constants of the book (constants.yaml).
AU = 149597870700.0          # m, exact
F_EARTH = 1361.0             # W/m^2, the nominal solar constant
TIM = 1360.8                 # W/m^2, the TIM value at the minimum of 2008 (kopp2011)
U_TIM = 0.5                  # W/m^2, its uncertainty
L_SUN = 3.828e26             # W, the nominal luminosity
R_SUN = 6.957e8              # m, the nominal radius
GM_SUN = 1.3271244e20        # m^3/s^2, the nominal GM of the Sun
G = 6.67430e-11              # m^3/(kg s^2)
M_SUN = GM_SUN / G           # kg, 1.98841e30
SIGMA = 5.670374419e-8       # W/(m^2 K^4)
T_SUN = 5772.0               # K, the nominal effective temperature
B_WIEN = 2.897771955e-3      # m K
H, C, K_B = 6.62607015e-34, 299792458.0, 1.380649e-23
YEAR = 365.25 * 86400        # s, the Julian year
R_EARTH = 6.371e6            # m, the mean radius of the Earth

# The equatorial radii of the planets in km (prsa2016 for the Earth and Jupiter; the IAU WGCCRE values, Archinal et al.
# 2018, for the others), for the figure of the Sun among the planets.
PLANETS = [("Mercury", 2440.5), ("Venus", 6051.8), ("Earth", 6378.1), ("Mars", 3396.2), ("Jupiter", 71492.0),
           ("Saturn", 60268.0), ("Uranus", 25559.0), ("Neptune", 24764.0)]


def luminosity(flux: float = F_EARTH, d: float = AU) -> float:
    """eq:str-luminosity: the power through a sphere of radius d that each square metre of carries flux."""
    return 4 * math.pi * d * d * flux


def t_eff(lum: float = L_SUN, r: float = R_SUN) -> float:
    """eq:str-teff: the temperature of a black-body sphere of radius r and luminosity lum."""
    return (lum / (4 * math.pi * r * r * SIGMA)) ** 0.25


def planck_lambda(lam: float, t: float) -> float:
    """The spectral radiance of a black body, W/(m^2 sr m), at the wavelength lam (m)."""
    return 2 * H * C * C / lam ** 5 / math.expm1(H * C / (lam * K_B * t))


def sun_at_earth(lam_um: float, t: float = T_SUN) -> float:
    """The spectral irradiance at 1 au, W/(m^2 um), of a black-body sphere of the Sun's radius at t:
    pi B_lambda (R/au)^2."""
    return math.pi * planck_lambda(lam_um * 1e-6, t) * (R_SUN / AU) ** 2 * 1e-6


def e490() -> list[tuple[float, float]]:
    """The ASTM E-490 spectrum above the air (data/Q1/solar-am0): wavelength in um, irradiance in W/(m^2 um)."""
    path = os.path.join(ROOT, "data", "Q1", "solar-am0", "extract", "e490.csv")
    return [(r["wavelength_um"], r["irradiance_W_m2_um"]) for r in rows(path)]


def trapz(pts) -> float:
    return sum((pts[i + 1][0] - pts[i][0]) * (pts[i + 1][1] + pts[i][1]) / 2 for i in range(len(pts) - 1))


def band(pts, a: float, b: float) -> float:
    """The integral of a tabulated spectrum from a to b (um), by the trapezoid rule on the points inside."""
    return trapz([p for p in pts if a <= p[0] <= b])


# The lead isochron of Patterson (1956), Table 1: 206Pb/204Pb and 207Pb/204Pb of three stony meteorites and two iron
# meteorites (the troilite of Henbury and Canyon Diablo).
PATTERSON = [("Nuevo Laredo", 50.28, 34.86), ("Forest City", 19.27, 15.95), ("Modoc", 19.48, 15.76),
             ("Henbury", 9.55, 10.38), ("Canyon Diablo", 9.46, 10.34)]
# Today's decay constants of uranium-238 and uranium-235 (Jaffey et al. 1971, per year) and 238U/235U = 137.88.
LAM8, LAM5, K_U = 1.55125e-10, 9.8485e-10, 137.88


def isochron_slope(t: float) -> float:
    """eq:str-isochron: the slope of the isochron of bodies of age t (years)."""
    return math.expm1(LAM5 * t) / (K_U * math.expm1(LAM8 * t))


def isochron_age(slope: float) -> float:
    """The age (years) whose isochron has this slope, by bisection; the slope grows with the age."""
    lo, hi = 1e6, 1e10
    for _ in range(200):
        mid = (lo + hi) / 2
        if isochron_slope(mid) < slope:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def line_fit(xs, ys) -> tuple[float, float]:
    """The least-squares line y = a + b x: (a, b)."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    b = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    return float(y.mean() - b * x.mean()), float(b)


# The time scales of section 03: how long each source keeps the Sun at today's power.
COAL = 3.0e7                 # J/kg, the heat of burning coal (the text's round value)
T_COAL = COAL * M_SUN / L_SUN / YEAR                         # 4900 yr
T_KH = GM_SUN * M_SUN / (R_SUN * L_SUN) / YEAR               # 3.14e7 yr
T_KH_UNIFORM = 0.3 * T_KH                                    # 9.4e6 yr
M_H, M_HE = 1.007825032, 4.002603254                         # u, the masses of the atoms of hydrogen-1 and helium-4
DEFECT = (4 * M_H - M_HE) / (4 * M_H)                        # 0.0071
T_NUC = 0.1 * M_SUN * DEFECT * C * C / L_SUN / YEAR         # 1.0e10 yr, a tenth of the mass turned into helium
AGE = 4.5673e9               # yr, the oldest solids of the Solar System (connelly2012)


# The images of SDO (data/A1/sdo-hmi): 256 x 256 grey images made from the browse JPEGs of HMI and AIA, with the
# centre and the radius of the disk of each in images.csv (row 0 at the top, north up). Courtesy of NASA/SDO and the
# AIA, EVE, and HMI science teams.
SDO = os.path.join(ROOT, "data", "A1", "sdo-hmi", "extract")


def sdo_image(name: str) -> np.ndarray:
    """The grey image `name` (as hmi-20240508.csv) as an array 256 x 256 of 0 to 255, row 0 at the top."""
    img = np.zeros((256, 256), dtype=int)
    with open(os.path.join(SDO, name), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("row"):
                continue
            r, c0, h = line.strip().split(",")
            v = list(bytes.fromhex(h))
            img[int(r), int(c0): int(c0) + len(v)] = v
    return img


def sdo_info(name: str) -> dict:
    """The row of images.csv for the image `name`: the centre x_c_256, y_c_256 and the radius r_256 in pixels."""
    for r in rows(os.path.join(SDO, "images.csv")):
        if r["file"] == name:
            return r
    raise KeyError(name)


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


# A1 chapter 7, sections 06 and 07 (part C) -----------------------------------------------------------------------
# The HMI images of 8 May 2024 with the limb darkening and the magnetic field (data/A1/hmi-jsoc), the sunspot number
# (data/A1/silso-sunspots), the areas of the spots by latitude (data/A1/sunspot-latitudes) and the spot 13664 on five
# days (data/A1/sdo-hmi/extract/spots.csv). HMI: Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams.
JSOC = os.path.join(ROOT, "data", "A1", "hmi-jsoc", "extract")
SILSO = os.path.join(ROOT, "data", "A1", "silso-sunspots", "extract")
LATS = os.path.join(ROOT, "data", "A1", "sunspot-latitudes", "extract")
KM_PER_ARCSEC = R_SUN / 1e3 / 950.89      # km on the Sun per arcsecond at the centre of the disk on 2024-05-08, 731.6


def hex_image(path: str, shape: tuple[int, int]) -> np.ndarray:
    """A grey image written as rows of hex (row, first_col, hex), as an array of 0 to 255, row 0 at the top."""
    img = np.zeros(shape, dtype=int)
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("row"):
                continue
            j, i0, h = line.strip().split(",")
            v = list(bytes.fromhex(h))
            img[int(j), int(i0): int(i0) + len(v)] = v
    return img


def jsoc_info() -> dict:
    """The one row of hmi-jsoc/extract/images.csv: the disk of the GIF and the boxes of the group 13664."""
    return rows(os.path.join(JSOC, "images.csv"))[0]


def magnetogram() -> np.ndarray:
    """The line-of-sight field around 13664 in gauss, 96 rows (north at the top) of 160 pixels of 2.016 arcsec."""
    return np.array([[r[f"c{j}"] for j in range(160)] for r in rows(os.path.join(JSOC, "m-spot.csv"))], dtype=float)


def eddington(mu):
    """The limb darkening of the Eddington approximation: I(mu)/I(1) = (2 + 3 mu)/5, mu the cosine of the angle
    between the line of sight and the vertical (carroll2007)."""
    return (2 + 3 * np.asarray(mu, float)) / 5


def fill_levels(c, lev: np.ndarray, x0: float, y0: float, dx: float, dy: float, shades, over: float = 0.3):
    """Draw an image of levels as runs of cells: the cell (j, i) has its top left corner at (x0 + i dx, y0 - j dy).
    Each run is a filled box of the shade of its level, a little larger (over) to close the seams."""
    for j, i, e, s in runs(lev):
        y1 = y0 - j * dy
        c.polygon([(x0 + i * dx, y1 - dy * (1 + over)), (x0 + (e + 1 + over) * dx, y1 - dy * (1 + over)),
                   (x0 + (e + 1 + over) * dx, y1), (x0 + i * dx, y1)], fill=shades[s], color=None)


def butterfly():
    """The butterfly table: the mid years of the Carrington rotations, the 30 latitude bins of 2 degrees from -59 to
    +59, and the areas (rotations x bins) in millionths of the hemisphere."""
    rs = rows(os.path.join(LATS, "butterfly-cr.csv"))
    lats = [k for k in rs[0] if k not in ("cr", "mid_year")]
    area = np.array([[r[k] if r[k] != "" else 0.0 for k in lats] for r in rs], dtype=float)
    return np.array([r["mid_year"] for r in rs]), np.array([float(k) for k in lats]), area


# The spot 13664 on the five HMI images of section 07 (sdo-hmi/extract/spots.csv): the time in days from 2024-05-04
# 00:00 UT, and x, y on the disk in radii, x to the west and y to the north. The lab reads the latitude and the
# longitude from the central meridian by the simple formulas, with the tilt B0 of the axis taken as zero.
YEAR_DAYS = 365.25


def lab_spots() -> list[dict]:
    out = []
    for r in rows(os.path.join(SDO, "spots.csv")):
        if r["spot"] != "main":
            continue
        d, t = str(r["time_utc"]).split("T")
        hh, mm, _ = (float(v) for v in t.split(":"))
        day = float(d.split("-")[2]) - 4 + (hh + mm / 60) / 24
        lat = math.degrees(math.asin(r["y_R"]))
        lon = math.degrees(math.asin(r["x_R"] / math.cos(math.radians(lat))))
        out.append(dict(date=d, t=day, x=r["x_R"], y=r["y_R"], lat=lat, lon=lon, lon_exact=r["lon_cm_deg"],
                        lat_exact=r["lat_deg"]))
    return out
