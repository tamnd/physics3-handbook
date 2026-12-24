"""A1, Chapter 13: the shared code of the figures of Planets of other stars.

The blocks below hold the constants of the chapter, the readers of its data sets (data/A1/tess-hot-jupiter,
51peg-rv, exoplanet-archive, hr8799-webb, wasp39b-jwst, planet-orbits) and of the output of the program
sims/A1/transit, and the small models that several figures share: the light curve of a transit, the orbit of a
star around the barycentre, the timing of a pulsar, a binary lens and the sky of TESS.
"""

import json
import math
import os

import numpy as np

from _a1_01 import not_to_scale, rows  # noqa: F401
from _a1_04 import legend  # noqa: F401
from _a1_07 import hex_image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "data", "A1")
SIM = os.path.join(ROOT, "sims", "A1", "transit", "out")

# The constants of the chapter text (the values that its examples use) -------------------------------------------
G = 6.674e-11                 # N m^2 / kg^2
M_SUN, R_SUN, L_SUN, T_SUN = 1.989e30, 6.957e8, 3.828e26, 5772.0
M_JUP, R_JUP = 1.898e27, 7.149e7
M_EARTH, R_EARTH = 5.972e24, 6.371e6
AU = 1.496e11                 # m
DAY = 86400.0
YEAR = 365.25 * DAY
C = 2.998e8                   # m/s

# The planets of the Solar System: the semi-major axis from data/A1/planet-orbits (JPL, Standish and Williams);
# the period (days), the mass and the mean radius (Earth = 1) and the Bond albedo from the NASA Planetary Fact
# Sheet, except the albedos of Venus (0.76) and the Earth (0.30) that the text uses.
_ORB = {r["planet"]: r for r in rows(os.path.join(DATA, "planet-orbits", "extract", "planet-orbits.csv"))}
SOLAR = [  # name, letter, period d, mass, radius, albedo
    ("Mercury", "Me", 87.97, 0.0553, 0.383, 0.068),
    ("Venus", "V", 224.70, 0.815, 0.949, 0.76),
    ("Earth", "E", 365.26, 1.0, 1.0, 0.30),
    ("Mars", "Ma", 686.98, 0.107, 0.532, 0.25),
    ("Jupiter", "J", 4332.6, 317.8, 10.97, 0.343),
    ("Saturn", "S", 10759.0, 95.2, 9.14, 0.342),
    ("Uranus", "U", 30689.0, 14.5, 3.98, 0.300),
    ("Neptune", "N", 60182.0, 17.1, 3.86, 0.290),
]


def solar() -> list[dict]:
    """The eight planets as maps: name, letter, a (au), P (d), m and r (Earth = 1), albedo."""
    return [dict(name=n, letter=s, a=float(_ORB[n]["a_au"]), P=p, m=m, r=r, albedo=al)
            for n, s, p, m, r, al in SOLAR]


# The wobble ---------------------------------------------------------------------------------------------------------
def semi_amplitude(m: float, period_s: float, mstar: float = M_SUN, sini: float = 1.0) -> float:
    """K in m/s by eq:exo-k, for a planet of m kg on a circular orbit of the period period_s."""
    return (2 * math.pi * G / period_s) ** (1 / 3) * m * sini / (mstar + m) ** (2 / 3)


# 51 Pegasi (data/A1/51peg-rv): the 354 velocities of Lick, and the sine with one zero for each of the three dewars,
# fitted by weighted least squares at the period P51 (the best period of the fetch.py of the data set). The phase is
# counted from the time t0 at which the star crosses the mean velocity on its way out, as in eq:exo-velocity-curve.
P51 = 4.23080


def lick() -> dict:
    """The velocities of 51 Pegasi as arrays: jd, v (m/s), e (m/s), dewar."""
    r = rows(os.path.join(DATA, "51peg-rv", "extract", "51peg-lick.csv"))
    return {k: np.array([x[c] for x in r], float) for k, c in
            (("jd", "jd"), ("v", "rv_ms"), ("e", "rv_err_ms"), ("dewar", "dewar"))}


def lick_fit(period: float = P51) -> dict:
    """The weighted fit v = zero(dewar) + K sin(2 pi (t - t0) / P): K, t0, the zeros by dewar, the phase of each
    point (0 to 1), the velocity less its zero, chi2 and the rms of the residuals."""
    d = lick()
    ds = sorted(set(d["dewar"]))
    w = 2 * math.pi * (d["jd"] - 2450000) / period
    cols = [(d["dewar"] == k).astype(float) for k in ds] + [np.sin(w), np.cos(w)]
    a = np.stack(cols, axis=1) / d["e"][:, None]
    sol, *_ = np.linalg.lstsq(a, d["v"] / d["e"], rcond=None)
    zeros = dict(zip(ds, sol[:len(ds)]))
    sa, ca = sol[-2], sol[-1]
    k = math.hypot(sa, ca)
    t0 = 2450000 - math.atan2(ca, sa) / (2 * math.pi) * period
    model = np.array([zeros[x] for x in d["dewar"]]) + sa * np.sin(w) + ca * np.cos(w)
    res = d["v"] - model
    return dict(K=k, t0=t0, zeros=zeros, phase=((d["jd"] - t0) / period) % 1.0,
                v=d["v"] - np.array([zeros[x] for x in d["dewar"]]), e=d["e"],
                chi2=float(np.sum((res / d["e"]) ** 2)), rms=float(np.sqrt(np.mean(res ** 2))), n=len(res))


# The transit ---------------------------------------------------------------------------------------------------------
def transit_flux(z, k: float, u1: float = 0.0, u2: float = 0.0, n: int = 1500) -> np.ndarray:
    """The flux of a star of radius 1 with a dark disk of radius k at the distance z from its centre, for the law
    I = 1 - u1 (1 - mu) - u2 (1 - mu)^2, summed over n rings (the midpoint rule). Each ring of radius r loses the arc
    2 r alpha inside the planet, cos alpha = (r^2 + z^2 - k^2) / (2 r z)."""
    z = np.abs(np.atleast_1d(np.asarray(z, float)))[:, None]
    r = (np.arange(n) + 0.5) / n
    mu = np.sqrt(1 - r * r)
    i = 1 - u1 * (1 - mu) - u2 * (1 - mu) ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        cosa = (r * r + z * z - k * k) / (2 * r * np.maximum(z, 1e-12))
    alpha = np.arccos(np.clip(cosa, -1, 1))
    alpha = np.where(z < 1e-12, np.where(r < k, math.pi, 0.0), alpha)
    hidden = np.sum(i * 2 * r * alpha, axis=1)
    total = np.sum(i * 2 * math.pi * r)
    return 1 - hidden / total


def tess() -> tuple[np.ndarray, np.ndarray]:
    """The good points of data/A1/tess-hot-jupiter: the time (BTJD) and the flux divided by its median."""
    r = rows(os.path.join(DATA, "tess-hot-jupiter", "extract", "hd209458-s56.csv"))
    t = np.array([x["time_btjd"] for x in r], float)
    f = np.array([x["pdcsap_flux"] for x in r], float)
    q = np.array([x["quality"] for x in r], float)
    t, f = t[q == 0], f[q == 0]
    return t, f / np.median(f)


def tess_ephemeris(t=None, f=None, cut: float = 0.995) -> dict:
    """The period and the time of the first middle of the transits of HD 209458 b in the TESS data. The points
    below the level `cut` are grouped into transits (gaps of more than half a day part them); the middle of each
    transit is the mean of its times weighted by the light lost, 1 - f; a straight line through the middles gives
    P and T0 by least squares. Gives P, T0 (BTJD), the middles and their residuals in minutes."""
    if t is None:
        t, f = tess()
    s = f < cut
    ts, ws = t[s], 1 - f[s]
    parts = np.split(np.arange(len(ts)), np.nonzero(np.diff(ts) > 0.5)[0] + 1)
    mids = np.array([np.sum(ts[p] * ws[p]) / np.sum(ws[p]) for p in parts])
    n = np.round((mids - mids[0]) / (mids[1] - mids[0])).astype(int)
    a = np.stack([np.ones_like(mids), n], axis=1)
    (t0, p), *_ = np.linalg.lstsq(a, mids, rcond=None)
    return dict(P=float(p), T0=float(t0), mids=mids, n=n, res_min=(mids - t0 - n * p) * 1440)


def summary() -> dict:
    """sims/A1/transit/out/summary.json."""
    with open(os.path.join(SIM, "summary.json")) as fh:
        return json.load(fh)


def sim_table(name: str) -> list[dict]:
    """A CSV table of sims/A1/transit/out (fold, times, curves, profile)."""
    return rows(os.path.join(SIM, name + ".csv"))


def means(x, y, edges) -> tuple[np.ndarray, np.ndarray]:
    """The mean of x and of y in each bin of x between the edges; empty bins are left out."""
    idx = np.digitize(x, edges) - 1
    mx, my = [], []
    for j in range(len(edges) - 1):
        s = idx == j
        if np.any(s):
            mx.append(np.mean(x[s]))
            my.append(np.mean(y[s]))
    return np.array(mx), np.array(my)


# The habitable zone --------------------------------------------------------------------------------------------------
HZ_IN, HZ_OUT = 0.99, 1.70    # au, for the Sun (kopparapu2013, as the text gives them)
# TRAPPIST-1 (agol2021): luminosity, mass and radius of the star, and the semi-major axes of b to h in au.
TR1_L, TR1_M, TR1_R = 0.000553, 0.0898, 0.1192
TR1 = [("b", 0.01154), ("c", 0.01580), ("d", 0.02227), ("e", 0.02925), ("f", 0.03849), ("g", 0.04683),
       ("h", 0.06189)]


def t_eq(a_au, albedo: float, lum: float = 1.0) -> np.ndarray:
    """The equilibrium temperature (K) by eq:exo-teq at a au from a star of lum solar luminosities:
    T_sun (1 - A)^(1/4) sqrt(R_sun / (2 a)) for the Sun, scaled by lum^(1/4)."""
    return T_SUN * (1 - albedo) ** 0.25 * np.sqrt(R_SUN / (2 * np.asarray(a_au, float) * AU)) * lum ** 0.25


# The timing of PSR B1257+12 (konacki2003, Table 2): the delay of the pulses by the orbit of the pulsar around the
# barycentre for planets B and C, from the Keplerian elements: x (ms), e, the epoch of pericentre (MJD), the
# period (d) and omega (deg). The delay is x [sin w (cos E - e) + sqrt(1 - e^2) cos w sin E].
PULSAR = [("B", 1.3106, 0.0186, 49768.1, 66.5419, 250.4), ("C", 1.4134, 0.0252, 49766.5, 98.2114, 108.3)]
PULSAR_EPOCH = 49750.0        # MJD, the epoch of the timing solution (Table 1)


def kepler_e(m, e: float) -> np.ndarray:
    """The eccentric anomaly for the mean anomaly m (array), by Newton's method."""
    m = np.asarray(m, float)
    ea = m + e * np.sin(m)
    for _ in range(30):
        ea = ea - (ea - e * np.sin(ea) - m) / (1 - e * np.cos(ea))
    return ea


def pulsar_delay(mjd, planets=PULSAR) -> np.ndarray:
    """The delay of the pulses in ms at the times mjd, summed over the planets."""
    mjd = np.asarray(mjd, float)
    out = np.zeros_like(mjd)
    for _, x, e, tp, pb, om in planets:
        ea = kepler_e(2 * math.pi * (mjd - tp) / pb, e)
        w = math.radians(om)
        out += x * (math.sin(w) * (np.cos(ea) - e) + math.sqrt(1 - e * e) * math.cos(w) * np.sin(ea))
    return out


# A binary lens (fig:exo-microlens). Units of the Einstein radius of the whole mass; the star of mass 1/(1+q) and
# the planet of mass q/(1+q) lie on the real axis, at a distance s, with the centre of mass at 0. For a source at
# zeta the images z solve zeta = z - m1 / (conj z - z1) - m2 / (conj z - z2). Put conj z from the conjugate of that
# equation back into it: with D = (z - z1)(z - z2), N = conj(zeta) D + m1 (z - z2) + m2 (z - z1) and
# A_k = N - z_k D, the images are among the roots of (zeta - z) A1 A2 + m1 D A2 + m2 D A1 = 0, a polynomial of
# degree 5. The roots that do not solve the lens equation are dropped. Each image is magnified by 1 / |det J| with
# det J = 1 - |m1 / (conj z - z1)^2 + m2 / (conj z - z2)^2|^2.
def _pmul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """The product of two stacks of polynomials (coefficients from the highest power, one row each)."""
    out = np.zeros((a.shape[0], a.shape[1] + b.shape[1] - 1), complex)
    for i in range(a.shape[1]):
        for j in range(b.shape[1]):
            out[:, i + j] += a[:, i] * b[:, j]
    return out


def _padd(*ps: np.ndarray) -> np.ndarray:
    n = max(p.shape[1] for p in ps)
    out = np.zeros((ps[0].shape[0], n), complex)
    for p in ps:
        out[:, n - p.shape[1]:] += p
    return out


def binary_magnification(zeta, s: float, q: float) -> np.ndarray:
    """The magnification of a point source at the complex positions zeta by the binary lens (s, q)."""
    zeta = np.atleast_1d(np.asarray(zeta, complex))
    n = len(zeta)
    m1, m2 = 1 / (1 + q), q / (1 + q)
    z1, z2 = -s * m2, s * m1
    one = np.ones((n, 1), complex)
    d = np.tile(np.array([[1, -(z1 + z2), z1 * z2]], complex), (n, 1))
    num = _padd(np.conj(zeta)[:, None] * d, np.tile(np.array([[m1 + m2, -(m1 * z2 + m2 * z1)]], complex), (n, 1)))
    a1, a2 = _padd(num, -z1 * d), _padd(num, -z2 * d)
    lead = np.concatenate([-one, zeta[:, None]], axis=1)          # zeta - z
    poly = _padd(_pmul(_pmul(lead, a1), a2), m1 * _pmul(d, a2), m2 * _pmul(d, a1))
    comp = np.zeros((n, 5, 5), complex)
    comp[:, 0, :] = -poly[:, 1:] / poly[:, :1]
    comp[:, np.arange(1, 5), np.arange(4)] = 1
    roots = np.linalg.eigvals(comp)
    zc = np.conj(roots)
    lens = roots - m1 / (zc - z1) - m2 / (zc - z2)
    ok = np.abs(lens - zeta[:, None]) < 1e-6
    det = 1 - np.abs(m1 / (zc - z1) ** 2 + m2 / (zc - z2) ** 2) ** 2
    return np.sum(np.where(ok, 1 / np.abs(det), 0.0), axis=1)


def finite_source(zeta, s: float, q: float, rho: float, gamma: float = 0.0, rings: int = 14,
                  per: int = 56) -> np.ndarray:
    """The magnification of a source disk of radius rho (Einstein radii) centred at zeta, with the linear limb
    darkening I = 1 - gamma (1 - 3/2 mu): the mean over a polar grid of the disk, weighted by area and brightness."""
    zeta = np.atleast_1d(np.asarray(zeta, complex))
    r = (np.arange(rings) + 0.5) / rings
    ph = 2 * math.pi * (np.arange(per) + 0.5) / per
    rr, pp = np.meshgrid(r, ph, indexing="ij")
    w = (rr * (1 - gamma * (1 - 1.5 * np.sqrt(1 - rr * rr)))).ravel()
    off = (rho * rr * np.exp(1j * pp)).ravel()
    pts = (zeta[:, None] + off[None, :]).ravel()
    mag = binary_magnification(pts, s, q).reshape(len(zeta), -1)
    return mag @ w / w.sum()


def single_magnification(u) -> np.ndarray:
    """The magnification of a point lens, (u^2 + 2) / (u sqrt(u^2 + 4))."""
    u = np.asarray(u, float)
    return (u * u + 2) / (u * np.sqrt(u * u + 4))


# The archive (data/A1/exoplanet-archive) -----------------------------------------------------------------------------
METHODS = ["Transit", "Radial Velocity", "Microlensing", "Imaging"]


def archive() -> list[dict]:
    """The rows of the copy of the table pscomppars of the NASA Exoplanet Archive."""
    return rows(os.path.join(DATA, "exoplanet-archive", "extract", "pscomppars.csv"))


def number(v) -> float:
    """A value of the archive as a float, NaN where it is empty."""
    return float(v) if isinstance(v, (int, float)) else float("nan")


# The sky (fig:exo-fields) ------------------------------------------------------------------------------------------
# Rotations between the equatorial frame (J2000), the ecliptic (obliquity 23.4393 deg) and the galactic frame (the
# matrix of the Hipparcos catalogue, ESA 1997, vol. 1, eq. 1.5.11).
_EPS = math.radians(23.4393)
ECL_TO_EQ = np.array([[1, 0, 0], [0, math.cos(_EPS), -math.sin(_EPS)], [0, math.sin(_EPS), math.cos(_EPS)]])
EQ_TO_GAL = np.array([[-0.0548755604, -0.8734370902, -0.4838350155],
                      [+0.4941094279, -0.4448296300, +0.7469822445],
                      [-0.8676661490, -0.1980763734, +0.4559837762]])


def unit(lon_deg, lat_deg) -> np.ndarray:
    lo, la = np.radians(lon_deg), np.radians(lat_deg)
    return np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], axis=-1)


def lonlat(v) -> tuple[np.ndarray, np.ndarray]:
    v = np.asarray(v, float)
    return np.degrees(np.arctan2(v[..., 1], v[..., 0])) % 360, np.degrees(np.arcsin(np.clip(v[..., 2], -1, 1)))


def tess_sectors() -> list[tuple[np.ndarray, np.ndarray, np.ndarray]]:
    """The 26 strips of the first two years of TESS as planned (ricker2015): 13 in each half of the ecliptic sky, at
    ecliptic longitudes 360/13 deg apart; each is 24 deg wide and runs along its meridian from 6 deg of ecliptic
    latitude over the pole to 12 deg beyond it. Each strip as (e_out, e_up, e_side) unit vectors in the ecliptic
    frame: the direction of its meridian on the ecliptic, the pole of its half and the side direction."""
    out = []
    for up in (-1.0, 1.0):
        for n in range(13):
            lam = math.radians(n * 360 / 13)
            out.append((np.array([math.cos(lam), math.sin(lam), 0.0]), np.array([0, 0, up]),
                        np.array([-math.sin(lam), math.cos(lam), 0.0])))
    return out


def tess_count(v_ecl: np.ndarray) -> np.ndarray:
    """The number of strips of tess_sectors that hold each ecliptic unit vector (array ... x 3)."""
    cnt = np.zeros(v_ecl.shape[:-1], int)
    for e_out, e_up, e_side in tess_sectors():
        side = np.degrees(np.arcsin(np.clip(v_ecl @ e_side, -1, 1)))
        along = np.degrees(np.arctan2(v_ecl @ e_up, v_ecl @ e_out))
        cnt += ((np.abs(side) <= 12) & (along >= 6) & (along <= 102)).astype(int)
    return cnt


# Kepler's field: centred at RA 19h 22m 40s, Dec +44 30' (borucki2010), 115 square degrees; drawn as a square of
# sqrt(115) = 10.7 deg on a side.
KEPLER_RA, KEPLER_DEC, KEPLER_SIDE = 290.6667, 44.5, math.sqrt(115)


def hr8799() -> np.ndarray:
    """The grey grid of data/A1/hr8799-webb, 239 x 239, 0 to 255, row 0 at the top."""
    return hex_image(os.path.join(DATA, "hr8799-webb", "extract", "hr8799-weic2504a.csv"), (239, 239))


def wasp39() -> dict:
    """The spectrum of data/A1/wasp39b-jwst as arrays: lam (um), depth and err (shares)."""
    r = rows(os.path.join(DATA, "wasp39b-jwst", "extract", "wasp39b-firefly.csv"))
    return {k: np.array([x[c] for x in r], float) for k, c in
            (("lam", "wavelength_um"), ("depth", "depth"), ("err", "depth_err"))}
