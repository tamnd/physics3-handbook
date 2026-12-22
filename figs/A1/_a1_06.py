"""A1, Chapter 6: the shared code of the figures of Distances to the stars.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

import numpy as np

from _a1_01 import not_to_scale, rows, star, star_r  # noqa: F401
from _a1_04 import legend, tangent  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# ---------------------------------------------------------------------------------------------------------------------
# A1 chapter 6, sections 03 and 04 (part B): Gaia, the Hyades and the motions of the stars.
#
# The data: data/A1/gaia-dr3-hyades (Gaia DR3, Vallenari and others 2023; the members of the Hyades of Babusiaux and
# others 2018; the zero point of Lindegren and others 2021, Table 9). Parallaxes in mas, proper motions in mas/yr,
# radial velocities in km/s, angles in degrees. Distances in pc are 1000/parallax.
# ---------------------------------------------------------------------------------------------------------------------
GAIA = os.path.join(ROOT, "data", "A1", "gaia-dr3-hyades", "extract")

# 1 au/yr in km/s: the au (constants.yaml, exact) over the Julian year of 365.25 days of 86400 s (eq:dst-tangential).
AU_KM = 149597870.7
JYEAR_S = 365.25 * 86400
K_TAN = AU_KM / JYEAR_S
assert JYEAR_S == 31557600 and round(K_TAN, 4) == 4.7405

# The angular covariance of the parallax errors of Gaia EDR3 (Lindegren and others 2021a, Eqs. 24 and 26), in
# microarcseconds squared: about 142 exp(-theta/16 deg) between two stars theta apart, and 700 at theta = 0.
COV_A, COV_THETA, COV_0 = 142.0, 16.0, 700.0


def hyades() -> list[dict]:
    """The members of the Hyades that have a parallax in Gaia DR3 (514 of 515; one has a solution of 2 parameters)."""
    return [r for r in rows(os.path.join(GAIA, "hyades.csv")) if r["parallax"] != ""]


def nearby() -> dict[str, dict]:
    """Barnard's star and 61 Cyg A and B, by name."""
    return {r["name"]: r for r in rows(os.path.join(GAIA, "nearby-stars.csv"))}


def barnard_field() -> list[dict]:
    """The sources of G < 18 in the box 6 arcmin square around Barnard's star (epoch 2016.0)."""
    return rows(os.path.join(GAIA, "barnard-field.csv"))


def sigma_by_g() -> list[dict]:
    """The median parallax uncertainty of Gaia DR3 (mas) in bins of G 0.5 mag wide."""
    return rows(os.path.join(GAIA, "parallax-error-by-g.csv"))


def unit(ra: float, dec: float) -> np.ndarray:
    """The unit vector towards (ra, dec)."""
    a, d = math.radians(ra), math.radians(dec)
    return np.array([math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)])


def radec(u) -> tuple[float, float]:
    """The (ra, dec) in degrees of the direction u."""
    u = np.asarray(u, float) / np.linalg.norm(u)
    return math.degrees(math.atan2(u[1], u[0])) % 360, math.degrees(math.asin(u[2]))


def east_north(ra: float, dec: float) -> tuple[np.ndarray, np.ndarray]:
    """The unit vectors towards the east and the north on the sky at (ra, dec)."""
    a, d = math.radians(ra), math.radians(dec)
    e = np.array([-math.sin(a), math.cos(a), 0.0])
    n = np.array([-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d)])
    return e, n


def sep(ra1: float, dec1: float, ra2: float, dec2: float) -> float:
    """The angle between two directions, in degrees."""
    return math.degrees(math.acos(max(-1.0, min(1.0, float(unit(ra1, dec1) @ unit(ra2, dec2))))))


def pm_total(s: dict) -> float:
    """The proper motion mu = sqrt(mu_ra*^2 + mu_dec^2) of a star, in mas/yr (pmra is mu_ra cos dec)."""
    return math.hypot(s["pmra"], s["pmdec"])


def v_tan(mu_mas_yr: float, plx_mas: float) -> float:
    """The tangential velocity 4.74 mu d in km/s, with mu in arcsec/yr and d in pc (eq:dst-tangential)."""
    return K_TAN * (mu_mas_yr / 1000) * (1000 / plx_mas)


def convergent_point(stars: list[dict]) -> tuple[float, float]:
    """The convergent point of a moving cluster: the direction c that lies closest to the great circles along the
    proper motions of the stars. The great circle of a star at r moving along t has the pole n = r x t, so c is the
    eigenvector of sum n n^T with the smallest eigenvalue, on the side the stars move to."""
    m = np.zeros((3, 3))
    ts = []
    for s in stars:
        e, n = east_north(s["ra"], s["dec"])
        t = (s["pmra"] * e + s["pmdec"] * n) / pm_total(s)
        p = np.cross(unit(s["ra"], s["dec"]), t)
        m += np.outer(p, p)
        ts.append(t)
    c = np.linalg.eigh(m)[1][:, 0]
    if sum(float(t @ c) for t in ts) < 0:
        c = -c
    return radec(c)


def pa_off(s: dict, cp: tuple[float, float]) -> float:
    """The angle in degrees between the proper motion of a star and the great circle from it to the point cp."""
    e, n = east_north(s["ra"], s["dec"])
    r = unit(s["ra"], s["dec"])
    q = unit(*cp) - (unit(*cp) @ r) * r
    pa_cp = math.degrees(math.atan2(q @ e, q @ n))
    pa_mu = math.degrees(math.atan2(s["pmra"], s["pmdec"]))
    return (pa_mu - pa_cp + 180) % 360 - 180


def floor_of_mean(stars: list[dict]) -> float:
    """The part of the uncertainty of the mean parallax of the stars (mas) that the correlated errors of Gaia give:
    sqrt of the mean over all pairs (and each star with itself) of the angular covariance of Lindegren (2021a)."""
    u = np.array([unit(s["ra"], s["dec"]) for s in stars])
    th = np.degrees(np.arccos(np.clip(u @ u.T, -1, 1)))
    cov = COV_A * np.exp(-th / COV_THETA)
    np.fill_diagonal(cov, COV_0)
    return math.sqrt(cov.sum()) / len(stars) / 1000


# The model of the distance from a parallax with a 30 percent error (fig:dst-inverse-bias): a star at 1 kpc, so
# parallax 1 mas, measured with a normal error of 0.3 mas. The density of r = 1/parallax is N(1/r; 1, 0.3)/r^2.
BIAS_PLX, BIAS_SIG = 1.0, 0.3


def r_density(r):
    """The density (per kpc) of the distance r = 1/parallax in kpc, for the model above."""
    r = np.asarray(r, float)
    z = (1 / r - BIAS_PLX) / BIAS_SIG
    return np.exp(-z * z / 2) / (BIAS_SIG * math.sqrt(2 * math.pi)) / r ** 2
