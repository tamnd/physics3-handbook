"""A1, Chapter 12: the shared code of the figures of The Big Bang, sections 01 to 04 (part B of the helpers).

The model of the chapter is the flat model of Planck 2018 results VI (planck2020, Table 2): H0 = 67.4 km/s/Mpc,
Omega_m = 0.315, and radiation (photons and three kinds of neutrino) Omega_r = 9.1e-5, with T0 = 2.7255 K for the
photons (fixsen2009). Omega_Lambda = 1 - Omega_m - Omega_r = 0.685 keeps the model flat. The Friedmann equation is
H(a)^2 = H0^2 E(a)^2 with
    E(a)^2 = Omega_r a^-4 + Omega_m a^-3 + Omega_k a^-2 + Omega_Lambda,  Omega_k = 1 - Omega_r - Omega_m - Omega_Lambda,
so that the time since the Big Bang is t(a) = (1/H0) integral from 0 to a of da' / (a' E(a')), and the comoving
distance of a source seen at a = 1/(1 + z) is (c/H0) integral from a to 1 of da' / (a'^2 E(a')). The integrals are
done by Gauss-Legendre quadrature with 400 nodes in s, a' = a s (2 - s), which keeps the integrand smooth at a' = 0
and at the top of a closed universe, where E = 0.

Units: Gyr, Gly (a light-year of the Julian year, so that c = 1 Gly/Gyr) and Mpc.
"""

import math

import numpy as np

C_KMS = 299792.458                       # km/s
MPC_KM = 3.0856775814913673e19           # km in a megaparsec (IAU 2012)
GYR_S = 3.15576e16                       # s in a billion Julian years
LY_M = 9.4607304725808e15                # m in a light-year
MPC_M = MPC_KM * 1e3
YR_S = GYR_S / 1e9

H0 = 67.4                                # km/s/Mpc, planck2020
H0_GYR = H0 / MPC_KM * GYR_S             # 1/Gyr
T_HUBBLE = 1 / H0_GYR                    # Gyr: 1/H0
D_HUBBLE = T_HUBBLE                      # Gly: c/H0, with c = 1 Gly/Gyr
OM = 0.315
T0 = 2.7255                              # K, fixsen2009
OR = 9.1e-5                              # photons and neutrinos, planck2020
OL = 1 - OM - OR

PLANCK = (OM, OL, OR)                    # (Omega_m, Omega_Lambda, Omega_r)
MATTER = (1.0, 0.0, 0.0)                 # Einstein-de Sitter: a = (t / t0)^(2/3)
EMPTY = (0.0, 0.0, 0.0)                  # the Milne model: a = H0 t
CLOSED = (2.0, 0.0, 0.0)                 # closed, matter only, recollapses

_S, _W = np.polynomial.legendre.leggauss(400)
_S, _W = 0.5 * (_S + 1), 0.5 * _W


def e2a4(a, model):
    """a^4 E(a)^2 = Omega_r + Omega_m a + Omega_k a^2 + Omega_Lambda a^4, finite at a = 0."""
    om, ol, orad = model
    ok = 1 - om - ol - orad
    return orad + om * a + ok * a ** 2 + ol * a ** 4


def a_max(model) -> float:
    """The largest a of a model that turns back (the root of E = 0), else inf."""
    om, ol, orad = model
    if ol == 0 and orad == 0 and om > 1:
        return om / (om - 1)
    return math.inf


def time(a: float, model) -> float:
    """The time in Gyr from the Big Bang to the scale factor a, on the way out."""
    if a <= 0:
        return 0.0
    x = a * _S * (2 - _S)
    dx = a * 2 * (1 - _S)
    f = x / np.sqrt(np.maximum(e2a4(x, model), 1e-300))
    return float(T_HUBBLE * np.sum(_W * f * dx))


def age(model) -> float:
    """The age today (a = 1) in Gyr."""
    return time(1.0, model)


def history(model, t_end: float, n: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """(t, a) from the Big Bang to t_end Gyr, or to the crunch of a closed model if it comes first: the times of a
    grid of a on the way out, and for a closed model the mirror image after the top, t -> 2 t_top - t."""
    top = a_max(model)
    a_hi = top if math.isfinite(top) else 50.0
    aa = a_hi * (1 - (1 - np.linspace(0, 1, n)) ** 2) if math.isfinite(top) else np.geomspace(1e-4, a_hi, n)
    tt = np.array([time(x, model) for x in aa])
    if math.isfinite(top):
        t_top = tt[-1]
        tt = np.concatenate([tt, 2 * t_top - tt[-2::-1]])
        aa = np.concatenate([aa, aa[-2::-1]])
    keep = tt <= t_end
    return tt[keep], aa[keep]


def comoving(a: float, model=PLANCK) -> float:
    """The comoving distance in Gly (the distance now) of a source whose light left at the scale factor a."""
    x = a + (1 - a) * _S
    return float(D_HUBBLE * np.sum(_W * (1 - a) / np.sqrt(e2a4(x, model))))


def lookback(a: float, model=PLANCK) -> float:
    """The time in Gyr since the light of a source seen at the scale factor a left it."""
    return age(model) - time(a, model)


# The Olbers estimate of section 01 (the numbers of the text). One star like the Sun in each cube 4000 light-years on
# a side, n = 1 / (4000 ly)^3 = 1.85e-59 per m^3 = 5.4e8 per cubic megaparsec: an order of magnitude, about 1e11
# stars in a galaxy like the Milky Way and about 0.005 such galaxies in each cubic megaparsec. R_SUN is the nominal
# radius of IAU 2015 Resolution B3 (prsa2016). A line of sight meets a star after a mean free path
# lambda = 1 / (n pi R^2) = 3.56e40 m = 3.8e24 ly; in a universe of age t it reaches ct, and the fraction of the sky
# covered by stars is
# f = 1 - exp(-ct / lambda) = 1 - exp(-t / t_cover), with t_cover = lambda / c = 3.8e24 yr. A sky covered by
# surfaces as bright as the Sun's gives 4 pi / (pi (R_sun / au)^2) = 185 000 times the light of the Sun.
SPACING_LY = 4000.0                      # ly: one star in each cube of this side
R_SUN = 6.957e8                          # m
AU = 1.495978707e11                      # m
N_SI = 1 / (SPACING_LY * LY_M) ** 3      # per m^3
N_MPC = N_SI * MPC_M ** 3                # per Mpc^3
LAMBDA_M = 1 / (N_SI * math.pi * R_SUN ** 2)
LAMBDA_LY = LAMBDA_M / LY_M
T_COVER = LAMBDA_LY                      # yr: lambda / c
SUN_SKY = math.pi * (R_SUN / AU) ** 2    # sr: the solid angle of the Sun from the Earth
SKY_OVER_SUN = 4 * math.pi / SUN_SKY     # the light of a full sky of suns over the light of the Sun


def covered(t_yr: float) -> float:
    """The fraction of the sky covered by stars in a universe of stars of age t_yr years."""
    return -math.expm1(-t_yr / T_COVER)


assert abs(H0_GYR - 0.068931) < 1e-6 and abs(T_HUBBLE - 14.507) < 0.001
assert abs(OL - 0.685) < 0.0005
assert abs(N_SI - 1.845e-59) < 0.001e-59 and abs(N_MPC - 5.42e8) < 0.01e8 and abs(LAMBDA_M - 3.564e40) < 0.001e40
assert abs(T_COVER - 3.77e24) < 0.01e24 and abs(covered(1e10) - 2.65e-15) < 0.01e-15
assert abs(SKY_OVER_SUN - 1.850e5) < 0.001e5


# The forest of fig:bbg-forest, the Olbers argument in two dimensions: trunks of radius FOREST_R (m) with their centres
# at random, FOREST_N per square metre, over a square of side 2 FOREST_HALF around the observer, with no trunk within
# FOREST_CLEAR of the observer. A line of sight meets a trunk when its centre lies within FOREST_R of the line, so the
# mean free path is 1 / (n 2R) = 2.5 m.
FOREST_N, FOREST_R, FOREST_HALF, FOREST_CLEAR = 1.0, 0.2, 30.0, 0.6
FOREST_LAMBDA = 1 / (FOREST_N * 2 * FOREST_R)


def forest(seed: int) -> np.ndarray:
    """The centres of the trunks, an (n, 2) array, for a seed of the random numbers."""
    rng = np.random.default_rng(seed)
    n = rng.poisson(FOREST_N * (2 * FOREST_HALF) ** 2)
    p = rng.uniform(-FOREST_HALF, FOREST_HALF, (n, 2))
    return p[np.hypot(p[:, 0], p[:, 1]) > FOREST_CLEAR + FOREST_R]


def sight(trunks: np.ndarray, angle: float) -> float:
    """The length (m) of the line of sight from the observer in the direction angle (radians) to the first trunk."""
    u = np.array([math.cos(angle), math.sin(angle)])
    s = trunks @ u                                   # the distance along the line to the foot of each centre
    d2 = np.sum(trunks ** 2, axis=1) - s ** 2        # the square of the distance of each centre from the line
    near = (s > 0) & (d2 < FOREST_R ** 2)
    if not near.any():
        return math.inf
    return float(np.min(s[near] - np.sqrt(FOREST_R ** 2 - d2[near])))
