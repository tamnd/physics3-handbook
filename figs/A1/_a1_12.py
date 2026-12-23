"""A1, Chapter 12: the shared code of the figures of The Big Bang.

Each part of the chapter keeps its helpers in its own block below (figs/A1/_a1_12b.py holds those of part B).
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style, tint

from _a1_01 import not_to_scale, rows  # noqa: F401
from _a1_04 import legend  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "data", "A1")


# A1 chapter 12, sections 01 to 04 (part A) ----------------------------------------------------------------------
# The model of the chapter: a flat universe of radiation, matter and a cosmological constant with the parameters of
# Planck 2018 (planck2020, Table 2, rounded): H0 = 67.4 km/s/Mpc, Omega_m = 0.315, Omega_Lambda = 0.685, and the
# radiation (photons and three kinds of neutrino counted as massless) Omega_r = 9.1e-5. T0 = 2.7255 K (fixsen2009).
# The radiation is taken as one fluid with constant Omega_r back to the first second; that leaves out the heating of
# the photons by the annihilation of electrons and positrons near 1e10 K, in the first ten seconds or so, so the line
# is only a sketch there. After it the model holds: T = 1e9 K comes at 178 s, about 3 minutes.
#
#   hubble(a)          H(a) in 1/s: H0 sqrt(Omega_r a^-4 + Omega_m a^-3 + Omega_Lambda)
#   age(a)             the time t(a) in seconds since a = 0, from the Friedmann equation dt = da / (a H)
#   a_at(t)            the scale factor at the time t (seconds), the inverse of age
#   comoving(a)        the distance today (m) to light sent out at a: c * integral of da / (a^2 H) from a to 1
#   temperature(a)     T0 / a in K
#   saha(T, eta)       the ionized share of hydrogen in equilibrium (Saha), for the baryon to photon ratio eta
#   planck_lambda(lam, T)   B_lambda in W m^-3 sr^-1;  planck_nu(nu, T)  B_nu in W m^-2 Hz^-1 sr^-1
H_SI, K_SI, C_SI = 6.62607015e-34, 1.380649e-23, 299792458.0   # SI 2019, exact
HBAR = H_SI / (2 * math.pi)
M_E = 9.1093837015e-31        # kg, the mass of the electron (CODATA 2018)
EV = 1.602176634e-19          # J
Q_H = 13.605693 * EV          # the energy that frees the electron of hydrogen from its ground state
ZETA3 = 1.2020569031595942

H0_KMS = 67.4
OMEGA_M, OMEGA_L, OMEGA_R = 0.315, 0.685, 9.1e-5
T0 = 2.7255                   # K
MPC = 3.0856775814913673e22   # m
YEAR = 365.25 * 86400         # s, the Julian year
GYR = 1e9 * YEAR
LY = C_SI * YEAR
H0 = H0_KMS * 1e3 / MPC       # 1/s
ETA = 6.1e-10                 # the baryon to photon ratio (planck2020: Omega_b h^2 = 0.0224 gives 6.1e-10)

_LNA = np.linspace(math.log(1e-14), math.log(10.0), 60001)


def hubble(a):
    """H(a) in 1/s."""
    a = np.asarray(a, float)
    return H0 * np.sqrt(OMEGA_R / a ** 4 + OMEGA_M / a ** 3 + OMEGA_L)


def _age_table() -> np.ndarray:
    a = np.exp(_LNA)
    f = 1.0 / hubble(a)                           # dt / d ln a
    t = np.empty_like(a)
    t[0] = a[0] ** 2 / (2 * H0 * math.sqrt(OMEGA_R))   # radiation only, below a = 1e-14
    h = _LNA[1] - _LNA[0]
    t[1:] = t[0] + np.cumsum(0.5 * h * (f[1:] + f[:-1]))
    return t


_T = _age_table()


def age(a):
    """The time t(a) in seconds since a = 0."""
    return np.exp(np.interp(np.log(a), _LNA, np.log(_T)))


def a_at(t):
    """The scale factor at the time t in seconds."""
    return np.exp(np.interp(np.log(t), np.log(_T), _LNA))


def comoving(a) -> float:
    """The distance today (m) to light sent out at the scale factor a: c times the integral of da / (a^2 H) from a
    to 1."""
    x = np.linspace(math.log(a), 0.0, 20001)
    f = 1.0 / (np.exp(x) * hubble(np.exp(x)))         # d chi / (c d ln a)
    return float(C_SI * np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def temperature(a):
    return T0 / np.asarray(a, float)


def a_equality() -> float:
    """The scale factor at which matter and radiation have the same density: Omega_r / Omega_m."""
    return OMEGA_R / OMEGA_M


def saha(t, eta: float = ETA):
    """The ionized share x of hydrogen at the temperature t (K) in Saha equilibrium, with all the baryons counted as
    hydrogen: x^2 / (1 - x) = (1 / n_b) (m_e k T / (2 pi hbar^2))^(3/2) exp(-Q / kT), n_b = eta n_gamma and
    n_gamma = (2 zeta(3) / pi^2) (k T / (hbar c))^3."""
    t = np.asarray(t, float)
    n_g = 2 * ZETA3 / math.pi ** 2 * (K_SI * t / (HBAR * C_SI)) ** 3
    s = (M_E * K_SI * t / (2 * math.pi * HBAR ** 2)) ** 1.5 * np.exp(-Q_H / (K_SI * t)) / (eta * n_g)
    return np.where(s > 1e12, 1.0, (np.sqrt(s * s + 4 * s) - s) / 2)


def saha_half(eta: float = ETA) -> float:
    """The temperature (K) at which Saha gives x = 1/2, by bisection."""
    lo, hi = 2000.0, 6000.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if saha(mid, eta) < 0.5 else (lo, mid)
    return (lo + hi) / 2


def planck_lambda(lam, t):
    """B_lambda in W m^-3 sr^-1 at the wavelength lam (m)."""
    lam = np.asarray(lam, float)
    return 2 * H_SI * C_SI ** 2 / lam ** 5 / np.expm1(H_SI * C_SI / (lam * K_SI * t))


def planck_nu(nu, t):
    """B_nu in W m^-2 Hz^-1 sr^-1 at the frequency nu (Hz)."""
    nu = np.asarray(nu, float)
    return 2 * H_SI * nu ** 3 / C_SI ** 2 / np.expm1(H_SI * nu / (K_SI * t))


# ---------------------------------------------------------------------------------------------------------- maps
# The maps of data/A1/cmb-maps: a Mollweide grid of 240 x 120 cells of the whole sky in Galactic coordinates, l = 0
# in the middle and l growing to the left, and patches of 80 x 80 cells. A file has lines "row,first_col,hex", two
# hexadecimal digits a cell; a cell not in the file is outside the map (or in the Galaxy cut). See the fetch.py there.
MAPS = os.path.join(DATA, "cmb-maps", "extract")
GW, GH = 240, 120


def grid(name: str, shape=(GH, GW)) -> np.ndarray:
    """The cells of extract/<name>.csv as an array of 0 to 255, with -1 where there is no cell."""
    g = np.full(shape, -1, int)
    with open(os.path.join(MAPS, name + ".csv")) as f:
        for line in f:
            if line.startswith("#") or not line.strip() or line.startswith("row"):
                continue
            j, i, hx = line.strip().split(",")
            j, i = int(j), int(i)
            vals = [int(hx[k:k + 2], 16) for k in range(0, len(hx), 2)]
            g[j, i:i + len(vals)] = vals
    return g


def images() -> dict[str, dict]:
    """The rows of extract/images.csv, by file name."""
    return {r["file"]: r for r in rows(os.path.join(MAPS, "images.csv"))}


def mollweide(l_deg, b_deg) -> tuple[np.ndarray, np.ndarray]:
    """The Mollweide plane (x in -2 sqrt 2 .. 2 sqrt 2, y in -sqrt 2 .. sqrt 2) of the Galactic (l, b) in degrees,
    l = 0 in the middle and l growing to the left."""
    lon = (np.asarray(l_deg, float) + 180) % 360 - 180
    phi = np.radians(np.asarray(b_deg, float))
    th = phi.copy()
    for _ in range(50):
        d = (2 * th + np.sin(2 * th) - math.pi * np.sin(phi)) / (2 + 2 * np.cos(2 * th) + 1e-300)
        th = th - d
    r2 = math.sqrt(2)
    return -2 * r2 / math.pi * np.radians(lon) * np.cos(th), r2 * np.sin(th)


def cell_lb(j, i) -> tuple[np.ndarray, np.ndarray]:
    """The Galactic (l, b) in degrees of the centre of cell (j, i) of the Mollweide grid (inverse projection)."""
    r2 = math.sqrt(2)
    x = ((np.asarray(i, float) + 0.5) / (GW / 2) - 1) * 2 * r2
    y = (1 - (np.asarray(j, float) + 0.5) / (GH / 2)) * r2
    th = np.arcsin(np.clip(y / r2, -1, 1))
    b = np.degrees(np.arcsin(np.clip((2 * th + np.sin(2 * th)) / math.pi, -1, 1)))
    lon = -math.pi * x / (2 * r2 * np.cos(th))
    return np.degrees(lon) % 360, b


def diverging(n: int) -> list[str]:
    """2 n + 1 fills from deep blue (series1, cold) through white to deep amber (series2, hot)."""
    ks = np.linspace(0.08, 0.86, n)
    return [tint("series1", k) for k in ks] + ["white"] + [tint("series2", k) for k in ks[::-1]]


def _runs(levels: np.ndarray):
    """The runs of equal level along each row: (row, first column, last column, level), for the levels of 0 and up
    (the same as runs of _a1_09.py, copied here so that this file does not import chapter 9)."""
    out = []
    for j, row in enumerate(levels):
        i, n = 0, len(row)
        while i < n:
            e = i
            while e + 1 < n and row[e + 1] == row[i]:
                e += 1
            if row[i] >= 0:
                out.append((j, i, e, int(row[i])))
            i = e + 1
    return out


def draw_cells(c, levels: np.ndarray, fills, x0: float, y0: float, step: float, skip: int | None = None):
    """Draw an array of levels (-1 for no cell) as runs of filled rectangles: cell (j, i) covers the square from
    (x0 + i step, y0 - j step) to the right and down, filled with fills[level]. Each run reaches a little to the right
    and below, under the next one, so that no white seam shows. Cells of the level `skip` are not drawn."""
    for j, i, e, s in _runs(levels):
        if s == skip:
            continue
        top = y0 - j * step
        a, b = x0 + i * step, x0 + (e + 1) * step + 0.3 * step
        c.polygon([(a, top - 1.3 * step), (b, top - 1.3 * step), (b, top), (a, top)], fill=fills[s], color=None)


def ellipse(n: int = 241) -> np.ndarray:
    """The edge of the Mollweide map in its plane."""
    t = np.linspace(0, 2 * math.pi, n)
    return np.stack([2 * math.sqrt(2) * np.cos(t), math.sqrt(2) * np.sin(t)], axis=1)


def mask_outside(c, cx: float, sc: float, pad: float):
    """Paint white the band of width pad around the oval of centre (cx, 0) and scale sc, so that the cells that
    stick out of the oval are hidden. The shape is the box run one way and the oval run back the other way, so
    the inside of the oval is left out of the fill."""
    a, b = 2 * math.sqrt(2) * sc + pad, math.sqrt(2) * sc + pad
    box = [(cx + a, 0.0), (cx + a, b), (cx - a, b), (cx - a, -b), (cx + a, -b), (cx + a, 0.0)]
    oval = [(cx + sc * x, sc * y) for x, y in ellipse()[::-1]]
    c.polygon(box + oval, fill="white", color=None)


def colour_key(c, x0: float, y0: float, w: float, h: float, fills, edge: str = "ink"):
    """A horizontal key of the fills from x0 to x0 + w, height h, bottom at y0."""
    n = len(fills)
    for k, f in enumerate(fills):
        a, b = x0 + k * w / n, x0 + (k + 1) * w / n
        c.polygon([(a, y0), (min(b + 0.02 * w / n, x0 + w), y0), (min(b + 0.02 * w / n, x0 + w), y0 + h),
                   (a, y0 + h)], fill=f, color=None)
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color=edge, width=style.AXIS)


# The colours of the Planck image of ESA (extract/planck-colours.csv: a chain of 60 colours from cold to hot), and
# the maps in microkelvin. The Planck image has no scale: images.csv gives the fit of its value g to the WMAP map,
# T = a + b g (uK), which the figures use as an approximate scale. WMAP: T = 3 (g - 128); COBE: T = g - 128.
def esa_fills(n: int) -> list[str]:
    """n colours of the chain of ESA, evenly spaced from the coldest to the hottest, as "#RRGGBB"."""
    chain = [(int(r["r"]), int(r["g"]), int(r["b"])) for r in rows(os.path.join(MAPS, "planck-colours.csv"))]
    assert len(chain) == 60
    return ["#%02X%02X%02X" % chain[round(k * 59 / (n - 1))] for k in range(n)]


def planck_scale() -> tuple[float, float]:
    """(a, b) of the approximate scale T = a + b g of the Planck image, in uK, from images.csv."""
    import re
    m = re.search(r"T = (-?[\d.]+) \+ ([\d.]+) g uK", images()["planck-mollweide.csv"]["coding"])
    return float(m.group(1)), float(m.group(2))


def microkelvin(name: str, shape=(GH, GW)) -> np.ndarray:
    """The grid extract/<name>.csv in uK, NaN where there is no cell."""
    g = grid(name, shape).astype(float)
    g[g < 0] = np.nan
    if name.startswith("planck"):
        a, b = planck_scale()
        return a + b * g
    return 3 * (g - 128) if name.startswith("wmap") else g - 128


def coarser(t: np.ndarray, k: int = 2) -> np.ndarray:
    """The mean of each k x k block of cells (NaN left out; NaN if the block has no cell)."""
    h, w = t.shape[0] // k, t.shape[1] // k
    b = t[:h * k, :w * k].reshape(h, k, w, k)
    n = np.sum(~np.isnan(b), axis=(1, 3))
    tot = np.nansum(b, axis=(1, 3))
    return np.where(n > 0, tot / np.maximum(n, 1), np.nan)


def _overlap(n_old: int, n_new: int) -> np.ndarray:
    """The share of each old cell (columns) that falls in each new cell (rows), for two even grids over one span."""
    e_old, e_new = np.linspace(0, 1, n_old + 1), np.linspace(0, 1, n_new + 1)
    lo = np.maximum(e_new[:-1, None], e_old[None, :-1])
    hi = np.minimum(e_new[1:, None], e_old[None, 1:])
    return np.clip(hi - lo, 0, None) * n_old


def rebin(t: np.ndarray, shape) -> np.ndarray:
    """The image t on a coarser grid of the given shape, each new cell the area-weighted mean of the old cells under
    it (NaN left out); NaN where less than half of the new cell has data."""
    r, k = _overlap(t.shape[0], shape[0]), _overlap(t.shape[1], shape[1])
    ok = ~np.isnan(t)
    num = r @ np.where(ok, t, 0.0) @ k.T
    den = r @ ok.astype(float) @ k.T
    full = r.sum(axis=1)[:, None] * k.sum(axis=1)[None, :]
    return np.where(den > 0.5 * full, num / np.maximum(den, 1e-12), np.nan)


def bands(t: np.ndarray, width: float, n: int) -> np.ndarray:
    """The level 0 .. n - 1 of each cell, bands of `width` uK with the middle one centred on 0; -1 for NaN."""
    lev = np.clip(np.rint(np.nan_to_num(t) / width) + n // 2, 0, n - 1).astype(int)
    return np.where(np.isnan(t), -1, lev)


# A1 chapter 12, the FIRAS lab (section 07) ------------------------------------------------------------------------
# The 43 points of data/A1/cobe-firas (Table 4 of fixsen1996, from NASA LAMBDA) and the least-squares fit of the
# Planck law B_nu(T) to them with T the only free value (the amplitude fixed at 1) and the 1-sigma errors of the table
# (diagonal only).  chi2(T) = sum ((I_i - B_nu(nu_i, T)) / sigma_i)^2 is found by Gauss-Newton steps, with dB/dT
# exact; sigma_T = 1 / sqrt(sum (dB/dT / sigma)^2), the half width of chi2 <= chi2_min + 1.
#
#   firas()            the table as (k in cm^-1, I in MJy/sr, sigma in MJy/sr)
#   firas_bnu(k, T)    B_nu in MJy/sr at the wavenumber k (cm^-1)
#   firas_chi2(T)      chi2 of the 43 points at the temperature T
#   firas_fit()        (T_best, sigma_T, chi2_min)
GHZ_PER_CM = C_SI * 100 / 1e9                     # 29.9792458 GHz per cm^-1


def firas():
    """The 43 FIRAS points: wavenumber (cm^-1), intensity (MJy/sr) and its 1-sigma error (MJy/sr)."""
    with open(os.path.join(DATA, "cobe-firas", "extract", "firas-monopole.csv"), newline="") as f:
        rows_ = list(csv.DictReader(line for line in f if not line.startswith("#")))
    k = np.array([float(r["wavenumber_per_cm"]) for r in rows_])
    i = np.array([float(r["intensity_MJy_sr"]) for r in rows_])
    sig = np.array([float(r["sigma_kJy_sr"]) for r in rows_]) / 1000
    return k, i, sig


def firas_bnu(k, t):
    """B_nu at the temperature t in MJy/sr, at the wavenumber k in cm^-1."""
    return planck_nu(np.asarray(k, float) * GHZ_PER_CM * 1e9, t) / 1e-20


def firas_chi2(t) -> float:
    """chi2 of the 43 FIRAS points against B_nu(t)."""
    k, i, sig = firas()
    return float(np.sum(((i - firas_bnu(k, t)) / sig) ** 2))


def firas_fit():
    """The least-squares temperature of the 43 FIRAS points: (T_best, sigma_T, chi2_min), T in K."""
    k, i, sig = firas()
    t = 2.7
    for _ in range(30):
        b = firas_bnu(k, t)
        x = H_SI * k * GHZ_PER_CM * 1e9 / (K_SI * t)
        db = b * x / -np.expm1(-x) / t                # dB/dT
        step = np.sum((i - b) * db / sig ** 2) / np.sum((db / sig) ** 2)
        t += step
        if abs(step) < 1e-12:
            break
    x = H_SI * k * GHZ_PER_CM * 1e9 / (K_SI * t)
    db = firas_bnu(k, t) * x / -np.expm1(-x) / t
    return t, float(1 / np.sqrt(np.sum((db / sig) ** 2))), firas_chi2(t)


# A1 chapter 12, the supernovae (section 06 and the exercises) -----------------------------------------------------
# The luminosity distance d_L = (c/H0) D(z) of a Friedmann universe of matter Omega_m, a cosmological constant
# Omega_L and curvature Omega_k = 1 - Omega_m - Omega_L (radiation left out, as it is below 1e-4 at these z):
#   D(z) = (1 + z) S(integral from 0 to z of dz' / E(z')),  E(z)^2 = Omega_m (1+z)^3 + Omega_k (1+z)^2 + Omega_L,
# with S(x) = sinh(sqrt(Omega_k) x) / sqrt(Omega_k) for an open universe, sin for a closed one, x for a flat one.
# The empty universe (0, 0) gives D = z (1 + z/2) and matter only (1, 0) D = 2 (1 + z)(1 - 1/sqrt(1 + z)).
#
#   lum_distance(z, om, ol)      D(z), d_L in units of c/H0 (Gauss-Legendre, 64 nodes)
#   dist_modulus(z, om, ol, h0)  5 log10(d_L / 10 pc) for H0 = h0 km/s/Mpc
C_KMS = C_SI / 1000


def lum_distance(z, om: float, ol: float):
    """d_L in units of c/H0 at the redshift z (a number or an array)."""
    x, w = np.polynomial.legendre.leggauss(64)
    zz = np.atleast_1d(np.asarray(z, float))
    zp = 0.5 * zz[:, None] * (x[None, :] + 1)
    ok = 1 - om - ol
    e = np.sqrt(om * (1 + zp) ** 3 + ok * (1 + zp) ** 2 + ol)
    dc = 0.5 * zz * np.sum(w[None, :] / e, axis=1)
    if ok > 1e-9:
        dm = np.sinh(math.sqrt(ok) * dc) / math.sqrt(ok)
    elif ok < -1e-9:
        dm = np.sin(math.sqrt(-ok) * dc) / math.sqrt(-ok)
    else:
        dm = dc
    d = (1 + zz) * dm
    return d if np.ndim(z) else float(d[0])


def dist_modulus(z, om: float, ol: float, h0: float = 67.4):
    """The distance modulus 5 log10(d_L / 10 pc) for H0 = h0 km/s/Mpc."""
    return 5 * np.log10(C_KMS / h0 * 1e6 * lum_distance(z, om, ol)) - 5
