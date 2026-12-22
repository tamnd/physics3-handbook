"""A1, Chapter 6: the shared code of the figures of Distances to the stars.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

from phb.figlib import style

from _a1_01 import rows

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))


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
