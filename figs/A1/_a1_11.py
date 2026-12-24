"""A1, Chapter 11: the shared code of the figures of Galaxies and the Hubble law.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

import numpy as np

from _a1_01 import rows  # noqa: F401
from _a1_06 import modulus  # noqa: F401
from _a1_09 import negative, shrink  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "data", "A1")


# A1 chapter 11, sections 01 to 03 (part A) -----------------------------------------------------------------------
LY_PER_PC = 3.2616           # light-years in a parsec (sec:dst-parsec)
R_V = 3.1                    # A_V = R_V E(B-V), the mean law of the dust of the Galaxy
LAW = (-3.96, -2.42)         # M_V = a + b (log10 P - 1), the fit of pl_fit() as the text rounds it
LAW_CRA = (-4.377, -2.553)   # the same law of Cruz Reyes and Anderson (2023), Table 11 (cruzreyes2023)


def distance(m: float, mabs: float) -> float:
    """The distance in parsecs from m - M (eq:dst-distance-modulus), with no dust."""
    return 10 ** ((m - mabs + 5) / 5)


def law(p: float, coef=LAW) -> float:
    """M_V of a Cepheid of period p days by the law coef = (a, b)."""
    return coef[0] + coef[1] * (math.log10(p) - 1)


# The images of data/A1/jwst-smacs0723: Webb's First Deep Field, SMACS 0723 (esawebb2022smacs), as grey grids of 0
# to 255, row 0 at the top.
SMACS = os.path.join(DATA, "jwst-smacs0723", "extract")


def smacs_info(name: str) -> dict:
    """The row of images.csv for the grid `name`: its size, scale, north angle and the place of galaxy 4590."""
    for r in rows(os.path.join(SMACS, "images.csv")):
        if r["file"] == name:
            return r
    raise KeyError(name)


def smacs(name: str) -> np.ndarray:
    """The grey grid `name` (as smacs0723-weic2209a.csv) as an array of 0 to 255, row 0 at the top."""
    info = smacs_info(name)
    img = np.zeros((int(info["grid_h"]), int(info["grid_w"])), dtype=float)
    with open(os.path.join(SMACS, name), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("row"):
                continue
            r, c0, h = line.strip().split(",")
            v = list(bytes.fromhex(h))
            img[int(r), int(c0): int(c0) + len(v)] = v
    return img


# Leavitt's 25 Cepheids of the Small Magellanic Cloud, Table I of Harvard Circular 173 (leavitt1912), as
# data/A1/leavitt1912 transcribes it: photographic magnitudes at maximum and minimum and the period in days.
def leavitt() -> list[dict]:
    return rows(os.path.join(DATA, "leavitt1912", "extract", "leavitt1912.csv"))


def leavitt_fit(col: str):
    """The straight line m = a + b log10 P through the magnitudes `col` (mag_max, mag_min or "mid", the mean of the
    two) by least squares: (a, b, rms)."""
    d = leavitt()
    x = np.array([math.log10(r["period_d"]) for r in d])
    if col == "mid":
        y = np.array([(r["mag_max"] + r["mag_min"]) / 2 for r in d])
    else:
        y = np.array([r[col] for r in d])
    b, a = np.polyfit(x, y, 1)
    return float(a), float(b), float(math.sqrt(np.mean((y - a - b * x) ** 2)))


# The Cepheids of the Galaxy with Gaia DR3 parallaxes (data/A1/cepheids-gaia): Cruz Reyes and Anderson (2023), with
# V and E(B-V) of Groenewegen (2018) (groenewegen2018) and the parallax errors of Gaia DR3 (vallenari2023).
CEPHEIDS = os.path.join(DATA, "cepheids-gaia", "extract")
PLX_SNR = 10                 # keep the stars whose parallax is at least ten times its error
SCATTER = 0.1                # mag, the width of the strip, added to the error of each star in the weights


def cepheids() -> list[dict]:
    """The stars of the fit: name, period P (days), x = log10 P - 1, M = V - R_V E(B-V) + 5 log10(plx / mas) - 10,
    and its error s = (5 / ln 10)(error of plx / plx), for the stars with plx / error >= PLX_SNR."""
    out = []
    for r in rows(os.path.join(CEPHEIDS, "cepheids-pl.csv")):
        p, e = r["plx_corr_mas"], r["e_plx_mas"]
        if p / e < PLX_SNR:
            continue
        out.append(dict(name=r["name"], P=r["period_d"], x=math.log10(r["period_d"]) - 1,
                        M=r["vmag"] - R_V * r["ebv"] + 5 * math.log10(p) - 10,
                        s=5 / math.log(10) * e / p, d=1000 / p))
    return out


def pl_fit():
    """The weighted straight line M = a + b x through cepheids(), with the weights 1 / (s^2 + SCATTER^2):
    (a, b, error of a, error of b, rms, number of stars)."""
    st = cepheids()
    x = np.array([s["x"] for s in st])
    y = np.array([s["M"] for s in st])
    w = np.array([1 / (s["s"] ** 2 + SCATTER ** 2) for s in st])
    A = np.vstack([np.ones_like(x), x]).T
    cov = np.linalg.inv(A.T @ (A * w[:, None]))
    a, b = cov @ (A.T @ (w * y))
    res = y - a - b * x
    return (float(a), float(b), float(math.sqrt(cov[0, 0])), float(math.sqrt(cov[1, 1])),
            float(math.sqrt(np.mean(res ** 2))), len(st))


def zlac():
    """The Gaia DR3 epoch photometry of Z Lac in G: times (days, JD - 2455197.5) and magnitudes, and the period PF
    of Gaia DR3 vari_cepheid in days."""
    d = rows(os.path.join(CEPHEIDS, "zlac-gaia-epochs.csv"))
    t = np.array([r["time_g"] for r in d if r["gmag"] != ""])
    g = np.array([r["gmag"] for r in d if r["gmag"] != ""])
    return t, g, 10.8862175749


def fold(t: np.ndarray, g: np.ndarray, period: float):
    """The phases (0 to 1) of the times t for the period, with phase 0 at the brightest point."""
    t0 = t[int(np.argmin(g))]
    return ((t - t0) / period) % 1.0


# The galaxies of the Local Group and around it, McConnachie (2012), data/A1/local-group (mcconnachie2012).
def local_group() -> list[dict]:
    return rows(os.path.join(DATA, "local-group", "extract", "local-group.csv"))


def galaxy(name: str) -> dict:
    for r in local_group():
        if r["name"] == name:
            return r
    raise KeyError(name)


def plane(r: dict):
    """The place of a galaxy seen from the north pole of the Galaxy, in kpc from the Sun: x towards the centre of the
    Galaxy (l = 0), y towards l = 90 degrees. The Sun is 8 kpc from the centre, less than a dot on a map of 1000 kpc,
    so the map puts the Galaxy at the Sun."""
    if r["d_kpc"] == "":
        return 0.0, 0.0
    l, b, d = math.radians(r["glon_deg"]), math.radians(r["glat_deg"]), r["d_kpc"]
    return d * math.cos(b) * math.cos(l), d * math.cos(b) * math.sin(l)


# The bright stars around Andromeda (data/A1/andromeda-field): the Bright Star Catalogue (hoffleit1991) and the places
# of four galaxies of McConnachie (2012).
def field() -> list[dict]:
    return rows(os.path.join(DATA, "andromeda-field", "extract", "andromeda-field.csv"))


def gnomonic(ra: float, dec: float, ra0: float, dec0: float):
    """The gnomonic projection of (ra, dec) about (ra0, dec0), in degrees near the centre, east to the left."""
    a, d, a0, d0 = map(math.radians, (ra, dec, ra0, dec0))
    cosc = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - a0)
    x = math.cos(d) * math.sin(a - a0) / cosc
    y = (math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - a0)) / cosc
    return -math.degrees(x), math.degrees(y)


# The SDSS slice (data/A1/sdss-slice): galaxies of the SDSS DR18 within 1.25 degrees of the equator (almeida2023).
def sdss() -> list[dict]:
    return rows(os.path.join(DATA, "sdss-slice", "extract", "sdss-slice.csv"))


# A1 chapter 11, sections 04 to 07 (part B) -----------------------------------------------------------------------
# Slipher's and Hubble's tables (data/A1/hubble1929), the same 24 objects in Cosmicflows-4 and the galaxies of CF4
# with a SN Ia distance (data/A1/cf4-hubble, tully2023), the values of H0 since 1927 (data/A1/h0-2022), the SDSS
# galaxies of lab:hub-sdss (data/A1/sdss-galaxies) and the light curves of the Carnegie Supernova Project
# (data/A1/csp-snia, krisciunas2017).
#
# The fits of the Hubble law are those of the sim hubblefit (sims/A1/hubblefit), read from its output files
# sims/A1/hubblefit/out/fits.csv, summary.json and residuals-<set>.csv. fit_origin() repeats its plain fit, a straight
# line through the origin, so that the figures can check the output against the data.

MPC_KM = 3.0857e19           # km in a megaparsec
YR_S = 3.15576e7             # s in a (Julian) year
C_KMS = 299792.458           # km/s, the speed of light
H_ALPHA = 656.28             # nm, H-alpha in air (sec:spc-doppler); the vacuum value is 656.46
SIM = os.path.join(ROOT, "sims", "A1", "hubblefit", "out")


def hubble_time(h0: float) -> float:
    """The Hubble time 1/H0 in billions of years, for H0 in km/s/Mpc."""
    return MPC_KM / h0 / YR_S / 1e9


def fit_origin(d, v):
    """The plain fit of hubblefit, v = H d through the origin: H = sum(d v) / sum(d^2), with the error
    s / sqrt(sum(d^2)), s^2 = sum(res^2) / (n - 1): (H, error, s)."""
    d, v = np.asarray(d, float), np.asarray(v, float)
    h = float((d * v).sum() / (d * d).sum())
    s = math.sqrt(float(((v - h * d) ** 2).sum()) / (len(d) - 1))
    return h, s / math.sqrt(float((d * d).sum())), s


def sim_fit(name: str, method: str, corrected: bool = False) -> dict:
    """The row of hubblefit's fits.csv for the set `name` and the method (plain or weighted): n, h, sigma_h, chi2,
    dof, rms_kms, pec_kms, hubble_time_gyr."""
    for r in rows(os.path.join(SIM, "fits.csv")):
        if r["set"] == name and r["method"] == method and r["corrected"] == str(corrected).lower():
            return r
    raise KeyError((name, method, corrected))


def sim_solar(name: str = "solar_hubble1929") -> dict:
    """Hubble's fit with the motion of the Sun, v = K d + X cos a cos d + Y sin a cos d + Z sin d, from hubblefit's
    summary.json: k, x, y, z, sigma (of the four), speed_kms, rms_kms."""
    import json
    with open(os.path.join(SIM, "summary.json"), encoding="utf-8") as fh:
        return json.load(fh)[name]


def sim_residuals(name: str) -> list[dict]:
    """hubblefit's residuals-<name>.csv: name, d_mpc, e_d_mpc, v_kms, e_v_kms, v_fit_kms, residual_kms, pull."""
    return rows(os.path.join(SIM, f"residuals-{name}.csv"))


def slipher() -> list[dict]:
    """Slipher's 25 spiral nebulae (Table I of slipher1917): ngc and v_kms."""
    return rows(os.path.join(DATA, "hubble1929", "extract", "slipher1917.csv"))


def hubble() -> list[dict]:
    """Hubble's 24 objects (Table 1 of hubble1929): object, r_mpc, v_kms and the magnitudes."""
    return rows(os.path.join(DATA, "hubble1929", "extract", "hubble1929.csv"))


def hubble_cf4() -> list[dict]:
    """The same 24 objects in Cosmicflows-4: object, pgc, d_mpc, e_d_mpc, methods, ra_deg, dec_deg."""
    return rows(os.path.join(DATA, "cf4-hubble", "extract", "hubble1929-cf4.csv"))


def cf4_snia() -> list[dict]:
    """The 988 galaxies of CF4 with a SN Ia distance below 400 Mpc: vcmb, d_mpc, e_d_mpc."""
    return rows(os.path.join(DATA, "cf4-hubble", "extract", "cf4-snia.csv"))


def cf4_methods() -> list[dict]:
    """The range of distance of each method of CF4: method, n, d_min, d_p05, d_med, d_p95, d_max (Mpc)."""
    return rows(os.path.join(DATA, "cf4-hubble", "extract", "cf4-methods.csv"))


def h0_values() -> list[dict]:
    """The values of H0 since 1927 (data/A1/h0-2022): year, h0, err, kind (ladder or cmb), ref."""
    return rows(os.path.join(DATA, "h0-2022", "extract", "h0.csv"))


def lab_galaxies() -> list[dict]:
    """The 11 SDSS galaxies of lab:hub-sdss: name, z_sdss, d_mpc, e_d_mpc, plate, mjd, fiber, ..."""
    return rows(os.path.join(DATA, "sdss-galaxies", "extract", "galaxies.csv"))


def csp() -> list[dict]:
    """The 11 normal SNe Ia of data/A1/csp-snia: sn, z, dm15_b, s_bv, bmax, bv_max."""
    return rows(os.path.join(DATA, "csp-snia", "extract", "snia.csv"))


def csp_nights() -> list[dict]:
    """The B and V magnitudes of the 11 SNe Ia night by night: sn, t_days (from B maximum), b, v."""
    return rows(os.path.join(DATA, "csp-snia", "extract", "snia-bv.csv"))


# The spectra of lab:hub-sdss. SDSS gives wavelengths in vacuum, so the lines at rest are the values in air of
# sec:spc-lines times 1.000277, the factor of that section: H-alpha 656.28 nm and H-beta 486.13 nm in air.
VAC = 1.000277
HA_VAC = H_ALPHA * VAC       # nm, 656.46
HB_VAC = 486.13 * VAC        # nm, 486.26


def lab_spectrum(g: dict):
    """The SDSS spectrum of the lab galaxy g (a row of lab_galaxies()): wavelength in nm (vacuum) and flux density in
    1e-17 erg/s/cm^2/Angstrom, as two arrays."""
    name = f"spec-{int(g['plate']):04d}-{int(g['mjd'])}-{int(g['fiber']):04d}.csv"
    s = rows(os.path.join(DATA, "sdss-galaxies", "extract", "spectra", name))
    return np.array([r["wave_a"] / 10 for r in s]), np.array([r["flux"] for r in s])


def line_centre(w, f, guess: float, half: float = 0.6) -> float:
    """The centre of an emission line near `guess` (nm): the brightest pixel within 2.5 nm, then the mean wavelength
    weighted by the flux above the continuum within `half` nm of it. The continuum is the median from 12 to 6 nm
    to the blue of the guess."""
    near = (w > guess - 2.5) & (w < guess + 2.5)
    k = int(np.argmax(np.where(near, f, -np.inf)))
    cont = float(np.median(f[(w > guess - 12) & (w < guess - 6)]))
    win = (w > w[k] - half) & (w < w[k] + half)
    return float(np.sum((f[win] - cont) * w[win]) / np.sum(f[win] - cont))
