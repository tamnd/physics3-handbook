"""F1, Chapter 10: the shared numbers of the figures of self-similar solutions.

The profiles of diffusion are the solutions erfc and Gauss of the diffusion equation, and the steak is the series of
B1 Chapter 6. The walkers are simulated here with a fixed seed, as the text says. The blast wave is the solution of
Sedov in the parametric form of Kamm and Timmes (2007), for a point release in a uniform gas; its energy integral is
computed here and gives the constant xi0 of the law of the radius. The Trinity radii come from data/F1/taylor-trinity
through _f1_05. The asserts hold the numbers of the text.
"""

from __future__ import annotations

import math
import random

from _f1_04 import fit
from _f1_05 import KT, RHO0, SELBY_ERR, SELBY_KT, TAYLOR_KT, TRINITY

LN10 = math.log(10)


def lg(x: float) -> float:
    return math.log10(x)


# ------------------------------------------------------------------------------------------ a face held at a step
def erfc_inv(y: float) -> float:
    """The x with erfc(x) = y, for 0 < y < 2, by bisection."""
    lo, hi = -6.0, 6.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if math.erfc(mid) > y:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def step_profile(eta: float) -> float:
    """The part c/c_s of the step at the similarity variable eta = x / sqrt(D t), face held at c_s from t = 0."""
    return math.erfc(eta / 2)


ETA_HALF = 2 * erfc_inv(0.5)                       # the level 1/2 sits at x = 0.954 sqrt(D t)
assert abs(ETA_HALF - 0.9539) < 5e-5

D_SMALL = 1e-9                                     # m^2/s, a small molecule in water, the round value of the text
SUGAR_T = (1, 4, 16, 64)                           # h, the four times of the profiles


def sugar_half(t_h: float) -> float:
    """The height in mm of the level 1/2 above the sugar at t_h hours."""
    return ETA_HALF * math.sqrt(D_SMALL * t_h * 3600) * 1e3


assert [round(sugar_half(t), 2) for t in SUGAR_T] == [1.81, 3.62, 7.24, 14.48]


# ------------------------------------------------------------------------------------------ a point release
def gauss(x: float, t: float, d: float = 1.0, m: float = 1.0) -> float:
    """The amount per unit length at x and t from the amount m released at x = 0 at t = 0."""
    return m / math.sqrt(4 * math.pi * d * t) * math.exp(-x * x / (4 * d * t))


def width(t: float, d: float) -> float:
    """The standard deviation sqrt(2 D t) of the Gaussian."""
    return math.sqrt(2 * d * t)


INK = {t: width(t, D_SMALL) * 1e3 for t in (60, 3600, 86400)}          # mm after a minute, an hour, a day
assert abs(INK[3600] - 2.68) < 5e-3 and abs(INK[60] - 0.346) < 5e-4 and abs(INK[86400] - 13.1) < 0.05
YEARS_1M = 1.0 / (2 * D_SMALL) / 3.156e7                               # sigma = 1 m, in years
assert abs(YEARS_1M - 15.8) < 0.05

# ------------------------------------------------------------------------------------------ the steak
D_STEAK = 1.4e-7                                   # m^2/s, food near water (B1 Chapter 6)
STEAK_L = 0.030                                    # m, the thickness
STEAK_MIN = (1, 3, 10, 30)                         # minutes of the profiles


def steak_series(x: float, t: float) -> float:
    """The part theta of the step still to come at x from the centre, both faces held from t = 0 (B1 Chapter 6)."""
    s = 0.0
    for n in range(200):
        k = 2 * n + 1
        s += 4 * (-1) ** n / (k * math.pi) * math.cos(k * math.pi * x / STEAK_L) * math.exp(
            -k * k * math.pi ** 2 * D_STEAK * t / STEAK_L ** 2)
    return s


def steak_fronts(x: float, t: float) -> float:
    """theta from the sum of two fronts, one from each face, each the self-similar erfc of a half space."""
    a = STEAK_L / 2 - x
    b = STEAK_L / 2 + x
    return 1 - math.erfc(a / (2 * math.sqrt(D_STEAK * t))) - math.erfc(b / (2 * math.sqrt(D_STEAK * t)))


ETA_C = 2 * erfc_inv(0.25)                         # the centre gets half of the step: 2 erfc(eta/2) = 1/2
STEAK_HALF = (STEAK_L / 2) ** 2 / (D_STEAK * ETA_C ** 2)              # s
STEAK_SCALE = (STEAK_L / 2) ** 2 / D_STEAK                           # s
assert abs(ETA_C - 1.6268) < 5e-4 and abs(STEAK_HALF / 60 - 10.1) < 0.05 and abs(STEAK_SCALE / 60 - 26.8) < 0.05
assert abs(steak_series(0, STEAK_HALF) - 0.5) < 2e-3
ETA_10 = 2 * erfc_inv(0.05)                        # the centre gets a tenth of the step
STEAK_TENTH = (STEAK_L / 2) ** 2 / (D_STEAK * ETA_10 ** 2)
assert abs(STEAK_TENTH / 60 - 3.5) < 0.05

# ------------------------------------------------------------------------------------------ the walkers, simulated
WALK_N = 1000                                      # steps of one walker
WALK_M = 2000                                      # walkers


def _walks():
    rng = random.Random(1010)
    paths = []
    for _ in range(WALK_M):
        x, p = 0, [0]
        for _ in range(WALK_N):
            x += 1 if rng.random() < 0.5 else -1
            p.append(x)
        paths.append(p)
    return paths


WALKS = _walks()
ENDS = [p[-1] for p in WALKS]
RMS_N = [10, 20, 50, 100, 200, 500, 1000]
RMS = [math.sqrt(sum(p[n] ** 2 for p in WALKS) / WALK_M) for n in RMS_N]
W_SLOPE, W_ERR, W_ICPT, _ = fit([lg(n) for n in RMS_N], [lg(r) for r in RMS])
END_RMS = RMS[-1]

# ------------------------------------------------------------------------------------------ the blast wave of Sedov


def sedov(g: float, n: int = 20000):
    """The spherical solution of Sedov for the ratio of heat capacities g, from the parametric form of Kamm and Timmes.

    Returns (alpha, rows): E = alpha rho0 R^5 / t^2, and rows of (r/R, rho/rho2, u/u2, p/p2) from the centre to the
    front, where rho2, u2 and p2 are the values right behind a strong front.
    """
    n1 = -(13 * g * g - 7 * g + 12) / ((3 * g - 1) * (2 * g + 1))
    n2 = 5 * (g - 1) / (2 * g + 1)
    n3 = 3 / (2 * g + 1)
    n4 = -n1 / (2 - g)
    n5 = -2 / (2 - g)
    v0, v2 = 1 / g, 2 / (g + 1)
    raw = []
    for i in range(1, n + 1):
        vv = v0 + (v2 - v0) * (i / n) ** 4
        if g * vv - 1 <= 1e-14:
            continue
        a = (g + 1) * vv / 2
        b = (g + 1) / (7 - g) * (5 - (3 * g - 1) * vv)
        c = (g + 1) / (g - 1) * (g * vv - 1)
        d = (g + 1) / (g - 1) * (1 - vv)
        xi = (a ** -2 * b ** n1 * c ** n2) ** 0.2
        gg = (g + 1) / (g - 1) * c ** n3 * b ** n4 * d ** n5
        z = g * (g - 1) * (1 - vv) * vv * vv / (2 * (g * vv - 1))
        raw.append((xi, gg, vv, z))
    raw.sort()
    total = 0.0
    for (x0, g0, v0_, z0), (x1, g1, v1_, z1) in zip(raw, raw[1:]):
        f0 = g0 * (v0_ * v0_ / 2 + z0 / (g * (g - 1))) * x0 ** 4
        f1 = g1 * (v1_ * v1_ / 2 + z1 / (g * (g - 1))) * x1 ** 4
        total += (x1 - x0) * (f0 + f1) / 2
    alpha = 16 * math.pi / 25 * total
    rho2 = (g + 1) / (g - 1)
    p2 = 2 * g * (g - 1) / (g + 1) ** 2 * rho2 / g
    rows = [(xi, gg / rho2, vv * xi * (g + 1) / 2, gg * z * xi * xi / g / p2) for xi, gg, vv, z in raw]
    return alpha, rows


ALPHA, SEDOV = sedov(1.4)
XI0 = ALPHA ** -0.2
assert abs(ALPHA - 0.8511) < 2e-4 and abs(XI0 - 1.033) < 5e-4
XI_G = {g: sedov(g, 8000)[0] ** -0.2 for g in (1.2, 1.3, 1.4, 5 / 3)}
assert [round(XI_G[g], 3) for g in (1.2, 1.3, 1.4, 5 / 3)] == [0.898, 0.974, 1.033, 1.152]


def _mass_share(r_min: float) -> float:
    m = mo = 0.0
    for (x0, d0, *_), (x1, d1, *_) in zip(SEDOV, SEDOV[1:]):
        dm = (x1 - x0) * (d0 * x0 * x0 + d1 * x1 * x1) / 2
        m += dm
        if x0 >= r_min:
            mo += dm
    return mo / m


SHELL = _mass_share(0.9)                           # the part of the air mass in the outer tenth of the radius
P_CENTRE = SEDOV[0][3]                             # the pressure at the centre over the pressure behind the front
assert abs(SHELL - 0.785) < 5e-4 and abs(P_CENTRE - 0.366) < 2e-3

# ------------------------------------------------------------------------------------------ the Trinity energy
FIT_PTS = TRINITY[1:]
_X = [lg(t) for t, _ in FIT_PTS]
_Y = [lg(r) for _, r in FIT_PTS]
B_FREE, U_FREE, A_FREE, _ = fit(_X, _Y)
A_FIX = sum(y - 0.4 * x for x, y in zip(_X, _Y)) / len(_X)          # log10 R = A_FIX + (2/5) log10 t
S_FIX = math.sqrt(sum((y - A_FIX - 0.4 * x) ** 2 for x, y in zip(_X, _Y)) / (len(_X) - 1))
U_AFIX = S_FIX / math.sqrt(len(_X))


def energy_kt(a_fix: float, xi0: float, rho0: float = RHO0) -> float:
    """The energy in kt from log10 R = a_fix + (2/5) log10 t and the constant xi0."""
    return rho0 * 10 ** (5 * a_fix) / xi0 ** 5 / KT


E1_KT = energy_kt(A_FIX, 1.0)
E_KT = energy_kt(A_FIX, XI0)
U_E_KT = E_KT * 5 * LN10 * U_AFIX
assert abs(B_FREE - 0.390) < 5e-4 and abs(U_FREE - 0.0024) < 5e-5 and abs(E1_KT - 19.5) < 0.05
assert abs(E_KT - 16.6) < 0.05 and abs(U_E_KT - 0.4) < 0.05 and abs(S_FIX - 0.0099) < 5e-5


def part_energy(pts) -> float:
    a = sum(lg(r) - 0.4 * lg(t) for t, r in pts) / len(pts)
    return energy_kt(a, XI0)


E_EARLY = part_energy(TRINITY[1:14])               # 0.24 ms to 1.93 ms
E_LATE = part_energy(TRINITY[14:])                 # 3.26 ms to 62 ms
E_G13 = energy_kt(A_FIX, XI_G[1.3])
DOE_KT = 21.0
OUR = (E_KT, E_EARLY, E_LATE)


def law_radius(t: float, e_kt: float, xi0: float = XI0, rho0: float = RHO0) -> float:
    return xi0 * (e_kt * KT * t * t / rho0) ** 0.2


R_01 = law_radius(0.1, E_KT)
P_AIR = 1.0e5                                       # Pa, the air ahead of the front, a round value


def front_pressure(t: float, e_kt: float = E_KT, g: float = 1.4) -> float:
    """The pressure right behind a strong front, 2 rho0 U^2 / (g + 1), with U = (2/5) R / t."""
    u = 0.4 * law_radius(t, e_kt) / t
    return 2 * RHO0 * u * u / (g + 1)


def t_front(k: float) -> float:
    """The time at which the pressure behind the front falls to k times the pressure of the air."""
    lo, hi = 1e-4, 10.0
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if front_pressure(mid) > k * P_AIR:
            lo = mid
        else:
            hi = mid
    return lo


P_01 = front_pressure(0.1) / P_AIR
T_P1 = t_front(1)
R_P1 = law_radius(T_P1, E_KT)
assert abs(R_01 - 232) < 0.5 and abs(P_01 - 8.65) < 0.01 and abs(T_P1 - 0.60) < 5e-3 and abs(R_P1 - 477) < 0.5
U_25 = 0.4 * 130.0 / 0.025                                           # m/s, the speed of the front at 25 ms
P2_25 = 2 * RHO0 * U_25 ** 2 / 2.4
assert abs(U_25 - 2080) < 0.5 and abs(P2_25 / 1e6 - 4.33) < 5e-3

# ------------------------------------------------------------------------------------------ exercises, made up
SMALL_E = 4.184e6                                  # J, one kilogram of TNT
SMALL = [(t, round(XI0 * (SMALL_E * (t * 1e-3) ** 2 / RHO0) ** 0.2, 2)) for t in (0.1, 0.2, 0.5, 1.0)]
assert SMALL == [(0.1, 0.53), (0.2, 0.7), (0.5, 1.0), (1.0, 1.33)]
SPREAD_T = (1, 8, 64)                              # s, the three times of the made-up profiles


def spread_profile(x: float, t: float) -> float:
    """A made-up profile whose width grows as t^(1/3) and whose height falls as t^(-1/3)."""
    s = t ** (1 / 3)
    return math.exp(-(x / s) ** 2) / s

# ------------------------------------------------------------------------------------------ rising liquids
GS_W = 0.072                                       # N/m, the surface tension of water at 20 C
MU_W = 1.0e-3                                      # Pa s, the viscosity of water at 20 C
W_W = 998.0 * 9.81                                 # N/m^3, the weight per unit volume of water
TUBES = (0.05e-3, 0.1e-3)                          # m, the inner radii of the two glass tubes
RHO_W = 998.0                                      # kg/m^3, the density of water


def washburn_k(r: float, gs: float = GS_W, mu: float = MU_W) -> float:
    """The coefficient of h^2 = k t in the law of Lucas and Washburn, gs r cos(theta) / (2 mu), with theta = 0."""
    return gs * r / (2 * mu)


def jurin(r: float) -> float:
    return 2 * GS_W / (W_W * r)


def tau_jurin(r: float) -> float:
    return 8 * MU_W * jurin(r) / (W_W * r * r)


def settle_time(r: float) -> float:
    """The time rho r^2 / (8 mu) that the flow of Poiseuille needs to set up in a tube of the radius r."""
    return RHO_W * r * r / (8 * MU_W)


def rise_time(x: float) -> float:
    """t / tau_J for the height x = h / h_J, from the flow with the weight of the column."""
    return -x - math.log1p(-x)


def rise_height(t: float, hj: float, tau: float) -> float:
    """The height at the time t, by bisection of rise_time."""
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if rise_time(mid) * tau < t:
            lo = mid
        else:
            hi = mid
    return hj * lo


K_TUBE = washburn_k(TUBES[0])
T_1CM = 0.01 ** 2 / K_TUBE
H_60S = rise_height(60.0, jurin(TUBES[0]), tau_jurin(TUBES[0]))
assert abs(K_TUBE - 1.8e-3) < 1e-9 and abs(T_1CM - 0.0556) < 5e-5 and abs(16 * T_1CM - 0.889) < 5e-4
assert abs(jurin(TUBES[0]) - 0.294) < 5e-4 and abs(jurin(TUBES[1]) - 0.147) < 5e-4
assert abs(tau_jurin(TUBES[0]) - 96.1) < 0.05 and abs(tau_jurin(TUBES[1]) - 12.0) < 0.05
assert abs(settle_time(TUBES[0]) - 3.1e-4) < 5e-6 and abs(settle_time(TUBES[1]) - 1.25e-3) < 5e-6
assert abs(settle_time(0.5e-3) - 0.031) < 5e-4
assert abs(H_60S - 0.219) < 5e-4 and abs(math.sqrt(K_TUBE * 60.0) - 0.329) < 5e-4

PAPER_HJ = 0.12                                    # m, made-up values that look like a paper towel
PAPER_TAU = 1150.0                                 # s
PAPER_K = 2 * PAPER_HJ ** 2 / PAPER_TAU            # m^2/s, h^2 = PAPER_K t for small heights
assert abs(rise_time(0.1) * PAPER_TAU - 6.2) < 0.05 and abs(rise_time(0.25) * PAPER_TAU - 43.3) < 0.1
assert abs(math.sqrt(PAPER_K * rise_time(0.5) * PAPER_TAU) / 0.06 - 1.24) < 5e-3
assert abs(math.sqrt(PAPER_K * rise_time(0.75) * PAPER_TAU) / 0.09 - 1.50) < 5e-3

# ------------------------------------------------------------------------------------------ the spreading drop
DROP_V = 1.0e-9                                    # m^3, one cubic millimetre of silicone oil
DROP_GM = 0.2                                      # m/s, gs / mu of the oil
DROP_C = 90.0                                      # the number of the law of the edge


def drop_radius(t: float, v: float = DROP_V) -> float:
    """R^10 = 10 (gs/mu) (4V/pi)^3 t / C, from R^9 dR/dt = (gs/(C mu)) (4V/pi)^3."""
    return (10 * DROP_GM * (4 * v / math.pi) ** 3 * t / DROP_C) ** 0.1


def drop_angle(t: float) -> float:
    """The angle at the edge, in degrees, of a thin cap: 4V / (pi R^3)."""
    return math.degrees(4 * DROP_V / (math.pi * drop_radius(t) ** 3))


assert abs(drop_radius(100) - 2.32e-3) < 5e-6 and abs(drop_radius(1000) - 2.93e-3) < 5e-6
assert abs(drop_angle(100) - 5.8) < 0.05 and abs(drop_angle(1000) - 2.9) < 0.05

# ------------------------------------------------------------------------------------------ the end of the blast
C_SOUND = 343.0                                    # m/s, air at 20 C
E_J = E_KT * KT
R0_BLAST = (E_J / P_AIR) ** (1 / 3)
T_CS = (0.4 * XI0 * (E_J / RHO0) ** 0.2 / C_SOUND) ** (5 / 3)        # U = (2/5) R / t falls to c_s
R_CS = law_radius(T_CS, E_KT)
R_START = (5.0e3 / (RHO0 * 4 / 3 * math.pi)) ** (1 / 3)  # m, the air in this ball has 5 t
assert abs(E_J - 6.9e13) < 0.05e13 and abs(R0_BLAST - 886) < 1 and abs(T_CS - 0.53) < 5e-3 and abs(R_CS - 452) < 1
assert abs(law_radius(1e-3, E_KT) - 37) < 0.5 and abs(front_pressure(1e-3) / P_AIR - 2170) < 10
assert abs(law_radius(0.025, E_KT) - 134) < 0.5 and abs(front_pressure(0.025) / P_AIR - 46) < 0.5

# ------------------------------------------------------------------------------------------ the lab, simulated
LAB = [(2, 0.6), (4, 0.9), (8, 1.3), (15, 1.8), (30, 2.6), (60, 3.3), (120, 4.7), (240, 6.1), (480, 7.8),
       (900, 9.5), (1800, 11.0), (3600, 12.0)]   # s, cm: rise_height with PAPER_HJ, PAPER_TAU, and a scatter of 1 mm
LAB_EARLY = LAB[:7]
LAB_N, LAB_UN, LAB_K, _ = fit([lg(t) for t, _ in LAB_EARLY], [lg(h) for _, h in LAB_EARLY])
LAB_NA, LAB_UNA, LAB_KA, _ = fit([lg(t) for t, _ in LAB], [lg(h) for _, h in LAB])
assert abs(LAB_N - 0.498) < 5e-4 and abs(LAB_UN - 0.014) < 5e-4 and abs(10 ** LAB_K - 0.45) < 5e-3
assert abs(10 ** (2 * LAB_K) - 0.20) < 5e-3 and abs(LAB_NA - 0.41) < 5e-3 and abs(LAB_UNA - 0.02) < 5e-3
for _t, _h in LAB:
    assert abs(rise_height(_t, PAPER_HJ * 100, PAPER_TAU) - _h) < 0.25

# ------------------------------------------------------------------------------------------ exercises of part 2, made up
EXR_DROP = [(10, 2.27), (30, 2.55), (100, 2.85), (300, 3.18), (1000, 3.57), (3000, 4.01)]   # s, mm; V = 2 mm^3
EXR_TUBE = [(0.1, 13.5), (0.2, 18.9), (0.3, 23.1), (0.4, 26.9), (0.5, 29.8)]                  # s, mm; r = 0.05 mm
EXR_GUD = [(1, 0.96), (2, 1.52), (5, 3.09), (10, 5.05), (20, 8.3), (50, 15.32)]              # us before t_c, mm
DROP_N, DROP_UN, _, _ = fit([lg(t) for t, _ in EXR_DROP], [lg(r) for _, r in EXR_DROP])
GUD_N, GUD_UN, _, _ = fit([lg(t) for t, _ in EXR_GUD], [lg(r) for _, r in EXR_GUD])
TUBE_K = sum(t * h * h for t, h in EXR_TUBE) / sum(t * t for t, _ in EXR_TUBE) * 1e-6        # m^2/s, h^2 = k t
TUBE_R = 2 * MU_W * TUBE_K / GS_W
assert abs(DROP_N - 0.099) < 5e-4 and abs(GUD_N - 0.716) < 5e-4 and abs(TUBE_K - 1.79e-3) < 5e-6
assert abs(TUBE_R - 0.050e-3) < 5e-7 and abs(jurin(0.05e-3) - 0.294) < 5e-4 and abs(tau_jurin(0.05e-3) - 96.1) < 0.05
assert abs(rise_time(0.1) / 0.005 - 1.07) < 5e-3
