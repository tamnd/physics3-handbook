"""A1, Chapter 4: the shared code of the figures of Light and telescopes.

Each part of the chapter keeps its helpers in its own block below.
"""

import csv
import math
import os
import re

import numpy as np

from phb.figlib import style

import _a1_01 as k1  # noqa: F401
from _a1_01 import not_to_scale, rows, star, star_r, sun  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# A1 chapter 4, sections 01-02 and index (part A)
# ---------------------------------------------------------------------------------------------- data
DATA = os.path.join(ROOT, "data", "A1")

# The flux of the Sun at 1 au, the solar constant, in W/m^2 (Kopp and Lean 2011, refs/kopp2011.yaml).
F_EARTH = 1361.0
# The nominal luminosity of the Sun, in W (IAU 2015 Resolution B3, refs/prsa2016.yaml).
L_SUN = 3.828e26
# The speed of light in m/s and the astronomical unit in m (constants.yaml).
C_LIGHT = 299792458.0
AU = 149597870700.0


def planets() -> list[dict]:
    """data/A1/planet-orbits: planet, a_au, e, perihelion_au, aphelion_au (JPL, Standish and Williams)."""
    return rows(os.path.join(DATA, "planet-orbits", "extract", "planet-orbits.csv"))


def stars() -> list[dict]:
    """data/A1/star-magnitudes: hr, bayer, name, ra_deg, dec_deg, vmag, bv, sep_arcsec (Bright Star Catalogue)."""
    return rows(os.path.join(DATA, "star-magnitudes", "extract", "star-magnitudes.csv"))


def star_named(name: str) -> dict:
    for s in stars():
        if s["name"] == name:
            return s
    raise KeyError(name)


def passbands() -> dict[str, tuple[list[float], list[float]]]:
    """data/A1/passbands: the transmission of each band against the wavelength in nm."""
    out: dict[str, tuple[list[float], list[float]]] = {}
    for r in rows(os.path.join(DATA, "passbands", "extract", "passbands.csv")):
        w, t = out.setdefault(r["band"], ([], []))
        w.append(r["wavelength_nm"])
        t.append(r["transmission"])
    return out


def bands() -> dict[str, dict]:
    """data/A1/passbands: pivot_nm, width_eff_nm, zero_point_jy and fsun_w_m2_nm of each band (SVO FPS)."""
    return {r["band"]: r for r in rows(os.path.join(DATA, "passbands", "extract", "bands.csv"))}


def horizons_magnitudes() -> dict[str, dict]:
    """data/A1/horizons-magnitudes: mag_min, date_min_ut, mag_mean, mag_max of each body over 2027."""
    return {r["body"]: r for r in rows(os.path.join(DATA, "horizons-magnitudes", "extract", "magnitudes-2027.csv"))}


# ---------------------------------------------------------------------------------------------- the laws
def flux_at(r_au: float) -> float:
    """The flux of the Sun at r_au astronomical units, in W/m^2 (eq:tel-inverse-square)."""
    return F_EARTH / r_au ** 2


def mag_diff(f1: float, f2: float) -> float:
    """m_1 - m_2 for the fluxes f1 and f2 in one band (eq:tel-magnitude-difference)."""
    return -2.5 * math.log10(f1 / f2)


def flux_ratio(dm: float) -> float:
    """F_1/F_2 for m_1 - m_2 = dm (eq:tel-flux-ratio)."""
    return 10 ** (-0.4 * dm)


def mag_sum(*mags: float) -> float:
    """The magnitude of the light of several stars together (eq:tel-sum)."""
    return -2.5 * math.log10(sum(10 ** (-0.4 * m) for m in mags))


def v_zero_flux() -> float:
    """The flux in W/m^2 of a star of V = 0: the zero point of the band as a flux per wavelength at its pivot
    wavelength (from the zero point in Jy, 1 Jy = 1e-26 W m^-2 Hz^-1), times its effective width."""
    v = bands()["V"]
    lam = v["pivot_nm"] * 1e-9
    f_lam = v["zero_point_jy"] * 1e-26 * C_LIGHT / lam ** 2 * 1e-9      # W m^-2 nm^-1
    return f_lam * v["width_eff_nm"]


# A1 chapter 4, sections 03 and 04 (part B)
#
# The Airy pattern of a round opening (@eq:tel-rayleigh), the legend of a plot and the apertures of the telescopes.
# The Bessel function J1 is the integral (1/pi) int_0^pi cos(t - x sin t) dt, done by the trapezoid rule on 801
# points, which gives it to better than 1e-9 for x < 30; the program checks the first zero, x = 3.8317.

ARCSEC = 180 / math.pi * 3600            # arcseconds in a radian
PUPIL = 7.0e-3                           # m, the pupil of the dark-adapted eye taken in the text
APERTURES = (("eye", 7.0e-3), ("10x50", 0.050), ("20 cm", 0.20), ("Hubble", 2.4), ("JWST", 6.5),
             ("Keck", 10.0), ("ELT", 39.0))
_T = np.linspace(0.0, math.pi, 801)


def j1(x):
    """The Bessel function J1 of an array or a number."""
    x = np.asarray(x, float)
    y = np.cos(_T[None, :] - x.reshape(-1, 1) * np.sin(_T)[None, :])
    return (np.trapezoid(y, _T, axis=1) / math.pi).reshape(x.shape)


def airy(x):
    """The intensity of the Airy pattern over its peak, [2 J1(x)/x]^2, with x = pi D sin(theta)/lambda."""
    x = np.abs(np.asarray(x, float))
    safe = np.where(x < 1e-9, 1.0, x)
    return np.where(x < 1e-9, 1.0, (2 * j1(safe) / safe) ** 2)


def first_zero() -> float:
    """The first zero of J1 by bisection between 3 and 4.5."""
    a, b = 3.0, 4.5
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if j1(a) * j1(m) > 0 else (a, m)
    return (a + b) / 2


X1 = first_zero()
assert abs(X1 - 3.831706) < 1e-6 and round(X1 / math.pi, 4) == 1.2197


def gain(d1: float, d2: float) -> float:
    """The gain in magnitudes of an aperture d1 over an aperture d2, 5 log10(d1/d2) (@eq:tel-gain)."""
    return 5 * math.log10(d1 / d2)


def legend(c, p, items, step: float, length: float):
    """A legend at p: one row per (name, colour, dash, width), going down by step, with a sample line."""
    x, y = p
    for j, (name, col, dash, w) in enumerate(items):
        yy = y - j * step
        c.path([(x, yy), (x + length, yy)], color=col, width=w, dash=dash)
        c.text((x + 1.15 * length, yy), name, pos="right", gap=0)


# A1 chapter 4, section 05 (part C) ------------------------------------------------------------------------------
# The air as a screen for X-rays and gamma rays (fig:tel-xray-depth, fig:tel-exr-balloon), and the telescopes of
# fig:tel-telescopes-spectrum and fig:tel-orbits.
#
# AIR: the U.S. Standard Atmosphere, 1976 (ussa1976), every kilometre from 0 to 86 km, from data/F3/ussa1976.
# XRAY: the mass attenuation coefficient of dry air near sea level, mu/rho with coherent scattering, from the NIST
# table of Hubbell and Seltzer (hubbell2004, Table 4), in data/A1/nist-xray-air; cm^2/g against the photon energy in
# keV, and 1 cm^2/g = 0.1 m^2/kg. The column of air above a height is p/g (eq:tel-air-column), and half of the
# photons that come straight down get through the column ln 2 / kappa (eq:tel-attenuation).

AIR = os.path.join(ROOT, "data", "F3", "ussa1976", "extract", "atmosphere.csv")
XRAY = os.path.join(ROOT, "data", "A1", "nist-xray-air", "extract", "air.csv")
G = 9.81                     # m/s^2, \const{g} of the book
P0 = 101325.0                # Pa, \const{atm}
HC_KEV_NM = 1.2398419843     # hc in keV nm: the wavelength in nm of a photon of 1 keV
EVEREST, AIRLINER, BALLOON = 8.85, 11.0, 40.0   # km: the heights that the figures mark


def kappa_table() -> dict[float, float]:
    """mu/rho of dry air in cm^2/g against the energy in keV, from the NIST table. The two rows at the K edge of
    argon (3.2029 keV) are left out, so each energy has one value."""
    out = {}
    with open(XRAY, newline="") as fh:
        rows = list(csv.DictReader(ln for ln in fh if not ln.startswith("#")))
    for r in rows:
        e = float(r["E_keV"])
        if e != 3.2029:
            out[e] = float(r["mu_rho_cm2_g"])
    return out


KAPPA = kappa_table()
assert len(KAPPA) == 36 and KAPPA[10] == 5.120 and KAPPA[30] == 0.3538 and KAPPA[20000] == 0.01705


def air() -> tuple[list[float], list[float]]:
    """The heights (km) and the pressures (Pa) of the U.S. Standard Atmosphere, 1976, from 0 to 86 km."""
    with open(AIR, newline="") as fh:
        rows = list(csv.DictReader(fh))
    return [float(r["z_km"]) for r in rows], [float(r["p_Pa"]) for r in rows]


def height_of_pressure(p: float) -> float | None:
    """The height (km) at which the pressure is p, by straight lines in ln p between the kilometres of the table;
    None above the table (p below its 0.37 Pa at 86 km)."""
    z, ps = air()
    if p > ps[0] or p < ps[-1]:
        return None
    for i in range(len(z) - 1):
        if ps[i] >= p >= ps[i + 1]:
            t = (math.log(p) - math.log(ps[i])) / (math.log(ps[i + 1]) - math.log(ps[i]))
            return z[i] + t * (z[i + 1] - z[i])
    return None


def pressure_at(h: float) -> float:
    """The pressure (Pa) at the height h (km), by straight lines in ln p between the kilometres of the table."""
    z, ps = air()
    i = min(int(h), len(z) - 2)
    t = (h - z[i]) / (z[i + 1] - z[i])
    return math.exp(math.log(ps[i]) + t * (math.log(ps[i + 1]) - math.log(ps[i])))


def column(h: float) -> float:
    """The mass of air above one square metre at the height h (km), in kg/m^2: p/g (eq:tel-air-column)."""
    return pressure_at(h) / G


def half_height(e_kev: float) -> float | None:
    """The height (km) above which the air stops half of the photons of energy e_kev that come straight down."""
    sigma = math.log(2) / (KAPPA[e_kev] / 10)           # kg/m^2
    return height_of_pressure(sigma * G)


def transmitted(e_kev: float, h: float, airmass: float = 1.0) -> float:
    """The fraction of the photons of energy e_kev that reach the height h (km) through `airmass` columns."""
    return math.exp(-KAPPA[e_kev] / 10 * column(h) * airmass)


# The checks of the numbers that the text of section 05 prints.
assert round(P0 / G) == 10329
assert round(column(40.0), 1) == 29.3 and round(column(30.0)) == 122
assert round(half_height(10), 1) == 63.6 and round(half_height(30)) == 43 and round(half_height(100)) == 37
assert round(transmitted(30, 40.0), 2) == 0.36 and round(transmitted(100, 40.0), 2) == 0.64
assert round(transmitted(30, 40.0, 2.0), 2) == 0.13

# The telescopes on one axis of wavelength. Each row: name, band in metres (short, long), aperture, year of first
# light or launch, place, and the reference. Photon energies E become wavelengths hc/E.
KEV_M = HC_KEV_NM * 1e-9          # the wavelength in m of a photon of 1 keV
SPACE = [
    ("Fermi LAT", (KEV_M / 3e8, KEV_M / 2e4), "", 2008, "565 km", "atwood2009"),
    ("Chandra", (0.12e-9, 15e-9), "", 1999, "to 140 000 km", "weisskopf2002"),
    ("Hubble", (115e-9, 2500e-9), "2.4 m", 1990, "483 km", "nasahubble2026"),
    ("JWST", (0.6e-6, 28e-6), "6.5 m", 2021, "L2", "gardner2023"),
    ("Herschel", (55e-6, 671e-6), "3.5 m", 2009, "L2", "pilbratt2010"),
]
GROUND = [
    ("Rubin", (320e-9, 1050e-9), "8.4 m", 2025, "Cerro Pachón", "noirlab2025"),
    ("ALMA", (0.3e-3, 10e-3), "66 dishes", 2013, "Chajnantor, 5000 m", "eso2013"),
    ("FAST", (3e8 / 3e9, 3e8 / 70e6), "500 m", 2016, "Guizhou", "nan2011"),
]
assert round(KEV_M / 2e4 * 1e14, 1) == 6.2 and round(KEV_M / 3e8 * 1e18, 1) == 4.1
# end of part C ---------------------------------------------------------------------------------------------------


# ---------------------------------------------------------------------------------------------------------------------
# A1 chapter 4, lab (part D): the lab "how dark is your sky?" (06-tel-dark-sky-lab)
#
# The stars are those of the Bright Star Catalogue to V = 6.5 in the fields of the lab (data/A1/bright-stars,
# extract/lab-fields.csv, J2000). The air: the airmass of a plane-parallel atmosphere, 1/cos z, and the extinction in
# V of Green (1992) at sea level. The dusk: the illuminance on the ground from the Sun in clear weather against the
# altitude of the Sun, from the table of Schlyter (2023), plus the light of the stars and of the airglow. The reports:
# Globe at Night 2025 (data/A1/globe-at-night, CC BY 4.0). The land: Natural Earth 1:110m, as in a1-02-eclipse-paths.
# ---------------------------------------------------------------------------------------------------------------------
LAB_FIELDS = os.path.join(ROOT, "data", "A1", "bright-stars", "extract", "lab-fields.csv")
GAN = os.path.join(ROOT, "data", "A1", "globe-at-night", "extract", "gan2025.csv")
ECLIPSE_PATHS = os.path.join(HERE, "a1-02-eclipse-paths.py")

# The extinction in V per airmass at sea level, Green (1992): Rayleigh 0.1451, aerosols 0.120 (A0 = 0.05), ozone 0.016.
K_RAYLEIGH, K_AEROSOL, K_OZONE = 0.1451, 0.120, 0.016
K_SEA = K_RAYLEIGH + K_AEROSOL + K_OZONE        # 0.2811, about 0.28
BLEND = 1.0 / 60                                  # two stars closer than 1 arcminute look like one, in degrees

# The corners of the field of Orion, in order around it: Betelgeuse, Bellatrix, Rigel and Saiph (HR numbers).
ORION_CORNERS = ("2061", "1790", "1713", "2004")
ORION_CENTRE = (83.8, -0.5)                       # the centre of the map, near the belt (right ascension, dec)

# The seven stars of the Little Dipper and the five of Crux, by HR number, brightest first.
DIPPER = (("Polaris", "424"), ("Kochab", "5563"), ("Pherkad", "5735"), ("Eps UMi", "6322"), ("Zet UMi", "5903"),
          ("Del UMi", "6789"), ("Eta UMi", "6116"))
CRUX = (("Acrux", "4730"), ("Mimosa", "4853"), ("Gacrux", "4763"), ("Del Cru", "4656"), ("Eps Cru", "4700"))

# The illuminance on level ground from the Sun in clear weather (lx) against the altitude of the centre of the Sun
# (degrees): the table of Schlyter (2023), https://stjarnhimlen.se/comp/radfaq.html, from +5 to -18 degrees.
TWILIGHT = [
    (5.0, 4540), (4.5, 4010), (4.0, 3550), (3.5, 3110), (3.0, 2690), (2.5, 2290), (2.0, 1920), (1.5, 1580),
    (1.0, 1270), (0.5, 994), (0.0, 759), (-0.5, 562), (-1.0, 405), (-1.5, 281), (-2.0, 189), (-2.5, 124),
    (-3.0, 79.1), (-3.5, 49.2), (-4.0, 29.9), (-4.5, 17.8), (-5.0, 10.4), (-5.5, 5.99), (-6.0, 3.41), (-6.5, 1.93),
    (-7.0, 1.09), (-7.5, 0.613), (-8.0, 0.348), (-8.5, 0.200), (-9.0, 0.116), (-9.5, 0.0692), (-10.0, 0.0421),
    (-10.5, 0.0264), (-11.0, 0.0171), (-11.5, 0.0115), (-12.0, 0.00806), (-12.5, 0.00597), (-13.0, 0.00456),
    (-13.5, 0.00360), (-14.0, 0.00292), (-14.5, 0.00241), (-15.0, 0.00202), (-15.5, 0.00171), (-16.0, 0.00144),
    (-16.5, 0.00121), (-17.0, 0.00100), (-17.5, 0.000815), (-18.0, 0.000645),
]
NIGHT_LUX = 2e-3          # the light of all the stars and the airglow on a moonless night, Schlyter (2023)
STAR6_LUX = 1.0e-8        # a star of magnitude 6, Schlyter (2023)
PHONE_STEP = 1.0          # the model phone reads in steps of 1 lx, so it reads 0 below 0.5 lx
PHONE_NOISE = 0.05        # and each reading has a random error of 5 percent


def airmass(alt: float) -> float:
    """The airmass X = 1/cos z = 1/sin(alt) of a plane-parallel atmosphere, at the altitude alt in degrees."""
    return 1.0 / math.sin(math.radians(alt))


def airmass_rozenberg(alt: float) -> float:
    """The airmass of Rozenberg (1966) that Green (1992) uses: 1/(cos z + 0.025 exp(-11 cos z)); 40 at the horizon."""
    cz = math.sin(math.radians(alt))
    return 1.0 / (cz + 0.025 * math.exp(-11.0 * cz))


def dimming(alt: float, k: float = K_SEA) -> float:
    """How much fainter a star looks at the altitude alt than at the zenith, k (X - 1) magnitudes."""
    return k * (airmass(alt) - 1.0)


def lab_rows() -> list[dict]:
    """The rows of extract/lab-fields.csv, with the numbers as floats."""
    with open(LAB_FIELDS, encoding="utf-8") as f:
        rows = list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
    for r in rows:
        r["ra"], r["dec"], r["vmag"] = float(r["ra_deg"]), float(r["dec_deg"]), float(r["vmag"])
    return rows


def unit(ra: float, dec: float) -> np.ndarray:
    r, d = math.radians(ra), math.radians(dec)
    return np.array([math.cos(d) * math.cos(r), math.cos(d) * math.sin(r), math.sin(d)])


def blend(stars: list[dict]) -> list[dict]:
    """The stars as the eye sees them: a star within BLEND of a brighter one joins it, with the magnitude of the
    light of the two together, at the place of the brighter."""
    out = []
    for s in sorted(stars, key=lambda s: s["vmag"]):
        u = unit(s["ra"], s["dec"])
        for t in out:
            if math.degrees(math.acos(min(1.0, float(u @ unit(t["ra"], t["dec"]))))) < BLEND:
                t["vmag"] = -2.5 * math.log10(10 ** (-0.4 * t["vmag"]) + 10 ** (-0.4 * s["vmag"]))
                t["parts"] += 1
                break
        else:
            out.append(dict(s, parts=1))
    return sorted(out, key=lambda s: s["vmag"])


def tangent(ra: float, dec: float, ra0: float, dec0: float) -> tuple[float, float]:
    """The gnomonic projection of (ra, dec) about (ra0, dec0), in degrees, with east (larger ra) on the left."""
    r, d, r0, d0 = (math.radians(v) for v in (ra, dec, ra0, dec0))
    c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(r - r0)
    x = math.cos(d) * math.sin(r - r0) / c
    y = (math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(r - r0)) / c
    return -math.degrees(x), math.degrees(y)


def inside(p, poly) -> bool:
    """Whether the point p is inside the polygon poly (a list of points), by the even-odd rule."""
    x, y = p
    ins = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            ins = not ins
    return ins


def orion() -> tuple[list[dict], list, list[dict]]:
    """The field of Orion: all its stars as the eye sees them (blended), the corners of the box in the projection
    about ORION_CENTRE, and the stars inside the box (the four corner stars left out), faintest last."""
    stars = blend([r for r in lab_rows() if r["field"] == "orion"])
    for s in stars:
        s["xy"] = tangent(s["ra"], s["dec"], *ORION_CENTRE)
    by = {s["hr"]: s for s in stars}
    box = [by[h]["xy"] for h in ORION_CORNERS]
    ins = [s for s in stars if s["hr"] not in ORION_CORNERS and inside(s["xy"], box)]
    return stars, box, ins


def count(ins: list[dict], m: float) -> int:
    """The number of stars of the box of magnitude m or brighter."""
    return sum(s["vmag"] <= m + 1e-9 for s in ins)


COUNT_STEPS = (2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5)    # the magnitudes of the count table of the lab


def count_table(ins: list[dict]) -> list[tuple[float, int]]:
    """The count table of the lab: the number of stars of the box to each magnitude of COUNT_STEPS."""
    return [(m, count(ins, m)) for m in COUNT_STEPS]


def limit_from_table(table: list[tuple[float, int]], n: int) -> float:
    """The limiting magnitude that a count of n stars gives, read from the count table by a straight line between
    its rows, as a reader does. A count at or above the last row gives the last magnitude: the faintest stars of the
    catalogue."""
    if n >= table[-1][1]:
        return table[-1][0]
    if n <= table[0][1]:
        return table[0][0]
    for (m1, n1), (m2, n2) in zip(table, table[1:]):
        if n1 <= n <= n2 and n2 > n1:
            return m1 + (m2 - m1) * (n - n1) / (n2 - n1)
    raise ValueError(n)


def ladder(names) -> list[tuple[str, float]]:
    """The stars of a figure (DIPPER or CRUX) with their V magnitudes, as the eye sees them (blended)."""
    rows = lab_rows()
    by = {r["hr"]: r for r in rows}
    out = []
    for name, hr in names:
        s = by[hr]
        near = [r for r in rows if r["hr"] != hr and math.degrees(math.acos(min(1.0, float(
            unit(s["ra"], s["dec"]) @ unit(r["ra"], r["dec"]))))) < BLEND]
        v = -2.5 * math.log10(sum(10 ** (-0.4 * r["vmag"]) for r in [s] + near))
        out.append((name, v))
    return out


def twilight_lux(alt: float) -> float:
    """The illuminance from the Sun (lx) at the altitude alt of the Sun, interpolated in log10 of the table."""
    hs = [a for a, _ in TWILIGHT]
    if alt >= hs[0]:
        return TWILIGHT[0][1]
    if alt <= hs[-1]:
        return TWILIGHT[-1][1]
    for (a1, e1), (a2, e2) in zip(TWILIGHT, TWILIGHT[1:]):
        if a2 <= alt <= a1:
            f = (alt - a1) / (a2 - a1)
            return 10 ** (math.log10(e1) + f * (math.log10(e2) - math.log10(e1)))
    raise ValueError(alt)


def sky_lux(alt: float) -> float:
    """The model illuminance of the dusk: the Sun of the table plus the stars and the airglow."""
    return twilight_lux(alt) + NIGHT_LUX


def phone(e: float, rng) -> float:
    """The reading of the model phone for the illuminance e: a random error of PHONE_NOISE, in steps of PHONE_STEP."""
    return PHONE_STEP * round(e * (1 + PHONE_NOISE * rng.normal()) / PHONE_STEP)


def gan_clear() -> list[dict]:
    """The reports of Globe at Night 2025 under a clear sky with a chart of 1 to 7, and a place between 60 S and
    75 N (a few reports give the poles), with the numbers as numbers."""
    with open(GAN, encoding="utf-8") as f:
        rows = list(csv.DictReader(ln for ln in f if not ln.startswith("#")))
    out = []
    for r in rows:
        if r["cloud"] == "clear" and r["limiting_mag"] != "0" and -60 <= float(r["lat"]) <= 75:
            r["lat"], r["lon"], r["lm"] = float(r["lat"]), float(r["lon"]), int(r["limiting_mag"])
            out.append(r)
    return out


def land() -> list[np.ndarray]:
    """The land polygons of Natural Earth 1:110m (public domain), read from the LAND text of a1-02-eclipse-paths:
    each an array n x 2 of (longitude, latitude) in degrees."""
    text = re.search(r'LAND = """(.*?)"""', open(ECLIPSE_PATHS, encoding="utf-8").read(), re.S).group(1)
    return [np.array([[int(v) / 10 for v in p.split(",")] for p in poly.split()]) for poly in text.split(";")]
