"""A1, Chapter 6: the shared code of the figures of Distances to the stars.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

import numpy as np
from phb.figlib import style

from _a1_01 import not_to_scale, rows, star, star_r, sun  # noqa: F401
from _a1_04 import legend, tangent  # noqa: F401


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


# A1 chapter 6, section 06, the lab (part D)
# ---------------------------------------------------------------------------------------------- the phone lab
# The model of lab:dst-phone-parallax. Every reading of the lab is simulated with these numbers; none is measured.
# The model phone is a pinhole camera: a direction at the angle a east of the axis falls at the pixel
# x = W/2 + F_PX tan(a) of a photo W pixels wide. Each position read on a photo has a random error of READ pixels
# and is rounded to a whole pixel.
W = 4000                 # the width of a photo, pixels
F_PX = 3000.0            # the focal length of the model phone, pixels: the angle of one pixel at the middle is 1/F_PX
FOV = 67.0               # the field of view across the width that the simulated maker gives, degrees
READ = 1.0               # the random error of one position on a photo, pixels
# The sample record: a tower at 352 m by the map, a hill at 3.0 km, a baseline of 6.00 m, five pairs of photos.
B = 6.00                 # the baseline, m
U_B = 0.02               # its uncertainty, m
D_MAP = 352.0            # the distance of the tower, m (the model takes the map distance as true)
D_HILL = 3000.0          # the distance of the notch in the hill, m
U_HILL = 200.0           # its uncertainty from the map, m
HILL_OFFSET = -2.5       # the notch seen from the middle of the baseline, degrees east of the tower
POINT = 1.0              # the random error of the pointing of the phone, degrees
PAIRS = 5
# The calibration: two marks 2.000 m apart on a wall, 15.00 m from the phone, square on and in the middle of the photo.
L_C, U_L = 2.000, 0.003  # m
D_C, U_DC = 15.00, 0.05  # m
SEED = 2036


def pixel(a: float, f: float = F_PX) -> float:
    """The pixel of a direction at the angle a (rad) east of the axis of the phone."""
    return W / 2 + f * math.tan(a)


def read(x: float, rng) -> int:
    return int(round(x + READ * rng.normal()))


def calibration(rng, f: float = F_PX) -> tuple[int, int, int]:
    """The left and right marks on the photo of the wall, and the pixels between them."""
    a = math.atan(L_C / 2 / D_C)
    xl, xr = read(pixel(-a, f), rng), read(pixel(a, f), rng)
    return xl, xr, xr - xl


def pairs(rng, b: float, d: float, dh: float, f: float = F_PX, n: int = PAIRS, offset: float = HILL_OFFSET):
    """n pairs of photos from the ends A (west) and B (east) of the baseline b, facing north to a tower at the
    distance d and a notch of a hill at dh. Each row: x of the tower and of the notch at A, the same at B, the
    pixels n_A and n_B from the notch to the tower, and the shift n_A - n_B."""
    xh = dh * math.tan(math.radians(offset))
    rows = []
    for _ in range(n):
        r = []
        for x0 in (-b / 2, b / 2):
            p = math.radians(POINT) * rng.normal()
            r += [read(pixel(math.atan2(-x0, d) - p, f), rng), read(pixel(math.atan2(xh - x0, dh) - p, f), rng)]
        na, nb = r[0] - r[1], r[2] - r[3]
        rows.append((*r, na, nb, na - nb))
    return rows


def analyse(b: float, dn: list[float], n_c: int, dh: float, u_dh: float) -> dict:
    """The analysis of the text: the scale from the marks, the mean shift and its uncertainty, d_0 = b/(theta dn),
    1/d = 1/d_0 + 1/d_H, and the uncertainty of d with the scale and the baseline counted once for the mean."""
    th = L_C / (D_C * n_c)
    r_th = math.sqrt((U_L / L_C) ** 2 + (U_DC / D_C) ** 2 + (math.sqrt(2) * READ / n_c) ** 2)
    m = float(np.mean(dn))
    u_m = float(np.std(dn, ddof=1)) / math.sqrt(len(dn))
    d0 = b / (th * m)
    d = 1 / (1 / d0 + 1 / dh)
    r_d0 = math.sqrt((U_B / b) ** 2 + r_th ** 2 + (u_m / m) ** 2)
    u_d = d * d * math.sqrt((r_d0 / d0) ** 2 + (u_dh / dh ** 2) ** 2)
    return dict(th=th, r_th=r_th, mean=m, s=float(np.std(dn, ddof=1)), u_mean=u_m, d0=d0, d=d, r_d0=r_d0, u_d=u_d)


def sample() -> tuple[tuple[int, int, int], list[tuple], dict]:
    """The sample record of the text: the calibration, the five pairs and the analysis."""
    rng = np.random.default_rng(SEED)
    cal = calibration(rng)
    rows = pairs(rng, B, D_MAP, D_HILL)
    return cal, rows, analyse(B, [r[-1] for r in rows], cal[2], D_HILL, U_HILL)


# Ten readers: the map distance of the tower, the distance of the hill, the baseline and the focal length of the
# phone in pixels. Reader 4 is the sample record. The hills are given to 7 percent by the map.
READERS = [(180.0, 1500.0, 4.00, 2900.0), (240.0, 6000.0, 5.00, 3100.0), (300.0, 2500.0, 6.00, 3000.0),
           (D_MAP, D_HILL, B, F_PX), (420.0, 12000.0, 5.00, 3200.0), (500.0, 2000.0, 8.00, 2800.0),
           (610.0, 9000.0, 6.00, 3000.0), (700.0, 4000.0, 8.00, 3300.0), (820.0, 20000.0, 7.00, 2900.0),
           (950.0, 5000.0, 8.00, 3100.0)]


def readers() -> list[dict]:
    """The results of the ten simulated readers, each with its own phone, tower, hill and readings."""
    rng = np.random.default_rng(SEED + 6)
    out = []
    for i, (dm, dh, b, f) in enumerate(READERS):
        if i == 3:
            a = sample()[2]
        else:
            n_c = calibration(rng, f)[2]
            rows = pairs(rng, b, dm, dh, f)
            a = analyse(b, [r[-1] for r in rows], n_c, dh, 0.07 * dh)
        out.append(dict(a, d_map=dm, d_hill=dh, b=b))
    return out


# A1 chapter 6, sections 05 and 07 (part C) ----------------------------------------------------------------------
# The stars of data/A1/nearby-stars: the 10 parsec sample (Reyle et al. 2021, refs/reyle2021.yaml), J2000, and the
# Hipparcos parallaxes of the bright stars, of Orion and of the Big Dipper (van Leeuwen 2007; ESA 1997). The
# parallaxes are in milliarcseconds (mas) in the files and the distances in parsecs here: d = 1000/plx.
# The distance modulus is m - M = 5 log10(d / 10 pc) (eq:dst-distance-modulus), with no dimming by dust.

NEARBY = os.path.join(ROOT, "data", "A1", "nearby-stars", "extract", "nearby-stars.csv")
HIPPARCOS = os.path.join(ROOT, "data", "A1", "nearby-stars", "extract", "hipparcos-stars.csv")

# The absolute magnitude of the Sun in V: m_V = -26.76 at 1 au (sec:tel-magnitudes) and the modulus of 1 au,
# 5 log10(1 au / 10 pc) = -31.572 with 1 pc = 648000/pi au (IAU 2015 Resolution B2, refs/mamajek2015.yaml).
M_V_SUN_APPARENT = -26.76
AU_PER_PC = 648000 / math.pi


def modulus(d_pc: float) -> float:
    """m - M for a star at d_pc parsecs (eq:dst-distance-modulus)."""
    return 5 * math.log10(d_pc / 10)


M_V_SUN = M_V_SUN_APPARENT - modulus(1 / AU_PER_PC)
assert round(modulus(1 / AU_PER_PC), 3) == -31.572 and round(M_V_SUN, 2) == 4.81


def distance(plx_mas: float) -> float:
    """The distance in parsecs for a parallax in mas (eq:dst-parsec)."""
    return 1000 / plx_mas


def absolute(m: float, plx_mas: float) -> float:
    """M = m - 5 log10(d / 10 pc) for a parallax in mas."""
    return m - modulus(distance(plx_mas))


def nearby() -> list[dict]:
    """The 10 parsec sample: sys, name, common, type, ra_deg, dec_deg, plx_mas, e_plx_mas, plx_ref, vmag, gmag,
    sptype. type is * (a star), LM (a low-mass star), BD (a brown dwarf) or WD (a white dwarf), with ? when unsure.
    vmag is the empty string "" where the sample has no V."""
    return rows(NEARBY)


def hipparcos(group: str) -> list[dict]:
    """The Hipparcos stars of a group (bright, orion or dipper): hip, hd, name, ra_deg, dec_deg, plx_mas,
    e_plx_mas, vmag, sptype."""
    return [r for r in rows(HIPPARCOS) if r["group"] == group]


def hip_named(name: str) -> dict:
    for r in rows(HIPPARCOS):
        if r["name"] == name:
            return r
    raise KeyError(name)


def kind(r: dict) -> str:
    """The class of an object of the 10 parsec sample for the figures: "AK" (spectral types A to K), "M",
    "WD" (a white dwarf) or "BD" (a brown dwarf, spectral types L, T and Y). The prefixes sd (subdwarf) and d (dwarf)
    of a spectral type are dropped; a low-mass star (LM) with no spectral type counts as M."""
    t = r["type"].rstrip("?")
    if t in ("WD", "BD"):
        return t
    sp = str(r["sptype"]).removeprefix("sd").removeprefix("d")
    return "M" if sp.startswith("M") or (t == "LM" and not sp) else "AK"


# ICRS to galactic coordinates: the rotation matrix of the Hipparcos catalogue (ESA 1997, Volume 1, Section 1.5.3).
_G = ((-0.0548755604162154, -0.8734370902348850, -0.4838350155487132),
      (0.4941094278755837, -0.4448296299600112, 0.7469822444972189),
      (-0.8676661490190047, -0.1980763734312015, 0.4559837761750669))


def galactic(ra_deg: float, dec_deg: float) -> tuple[float, float]:
    """The galactic longitude l and latitude b in degrees of a direction given by its ICRS RA and Dec."""
    a, d = math.radians(ra_deg), math.radians(dec_deg)
    v = (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))
    x, y, z = (sum(g * vi for g, vi in zip(row, v)) for row in _G)
    return math.degrees(math.atan2(y, x)) % 360, math.degrees(math.asin(max(-1.0, min(1.0, z))))


_l, _b = galactic(266.40510, -28.936175)      # the galactic centre, Sgr A*
assert min(_l, 360 - _l) < 0.1 and abs(_b) < 0.1
_l, _b = galactic(192.85948, 27.12825)        # the north galactic pole
assert _b > 89.99


def plane(r: dict) -> tuple[float, float, float]:
    """The place of a star in parsecs, (x, y, z): x towards the galactic centre, y towards l = 90 degrees and z
    towards the north galactic pole."""
    d = distance(r["plx_mas"])
    lon, lat = (math.radians(v) for v in galactic(r["ra_deg"], r["dec_deg"]))
    return d * math.cos(lat) * math.cos(lon), d * math.cos(lat) * math.sin(lon), d * math.sin(lat)


def d_range(plx_mas: float, e_plx_mas: float) -> tuple[float, float, float]:
    """The distance in parsecs and the distances at the parallax plus and minus its error, (d, d_near, d_far)."""
    return distance(plx_mas), distance(plx_mas + e_plx_mas), distance(plx_mas - e_plx_mas)


def bar(c, p, q, color="ink", cap: float = 3.0):
    """An error bar from the drawing point p to q, with a cap of cap points across each end."""
    c.path([p, q], color=color, width=style.CTRL)
    across = (q[1] - p[1], p[0] - q[0])
    for e in (p, q):
        c.tick(e, across, length=cap, color=color, width=style.CTRL)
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


def gaia_named() -> dict[str, dict]:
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
