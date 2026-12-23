"""A1, Chapter 8: the shared code of the figures of The Hertzsprung-Russell diagram.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os
import re

import numpy as np

from _a1_01 import rows  # noqa: F401
from _a1_05 import blackbody_colour, planck  # noqa: F401
from _a1_06 import M_V_SUN, absolute, bar, hip_named, hipparcos, kind, modulus, nearby  # noqa: F401


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# A1 chapter 8, sections 01 to 03 (part A)
# ---------------------------------------------------------------------------------------------- constants
SIGMA = 5.670374419e-8       # W/(m^2 K^4)
L_SUN = 3.828e26             # W, the nominal luminosity (IAU 2015 B3)
R_SUN = 6.957e8              # m, the nominal radius
T_SUN = 5772.0               # K, the nominal effective temperature
R_EARTH = 6.371e6            # m, the mean radius of the Earth
AU = 149597870700.0          # m
L_ZERO = 3.0128e28           # W, the luminosity of M_bol = 0 (IAU 2015 B2, mamajek2015)
M_BOL_SUN = 4.74             # the nominal Sun on the same scale (mamajek2015)
BC_SUN = M_BOL_SUN - M_V_SUN  # -0.07 with M_V = 4.81 of ex:dst-sun-absolute


def radius(lum: float, t: float) -> float:
    """R / R_sun from L / L_sun and T (K): L = 4 pi R^2 sigma T^4, so R / R_sun = sqrt(L) (T_sun / T)^2."""
    return math.sqrt(lum) * (T_SUN / t) ** 2


def lum_of_r(r: float, t: float) -> float:
    """L / L_sun of a star of radius r R_sun at the temperature t (K)."""
    return r * r * (t / T_SUN) ** 4


def lum_of_mbol(m_bol: float) -> float:
    """L / L_sun from the absolute bolometric magnitude, L = L_0 10^(-0.4 M_bol) with L_0 = 3.0128e28 W."""
    return L_ZERO * 10 ** (-0.4 * m_bol) / L_SUN


# ---------------------------------------------------------------------------------------------- the main sequence
# The mean dwarfs of Pecaut and Mamajek (2013), from the table of E. Mamajek "A Modern Mean Dwarf Stellar Color and
# Effective Temperature Sequence", version 2022.04.16
# (http://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt). Columns: spectral type, T_eff (K),
# BC_V, log10 L/L_sun, R/R_sun, M_V, B-V, BP-RP, M_G. A selection of the rows, copied by hand.
DWARFS = [
    ("O3V", 44900, -4.01, 5.82, 13.43, -5.80, -0.330, None, None),
    ("O5V", 41400, -3.76, 5.54, 11.45, -5.35, -0.323, None, None),
    ("O7V", 37100, -3.41, 5.18, 9.42, -4.80, -0.318, None, None),
    ("O9V", 33300, -3.11, 4.82, 7.72, -4.20, -0.312, None, None),
    ("B0V", 31400, -2.99, 4.65, 7.16, -3.90, -0.301, None, None),
    ("B1V", 26000, -2.58, 4.13, 5.71, -3.00, -0.278, None, None),
    ("B2V", 20600, -2.03, 3.43, 4.06, -1.80, -0.215, None, None),
    ("B3V", 17000, -1.54, 2.99, 3.61, -1.20, -0.178, None, -1.19),
    ("B5V", 15700, -1.34, 2.77, 3.36, -0.85, -0.156, None, -0.84),
    ("B8V", 12300, -0.73, 2.19, 2.86, 0.00, -0.109, None, None),
    ("B9V", 10700, -0.42, 1.86, 2.49, 0.50, -0.070, -0.120, 0.515),
    ("A0V", 9700, -0.21, 1.58, 2.193, 0.99, 0.000, -0.037, 1.00),
    ("A2V", 8800, -0.07, 1.38, 2.117, 1.35, 0.070, 0.068, 1.345),
    ("A5V", 8100, 0.00, 1.09, 1.785, 2.01, 0.160, 0.194, 1.98),
    ("A7V", 7760, 0.01, 1.00, 1.750, 2.23, 0.210, 0.263, 2.19),
    ("F0V", 7220, 0.01, 0.86, 1.728, 2.57, 0.295, 0.377, 2.51),
    ("F2V", 6820, -0.005, 0.71, 1.622, 2.97, 0.370, 0.490, 2.89),
    ("F5V", 6550, -0.02, 0.56, 1.473, 3.37, 0.440, 0.587, 3.26),
    ("F8V", 6180, -0.04, 0.29, 1.221, 4.05, 0.530, 0.694, 3.90),
    ("G0V", 5930, -0.065, 0.13, 1.100, 4.48, 0.595, 0.784, 4.325),
    ("G2V", 5770, -0.085, 0.01, 1.012, 4.80, 0.650, 0.823, 4.635),
    ("G5V", 5660, -0.105, -0.05, 0.977, 4.98, 0.680, 0.850, 4.801),
    ("G8V", 5480, -0.14, -0.17, 0.914, 5.30, 0.730, 0.900, 5.098),
    ("K0V", 5270, -0.195, -0.34, 0.813, 5.78, 0.816, 0.983, 5.553),
    ("K2V", 5100, -0.26, -0.43, 0.783, 6.07, 0.884, 1.10, 5.83),
    ("K3V", 4830, -0.375, -0.55, 0.755, 6.50, 0.990, 1.21, 6.20),
    ("K5V", 4440, -0.63, -0.76, 0.701, 7.28, 1.150, 1.43, 6.83),
    ("K7V", 4100, -0.93, -1.00, 0.630, 8.16, 1.340, 1.70, 7.57),
    ("M0V", 3850, -1.15, -1.16, 0.588, 8.80, 1.420, 1.84, 8.16),
    ("M1V", 3660, -1.42, -1.39, 0.501, 9.64, 1.485, 2.09, 8.82),
    ("M2V", 3560, -1.62, -1.54, 0.446, 10.21, 1.505, 2.23, 9.29),
    ("M3V", 3430, -1.93, -1.79, 0.361, 11.15, 1.53, 2.50, 10.05),
    ("M4V", 3210, -2.51, -2.14, 0.274, 12.61, 1.65, 2.94, 11.21),
    ("M5V", 3060, -3.11, -2.52, 0.196, 14.15, 1.83, 3.35, 12.45),
    ("M6V", 2810, -4.13, -2.98, 0.137, 16.32, 2.01, 4.16, 14.26),
    ("M7V", 2680, -4.99, -3.19, 0.120, 17.70, 2.12, 4.65, 14.72),
    ("M8V", 2570, -5.65, -3.28, 0.114, 18.60, 2.15, 4.86, 15.20),
]
COLS = ("spt", "teff", "bcv", "logl", "r", "mv", "bv", "bprp", "mg")


def dwarfs() -> list[dict]:
    return [dict(zip(COLS, r)) for r in DWARFS]


def dwarf(spt: str) -> dict:
    for r in dwarfs():
        if r["spt"] == spt:
            return r
    raise KeyError(spt)


def ballesteros(bv: float) -> float:
    """T (K) from B-V by eq. 14 of Ballesteros (2012), a black body with a fitted shift of the bands:
    T = 4600 K (1 / (0.92 (B-V) + 1.7) + 1 / (0.92 (B-V) + 0.62))."""
    return 4600.0 * (1 / (0.92 * bv + 1.7) + 1 / (0.92 * bv + 0.62))


# ---------------------------------------------------------------------------------------------- five stars
# The stars the text uses, with the source of each number.
# Sirius A and B: Bond et al. (2017), sections 8 and 9: T, R, L with their errors.
# Betelgeuse: T 3650 K and A_V 0.62 mag (Levesque et al. 2005, table 4), BC_V -1.57 at M2 (their table 5), V 0.50
# (Bright Star Catalogue, hoffleit1991, a variable star), distance 168 pc (Joyce et al. 2020); R 764 R_sun is the
# radius of Joyce et al. (2020) from its angular diameter, for the comparison of ex:hrd-betelgeuse.
# Rigel: Przybilla et al. (2006), table 3: T 12000 K, log L 5.34, R 109 R_sun, M_V -7.84, BC -0.78, d 360 pc.
SIRIUS_A = dict(teff=9845.0, r=1.7144, lum=24.74)
SIRIUS_B = dict(teff=25369.0, r=0.008098, lum=0.02448)
BETELGEUSE = dict(teff=3650.0, v=0.50, a_v=0.62, bc=-1.57, d_pc=168.1, r_joyce=764.0)
RIGEL = dict(teff=12000.0, logl=5.34, r=109.0, mv=-7.84, bc=-0.78, d_pc=360.0)


def betelgeuse() -> dict:
    """The chain of ex:hrd-betelgeuse: M_V, M_bol, L / L_sun and R / R_sun."""
    b = BETELGEUSE
    mv = b["v"] - b["a_v"] - modulus(b["d_pc"])
    mbol = mv + b["bc"]
    lum = lum_of_mbol(mbol)
    return dict(mv=mv, mbol=mbol, lum=lum, r=radius(lum, b["teff"]))


# ---------------------------------------------------------------------------------------------- colours of black bodies
PASS = os.path.join(ROOT, "data", "A1", "passbands", "extract")
H, C, K_B = 6.62607015e-34, 299792458.0, 1.380649e-23


def passband(name: str) -> tuple[np.ndarray, np.ndarray]:
    """The Bessell (1990) passband of a band (U, B, V, R, I) or the Gaia G band: wavelength (nm), transmission."""
    w, s = [], []
    for r in rows(os.path.join(PASS, "passbands.csv")):
        if r["band"] == name:
            w.append(r["wavelength_nm"])
            s.append(r["transmission"])
    return np.array(w), np.array(s)


def band_info(name: str) -> dict:
    for r in rows(os.path.join(PASS, "bands.csv")):
        if r["band"] == name:
            return r
    raise KeyError(name)


def f_nu(name: str, t: float) -> float:
    """The mean F_nu of a black body at t through a band, from the photon-weighted mean F_lambda and the pivot
    wavelength, F_nu = <F_lambda> lambda_p^2 / c (any common factor drops out of a colour)."""
    w, s = passband(name)
    lam = np.linspace(w.min(), w.max(), 1500)
    tr = np.interp(lam, w, s)
    fl = np.array([planck(x * 1e-9, t) for x in lam])
    mean = np.trapezoid(fl * tr * lam, lam) / np.trapezoid(tr * lam, lam)
    piv = band_info(name)["pivot_nm"] * 1e-9
    return mean * piv * piv / C


def bb_colour(b1: str, b2: str, t: float) -> float:
    """The colour b1 - b2 of a black body at t (K) in the Vega system: -2.5 log10 of the ratio of F_nu, plus the
    ratio of the zero points (Jy) of the two bands."""
    z1, z2 = band_info(b1)["zero_point_jy"], band_info(b2)["zero_point_jy"]
    return -2.5 * math.log10(f_nu(b1, t) / f_nu(b2, t)) + 2.5 * math.log10(z1 / z2)


# ---------------------------------------------------------------------------------------------- the Gaia 100 pc data
GAIA = os.path.join(ROOT, "data", "A1", "gaia-dr3-100pc", "extract")


def hess() -> list[tuple[float, float, int]]:
    """The cells of hess-100pc.csv: the lower edges of BP-RP (0.025 mag) and M_G (0.05 mag), and the count."""
    return [(r["bp_rp_lo"], r["mg_lo"], int(r["n"])) for r in rows(os.path.join(GAIA, "hess-100pc.csv"))]


def hess_grid(dx: float, dy: float, xr: tuple[float, float], yr: tuple[float, float]) -> np.ndarray:
    """The counts summed into cells dx by dy over the ranges xr of BP-RP and yr of M_G (yr from bright to faint);
    row 0 is the brightest row."""
    nx = int(round((xr[1] - xr[0]) / dx))
    ny = int(round((yr[1] - yr[0]) / dy))
    g = np.zeros((ny, nx), dtype=int)
    for x, y, n in hess():
        i = int(math.floor((x + 1e-9 - xr[0]) / dx))
        j = int(math.floor((y + 1e-9 - yr[0]) / dy))
        if 0 <= i < nx and 0 <= j < ny:
            g[j, i] += n
    return g


def sample() -> list[dict]:
    """The random 2.2 percent of the sources with parallax > 10 mas, with M_G added where G is known."""
    out = []
    for r in rows(os.path.join(GAIA, "sample-100pc.csv")):
        if r["phot_g_mean_mag"] != "":
            r["mg"] = r["phot_g_mean_mag"] + 5 * math.log10(r["parallax"]) - 10
        out.append(r)
    return out


def counts() -> list[dict]:
    return rows(os.path.join(GAIA, "counts-100pc.csv"))


# ---------------------------------------------------------------------------------------------- lines and temperature
# A model of the strength of a line: the fraction of the atoms of an element that sit in the lower level of the line,
# by the Saha equation for the stages of ionization and the Boltzmann factor for the level. The electron pressure is
# held at 20 Pa at every temperature, and the partition functions are those of the ground states (H I 2, H II 1,
# He I 1, He II 2, Ca I 1, Ca II 2): a sketch of the trend, not a model atmosphere.
EV = 1.602176634e-19
M_E = 9.1093837015e-31
P_E = 20.0                   # Pa
# name, ionization energies of the stages (eV), partition functions of the stages, the stage of the line (0 neutral),
# the energy of the lower level above the ground of that stage (eV), its statistical weight, and the line (nm)
LINES = {
    "H": ([13.598], [2, 1], 0, 10.199, 8, 656.3),
    "He I": ([24.587, 54.418], [1, 2, 1], 0, 20.964, 9, 447.1),
    "He II": ([24.587, 54.418], [1, 2, 1], 1, 48.372, 18, 468.6),
    "Ca II": ([6.113, 11.872], [1, 2, 1], 1, 0.0, 2, 393.4),
    "Ca I": ([6.113, 11.872], [1, 2, 1], 0, 0.0, 1, 422.7),
}


def stages(t: float, chis, us, pe: float = P_E) -> np.ndarray:
    """The fractions of the atoms in each stage of ionization at t (K), by the Saha equation."""
    ne = pe / (K_B * t)
    q = (2 * math.pi * M_E * K_B * t / H ** 2) ** 1.5
    r = [1.0]
    for j, chi in enumerate(chis):
        r.append(r[-1] * 2 * us[j + 1] / (us[j] * ne) * q * math.exp(-chi * EV / (K_B * t)))
    r = np.array(r)
    return r / r.sum()


def level_fraction(name: str, t: float, pe: float = P_E) -> float:
    chis, us, st, e, g, _ = LINES[name]
    return stages(t, chis, us, pe)[st] * g * math.exp(-e * EV / (K_B * t)) / us[st]


# The lines of each kind drawn in the sketches of spectra (nm): the Balmer lines, He I (in data/A1/nist-lines), He II,
# the K and H lines of Ca II and the resonance line of Ca I.
DRAWN = {"H": (656.3, 486.1, 434.0, 410.2), "He I": (447.1, 402.6, 587.6), "He II": (468.6,),
         "Ca II": (393.4, 396.8), "Ca I": (422.7,)}
_PEAK = {n: max(level_fraction(n, 2500.0 + 100 * k) for k in range(476)) for n in DRAWN}


def strength(name: str, t: float) -> float:
    """The strength of the lines of a kind at t (K): the fraction in the lower level over its peak from 2500 to
    50 000 K."""
    return level_fraction(name, t) / _PEAK[name]


DECADES = 4.0                # the darkness of a drawn line spans four powers of ten of the fraction


def darkness(name: str, t: float) -> float:
    """The darkness of a drawn line from 0 to 1: 1 + log10(strength) / 4, so 1 at the peak, 0.5 at a hundredth of
    it and 0 at a ten-thousandth. A sketch of a line that saturates, not a model of its equivalent width."""
    s = strength(name, t)
    return 0.0 if s <= 0.0 else max(0.0, 1.0 + math.log10(s) / DECADES)


def spectrum_lines(c, f, y0: float, y1: float, t: float, floor: float = 0.15):
    """The lines of DRAWN over a colour strip from y0 to y1 at the temperature t: ink strokes, wider for a darker
    line; a line with a darkness below floor is left out."""
    for name, waves in DRAWN.items():
        d = darkness(name, t)
        if d > floor:
            for w in waves:
                c.segment(f(w, y0), f(w, y1), color="ink", width=0.3 + 1.3 * d)


# The temperature ranges of the classes in Fraknoi et al. (2022), table 17.2 (K).
CLASSES = [("O", 30000, 50000), ("B", 10000, 30000), ("A", 7500, 10000), ("F", 6000, 7500), ("G", 5200, 6000),
           ("K", 3700, 5200), ("M", 2400, 3700)]


# ---------------------------------------------------------------------------------------------- spectral types
ORDER = "OBAFGKM"
_SPT = re.compile(r"^([OBAFGKM])(\d+(?:\.\d+)?)?(?:-\d+(?:\.\d+)?)?\s*(Iab|Ia|Ib|III|II|IV|V|I)?")


def spectral(s: str) -> tuple[str, float | None, str | None] | None:
    """The class letter, the subclass (None if missing) and the luminosity class (None if missing) of a spectral
    type such as B8Ia, K2IIIp, A7IV-V (read as IV), M5.5 or K2-3 (read as K2); None for a type that is not O to M."""
    m = _SPT.match(str(s).strip())
    if not m:
        return None
    sub = float(m.group(2)) if m.group(2) else None
    return m.group(1), sub, m.group(3)


def class_x(letter: str, sub: float) -> float:
    """The place of a spectral type on a class axis: 0 for O0, 10 for B0, ..., 60 for M0."""
    return 10 * ORDER.index(letter) + sub


def lum_group(lc: str | None) -> str | None:
    """The group of a luminosity class: I (Ia, Iab, Ib, I), II, III, IV or V."""
    if lc is None:
        return None
    return "I" if lc.startswith("I") and lc not in ("II", "III", "IV") else lc


# ==================================================================================================== part B
# Sections 04 to 06: binaries, the mass-luminosity relation, lifetimes and clusters.

# ---------------------------------------------------------------------------------------------- the orbit of Sirius B
# The elements of the relative orbit of Sirius B around Sirius A, Bond et al. (2017), table 4: the period (yr), the
# semi-major axis (arcsec), the inclination, the node and the argument of periastron (degrees), the time of periastron
# (yr) and the eccentricity. The parallax (arcsec) gives a = 19.78 au (ex:hrd-sirius-mass), and the semi-major axis of
# the absolute orbit of Sirius A, 2.4761 arcsec, gives the share of Sirius B in the total mass, 0.3303.
SIRIUS_ORBIT = dict(p=50.1284, a=7.4957, i=136.336, node=45.400, t0=1994.5715, e=0.59142, omega=149.161)
SIRIUS_PLX = 0.3789
SIRIUS_A_ORBIT = 2.4761
SHARE_B = SIRIUS_A_ORBIT / SIRIUS_ORBIT["a"]


def kepler(m: float, e: float) -> float:
    """The eccentric anomaly E of the mean anomaly m (radians): E - e sin E = m, by Newton's method."""
    ea = m if e < 0.8 else math.pi
    for _ in range(50):
        ea -= (ea - e * math.sin(ea) - m) / (1 - e * math.cos(ea))
    return ea


def sirius_b(year: float) -> tuple[float, float]:
    """The offset of Sirius B from Sirius A on the sky (arcsec), north and east, at the date `year`."""
    o = SIRIUS_ORBIT
    m = 2 * math.pi * (year - o["t0"]) / o["p"]
    ea = kepler(math.remainder(m, 2 * math.pi), o["e"])
    nu = 2 * math.atan2(math.sqrt(1 + o["e"]) * math.sin(ea / 2), math.sqrt(1 - o["e"]) * math.cos(ea / 2))
    r = o["a"] * (1 - o["e"] * math.cos(ea))
    u, node, inc = nu + math.radians(o["omega"]), math.radians(o["node"]), math.radians(o["i"])
    north = r * (math.cos(u) * math.cos(node) - math.sin(u) * math.sin(node) * math.cos(inc))
    east = r * (math.cos(u) * math.sin(node) + math.sin(u) * math.cos(node) * math.cos(inc))
    return north, east


# ---------------------------------------------------------------------------------------------- the example binary
# The binary of ex:hrd-sb-masses and ex:hrd-eclipse-radii: circular orbits seen edge on, P = 5.00 d, K1 = 81.0 km/s,
# K2 = 108.0 km/s; the radii 1.80 and 1.40 R_sun of the eclipses. The temperatures 8600 K and 6900 K are a choice
# for the drawing (an A and an F star of the main sequence); they set the depths of the two dips.
EX_P, EX_K1, EX_K2 = 5.00, 81.0, 108.0
EX_R1, EX_R2, EX_T1, EX_T2 = 1.80, 1.40, 8600.0, 6900.0
C_KMS = 299792.458
H_ALPHA = 656.28


def overlap(r1: float, r2: float, d: float) -> float:
    """The area shared by two disks of radii r1 and r2 whose centres are d apart."""
    if d >= r1 + r2:
        return 0.0
    if d <= abs(r1 - r2):
        return math.pi * min(r1, r2) ** 2
    a1 = math.acos((d * d + r1 * r1 - r2 * r2) / (2 * d * r1))
    a2 = math.acos((d * d + r2 * r2 - r1 * r1) / (2 * d * r2))
    return (r1 * r1 * (a1 - math.sin(2 * a1) / 2) + r2 * r2 * (a2 - math.sin(2 * a2) / 2))


def eclipse_light(d: float, r_back: float, r_front: float, share_back: float) -> float:
    """The light of the pair, as a fraction of the light outside the eclipse, when the star of radius r_front covers
    the star of radius r_back, which gives the share share_back of the light, with centres d apart on the sky. No
    darkening of the limb: a disk is equally bright all over."""
    return 1.0 - share_back * overlap(r_back, r_front, d) / (math.pi * r_back ** 2)


def ex_shares() -> tuple[float, float]:
    """The shares of the light of the hot large star and the cool small star of the example binary, by L ~ R^2 T^4."""
    l1, l2 = EX_R1 ** 2 * EX_T1 ** 4, EX_R2 ** 2 * EX_T2 ** 4
    return l1 / (l1 + l2), l2 / (l1 + l2)


# ---------------------------------------------------------------------------------------------- eclipsing binaries
EB = os.path.join(ROOT, "data", "A1", "eclipsing-binaries", "extract", "stars.csv")
LOGG_MS = 3.5                # cgs: below it, a star has left the main sequence (lab:hrd-mass-luminosity)


def binaries() -> list[dict]:
    """The 190 stars of Torres et al. (2010), with pms as a bool and ms True for the stars of the main sequence:
    log g >= 3.5 and not pre-main-sequence."""
    out = rows(EB)
    for r in out:
        r["pms"] = int(r["pms"]) == 1
        r["ms"] = r["logg"] >= LOGG_MS and not r["pms"]
    return out


def lsq(xs, ys) -> tuple[float, float, float, float]:
    """The least-squares line y = b + a x: the slope a, the intercept b, the scatter s about the line and the standard
    uncertainty of the slope s / sqrt(sum (x - mean)^2)."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    sxx = float(((x - x.mean()) ** 2).sum())
    a = float(((x - x.mean()) * (y - y.mean())).sum()) / sxx
    b = float(y.mean() - a * x.mean())
    s = math.sqrt(float(((y - b - a * x) ** 2).sum()) / (len(x) - 2))
    return a, b, s, s / math.sqrt(sxx)


def ml_fit() -> tuple[float, float, float, float]:
    """The fit of lab:hrd-mass-luminosity: log L against log M for the stars of the main sequence."""
    ms = [r for r in binaries() if r["ms"]]
    return lsq([math.log10(r["mass"]) for r in ms], [r["log_l"] for r in ms])


# ---------------------------------------------------------------------------------------------- lifetimes
A_LIFE = 3.5                 # the round exponent of eq:hrd-lifetime
T_MS_SUN = 1.0e10            # yr, the main-sequence lifetime of the Sun (ex:str-lifetime)
AGE_UNIVERSE = 13.8e9        # yr, Planck 2018 (planck2020)
# Fraknoi et al. (2022), table 22.1: the type, the mass (M_sun) and the main-sequence lifetime (yr) from models.
OPENSTAX_LIFE = [("O5", 40.0, 1.0e6), ("B0", 16.0, 1.0e7), ("A0", 3.3, 5.0e8), ("F0", 1.7, 2.7e9),
                 ("G0", 1.1, 9.0e9), ("K0", 0.8, 1.4e10), ("M0", 0.4, 2.0e11)]


def lifetime(m: float) -> float:
    """eq:hrd-lifetime: the main-sequence lifetime (yr) of a star of mass m (M_sun)."""
    return T_MS_SUN * m ** (1 - A_LIFE)


def turn_off_mass(t: float) -> float:
    """eq:hrd-turn-off-mass: the mass (M_sun) at the turn-off of a cluster of age t (yr)."""
    return (t / T_MS_SUN) ** (1 / (1 - A_LIFE))


# ---------------------------------------------------------------------------------------------- clusters
CLUSTERS = os.path.join(ROOT, "data", "A1", "gaia-dr3-clusters", "extract", "members.csv")
# The distance moduli and the log ages (yr) of Gaia Collaboration, Babusiaux et al. (2018).
CLUSTER_DM = {"Pleiades": 5.667, "Hyades": 3.389, "M67": 9.726}
CLUSTER_LOG_AGE = {"Pleiades": 8.04, "Hyades": 8.90, "M67": 9.54}
MG_G2V = 4.635               # the M_G of a G2 V star of Pecaut and Mamajek, used for the Sun in ex:hrd-cluster-age


def cluster(name: str) -> list[tuple[float, float]]:
    """The members of a cluster with a colour: (BP-RP, M_G), M_G = G - the distance modulus of the cluster."""
    out = []
    for r in rows(CLUSTERS):
        if r["cluster"] == name and r["bp_rp"] != "" and r["phot_g_mean_mag"] != "":
            out.append((r["bp_rp"], r["phot_g_mean_mag"] - CLUSTER_DM[name]))
    return out


def mg_of_logl(logl: float) -> float:
    """The M_G of a mean dwarf of luminosity log L (L_sun), interpolated in the table of Pecaut and Mamajek."""
    pts = sorted((d["logl"], d["mg"]) for d in dwarfs() if d["mg"] is not None)
    return float(np.interp(logl, [p[0] for p in pts], [p[1] for p in pts]))


def turn_off_mg(name: str) -> float:
    """The sketch of the turn-off of fig:hrd-clusters: the age gives the mass by eq:hrd-turn-off-mass, the mass the
    luminosity by L = M^3.5, and the luminosity the M_G of a mean dwarf."""
    m = turn_off_mass(10 ** CLUSTER_LOG_AGE[name])
    return mg_of_logl(A_LIFE * math.log10(m))


def age_of_turn_off(mg: float) -> float:
    """ex:hrd-cluster-age: the age (yr) of a cluster whose main sequence ends at M_G = mg, with the bolometric
    correction of the Sun, L = M^3.5 and eq:hrd-lifetime."""
    lum = 10 ** (-0.4 * (mg - MG_G2V))
    m = lum ** (1 / A_LIFE)
    return T_MS_SUN * m / lum
