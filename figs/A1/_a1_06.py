"""A1, Chapter 6: the shared code of the figures of Distances to the stars.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

import numpy as np
from phb.figlib import style

from _a1_01 import rows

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
