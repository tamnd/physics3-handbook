"""F2, Chapter 13, Reporting a result, second half: normal gravity, the final budget of the milestone and its check.

The normal gravity of the WGS 84 ellipsoid follows NIMA TR8350.2: the closed formula of Somigliana, eq. (4-1), on the
ellipsoid, and the series of eq. (4-3) to second order in the height h above it. The final budget splits the u_c of
the lab of Chapter 12 into its inputs, with the class of the tape as one input shared by the pendulum and the ball.
The readings of that lab are simulated readings, and so are the trials of mc_final(), which draws the same model with
the streams of Chapter 11 (numpy's RandomState([seed]), Box-Muller in the order of Python's random.gauss()), here
without a cache. The asserts check the numbers that the text prints; mc_final() checks its own.
"""

import functools
import math

import numpy as np

import _f2_05 as _c5
import _f2_08 as _c8
import _f2_12 as _c12
from _f2_11 import hist, summary, tolerance
from _f2_13 import INF, LG, LG_U, t_cover, t_factor

R3 = math.sqrt(3)

# ---- sec:rpt-gravity-model: WGS 84, NIMA TR8350.2, Table 3.1, Table 3.4 and eq. (4-1), (4-3) ----
GE = 9.7803253359                   # m/s^2, normal gravity at the equator
GP = 9.8321849378                   # m/s^2, at the poles
KS = 0.00193185265241               # the constant k of Somigliana, (b gamma_p)/(a gamma_e) - 1
E2 = 6.69437999014e-3               # the first eccentricity squared
A_E = 6378137.0                     # m, the semi-major axis
F_E = 1 / 298.257223563             # the flattening
M_E = 0.00344978650684              # m = omega^2 a^2 b / GM


def gamma0(phi):
    """The normal gravity on the ellipsoid at the geodetic latitude phi in degrees (Somigliana, eq. (4-1))."""
    s2 = math.sin(math.radians(phi)) ** 2
    return GE * (1 + KS * s2) / math.sqrt(1 - E2 * s2)


def grad(phi):
    """The free-air gradient -d gamma/dh at h = 0, (2 gamma_0/a)(1 + f + m - 2 f sin^2 phi), in s^-2."""
    s2 = math.sin(math.radians(phi)) ** 2
    return 2 * gamma0(phi) / A_E * (1 + F_E + M_E - 2 * F_E * s2)


def gamma_h(phi, h):
    """The normal gravity at the height h in m above the ellipsoid, to second order in h (eq. (4-3))."""
    return gamma0(phi) - grad(phi) * h + 3 * gamma0(phi) / A_E ** 2 * h * h


def lat_of(g):
    """The latitude in degrees at which gamma0 equals g, by bisection."""
    lo, hi = 0.0, 90.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gamma0(mid) < g else (lo, mid)
    return (lo + hi) / 2


NG_0, NG_45, NG_90 = gamma0(0), gamma0(45), gamma0(90)
NG_GRAD = {p: grad(p) for p in (0, 45, 90)}
NG_2R = 2 * NG_45 / 6371000.0                                    # 2g/R for a sphere of the mean radius
NG_Q1K = 3 * NG_45 / A_E ** 2 * 1000.0 ** 2                      # the second-order term at 1 km
NG_DPHI = {p: gamma0(p + 0.5) - gamma0(p - 0.5) for p in (21, 45)}   # per degree of latitude
NG_FLOOR = grad(45) * 3.0                                        # one floor of a house, 3 m
NG_N100 = grad(45) * 100.0                                       # 100 m between sea level and the ellipsoid

# ex:rpt-normal: the two worked examples, and Hanoi from the data set normal-gravity
EX_A = (21.0, 10.0)
EX_B = (52.0, 50.0)
EX_A0, EX_AH = gamma0(EX_A[0]), gamma_h(*EX_A)
EX_B0, EX_BH = gamma0(EX_B[0]), gamma_h(*EX_B)
HN_PHI, HN_H = 21.03, 10.0
HN_G = gamma_h(HN_PHI, HN_H)

# the gravity disturbance on land between 60 S and 60 N, GGMplus (Hirt et al. 2013, Table 1), m/s^2
HD_RMS, HD_MIN, HD_MAX = 48.0e-5, -456e-5, 714e-5
HD_U = HD_RMS                                                    # a Type B u for the place, unlooked-up
GG_MIN, GG_MAX = 9.76392, 9.81974                                # g at the surface, same table
HD_10M = grad(45) * 10.0                                         # a height wrong by 10 m

# ---- sec:rpt-milestone-lab: the final budget ----
WP, WB = (float(w) for w in _c12.LC_W)
_XG = dict(_c5.AFTER_X, T=_c12.LP_A, th=0.0)


def _gp(**kw):
    return _c5.model(**dict(_XG, **kw))


def _dpart(k, h=1e-7):
    a, b = _XG[k] * (1 + h), _XG[k] * (1 - h)
    return (_gp(**{k: a}) - _gp(**{k: b})) / (a - b)


SENS = {k: _dpart(k) for k in ("ell", "d", "T", "k2", "cair")}   # of g_pend
TF = _c12.LB_TF
C_H = 2 / TF ** 2                                                # of g_ball
C_T = -4 * _c12.LB_H / TF ** 3


def _tf_coef(j, d=1e-6):
    t = _c12.LB_M.copy()
    t[j] += d
    a, b = _c12.lb_fit(t=t)[:2]
    return (a + b * _c12.LB_H / 2 - TF) / d


TF_COEF = [_tf_coef(j) for j in range(3)]                        # 4/13, 5/13, 4/13
E1 = 0.0005 / R3                                                 # one end read to the nearest mm
FB = {                                                           # contribution to u(g), nu
    "class": ((WP * (SENS["ell"] + SENS["d"]) + WB * C_H) * _c8.U_CLASS, INF),
    "ell": (WP * SENS["ell"] * math.sqrt(2) * E1, INF),
    "d": (WP * SENS["d"] * math.sqrt((0.002 / R3) ** 2 + 2 * E1 ** 2), INF),
    "T0": (WP * SENS["T"] * _c12.LP_UA, 4),
    "clock": (WP * SENS["T"] * _c5.U_CLOCK, INF),
    "k2": (WP * SENS["k2"] * _c5.AFTER_U["k2"], 8),
    "cair": (WP * SENS["cair"] * _c5.AFTER_U["cair"], 8),
    "H": (WB * C_H * math.hypot(_c8.FF_UH_ENDS, _c8.FF_UH_BALL), INF),
    "t0": (WB * C_T * TF_COEF[0] * _c12.LB_UM[0], 9),
    "t1": (WB * C_T * TF_COEF[1] * _c12.LB_UM[1], 9),
    "t2": (WB * C_T * TF_COEF[2] * _c12.LB_UM[2], 9),
}
FB_UC = math.sqrt(sum(u * u for u, _ in FB.values()))
FB_SHARE = {k: 100 * u * u / FB_UC ** 2 for k, (u, _) in FB.items()}
FB_DEN = sum(u ** 4 / n for u, n in FB.values() if not math.isinf(n))
FB_NU = LG_U ** 4 / FB_DEN                                       # eq:rpt-welch, 254.1
FB_K95 = t_factor(0.95, math.floor(FB_NU))
FB_P2 = t_cover(2.0, math.floor(FB_NU))
FB_UX = 2 * LG_U
FB_UX95 = FB_K95 * LG_U
FB_UR = LG_U / LG
FB_LEN = math.sqrt(FB["class"][0] ** 2 + FB["ell"][0] ** 2 + FB["d"][0] ** 2 + FB["H"][0] ** 2)
FB_T = math.sqrt(sum(FB[k][0] ** 2 for k in ("t0", "t1", "t2")))
DELTA2 = tolerance(LG_U, 2)                                      # 0.0005
DELTA1 = tolerance(LG_U, 1)                                      # 0.005

# the comparison: the simulation used g = 9.8100, the normal gravity at sea level at PHI_SIM
G_SIM = 9.8100
PHI_SIM = lat_of(G_SIM)
CMP_U = math.hypot(LG_U, HD_U)
CMP_Z = (LG - gamma0(PHI_SIM)) / CMP_U
CMP_Z0 = (LG - G_SIM) / LG_U
CMP_HN = (LG - HN_G) / CMP_U
PHI_LO = lat_of(LG - FB_UX)                                      # g - U meets the curve of gamma_0


# ---- the Monte Carlo check of the final value ----
def _uni(seed, n):
    return np.random.RandomState([seed]).random_sample(n)


def _rect(seed, n, half):
    return (2 * _uni(seed, n) - 1) * half


def _norm(seed, n):
    """n standard normal draws, two from each pair of uniform numbers, as normals() of Chapter 11 (n even)."""
    u = _uni(seed, n)
    a, g = 2 * math.pi * u[0::2], np.sqrt(-2 * np.log(1 - u[1::2]))
    z = np.empty(n)
    z[0::2], z[1::2] = np.cos(a) * g, np.sin(a) * g
    return z


def _student(seed, n, nu):
    """n draws of Student's t with nu = 4 or 9 degrees of freedom: z / sqrt(chi2/nu), the chi-squared made from
    -2 ln of a product of nu // 2 uniform numbers, plus z'^2 when nu is odd."""
    z = _norm(seed, 2 * n).reshape(n, 2)
    u = _uni(seed + 1, (nu // 2) * n).reshape(n, nu // 2)
    chi = -2 * np.log(1 - u).sum(axis=1)
    if nu % 2:
        chi += z[:, 1] ** 2
    return z[:, 0] / np.sqrt(chi / nu)


MC_LO, MC_HI, MC_BINS = 9.76, 9.88, 60                          # the cells of the histogram, 0.002 m/s^2


@functools.lru_cache(maxsize=None)
def mc_final(m=10 ** 6):
    """The trials of the final g: the model of each method with every input drawn as its budget says, the class of
    the tape shared, scaled t for the Type A inputs, rectangles for the rest, and the weights of Chapter 12."""
    tape = _rect(130701, m, 0.0005)
    ell = 0.7040 + _rect(130702, m, 0.0005) + _rect(130703, m, 0.0005) + tape
    d = 0.0960 + _rect(130704, m, 0.002) + _rect(130705, m, 0.0005) + _rect(130706, m, 0.0005) + tape
    T = (_c12.LP_A + _c12.LP_UA * _student(130707, m, 4) + _rect(130709, m, R3 * _c5.U_CLOCK))
    k2 = _c5.K2 + _rect(130710, m, R3 * _c5.AFTER_U["k2"])
    cb = _c5.AFTER_X["cair"] + _rect(130711, m, R3 * _c5.AFTER_U["cair"])
    L = ell + d
    gpen = 4 * math.pi ** 2 * L / T ** 2 * (1 + k2 / L ** 2) * cb
    del ell, d, T, k2, cb, L
    H = _c12.LB_H + tape + _rect(130712, m, 0.0005) + _rect(130713, m, 0.0005) + _rect(130714, m, 0.002)
    tf = np.full(m, TF)
    for j in range(3):
        tf += TF_COEF[j] * _c12.LB_UM[j] * _student(130720 + 2 * j, m, 9)
    gball = 2 * H / tf ** 2
    del H, tf, tape
    cov = float(np.cov(gpen, gball)[0, 1])
    g = WP * gpen + WB * gball
    s = summary(g)
    s.pop("sorted")
    s["dens"] = hist(g, MC_LO, MC_HI, MC_BINS)
    s["out"] = int(((g < MC_LO) | (g >= MC_HI)).sum())
    s["cov"] = cov
    s["sd_pend"], s["sd_ball"] = float(gpen.std(ddof=1)), float(gball.std(ddof=1))
    return s


def mc_checks():
    """The numbers of the check in sec:rpt-milestone-lab, from mc_final(), with their asserts."""
    s = mc_final()
    lo, hi = s["sym"]
    d2 = (abs(lo - (LG - FB_UX)), abs(hi - (LG + FB_UX)))
    d95 = (abs(lo - (LG - FB_UX95)), abs(hi - (LG + FB_UX95)))
    out = dict(s, d2=d2, d95=d95, half=(hi - lo) / 2, khalf=(hi - lo) / 2 / LG_U, ratio=s["sd"] / LG_U)
    assert (f"{s['mean']:.4f}", f"{s['sd']:.4f}") == ("9.8222", "0.0149")
    assert (f"{lo:.4f}", f"{hi:.4f}") == ("9.7931", "9.8513")
    assert max(abs(a - b) for a, b in zip(s["sym"], s["short"])) < 3e-5
    assert [f"{v:.6f}" for v in (s["mean"], s["sd"], lo, hi)] == ["9.822185", "0.014908", "9.793104", "9.851263"]
    assert [f"{v:.5f}" for v in d2 + d95] == ["0.00042", "0.00049", "0.00086", "0.00093"]
    assert f"{1e5 * s['cov']:.3f}" == "1.962" and f"{math.sqrt(9 / 7):.3f}" == "1.134"
    assert max(d2) < DELTA2 < min(d95) and max(d95) < DELTA1
    assert f"{out['khalf']:.2f}" == "2.03" and f"{100 * (out['ratio'] - 1):.0f}" == "4"
    assert abs(s["cov"] / _c12.LC_COV - 1) < 0.06
    return out


# ---- checks of the printed values ----
assert (f"{NG_0:.6f}", f"{NG_45:.6f}", f"{NG_90:.6f}") == ("9.780325", "9.806198", "9.832185")
assert abs((1 - F_E) * GP / GE - 1 - KS) < 1e-11
assert [f"{1e6 * NG_GRAD[p]:.4f}" for p in (0, 45, 90)] == ["3.0877", "3.0855", "3.0834"]
assert f"{1e6 * NG_GRAD[45]:.3f}" == "3.086" and f"{1e6 * NG_2R:.3f}" == "3.078"
assert f"{1e7 * NG_Q1K:.1f}" == "7.2" and f"{1e4 * NG_N100:.1f}" == "3.1" and f"{1e6 * NG_FLOOR:.1f}" == "9.3"
assert (f"{1e4 * NG_DPHI[21]:.1f}", f"{1e4 * NG_DPHI[45]:.1f}") == ("6.0", "9.1")
assert (f"{EX_A0:.6f}", f"{EX_AH:.6f}", f"{EX_B0:.6f}", f"{EX_BH:.6f}") == ("9.786960", "9.786929", "9.812474",
                                                                             "9.812320")
assert (f"{1e5 * grad(21) * 10:.2f}", f"{1e5 * grad(52) * 50:.2f}") == ("3.09", "15.43")
assert f"{gamma0(HN_PHI):.6f}" == "9.786978" and f"{HN_G:.6f}" == "9.786947"
assert f"{1e5 * HD_10M:.1f}" == "3.1"
# the final budget, tbl:rpt-final
assert abs(FB_UC - LG_U) < 1e-7 and abs(sum(FB_SHARE.values()) - 100) < 1e-9
assert [f"{abs(FB[k][0]):.6f}" for k in FB] == ["0.005041", "0.002613", "0.007840", "0.000946", "0.000298",
                                                 "0.004181", "0.001563", "0.005707", "0.004492", "0.004710",
                                                 "0.003914"]
assert [f"{FB_SHARE[k]:.1f}" for k in FB] == ["12.4", "3.3", "30.0", "0.4", "0.0", "8.5", "1.2", "15.9", "9.8",
                                              "10.8", "7.5"]
assert [f"{c * 13:.3f}" for c in TF_COEF] == ["4.000", "5.000", "4.000"]
assert (f"{WP:.3f}", f"{WB:.3f}", f"{FB_LEN:.6f}", f"{FB_T:.6f}") == ("0.526", "0.474", "0.011237", "0.007595")
assert f"{100 * FB_LEN ** 2 / FB_UC ** 2:.0f}" == "62" and f"{100 * FB_T ** 2 / FB_UC ** 2:.0f}" == "28"
FB_DEN_T = sum(FB[k][0] ** 4 / FB[k][1] for k in ("t0", "t1", "t2"))
FB_NEED = 1e-3 * LG                                              # u_c for u_r = 1e-3
FB_NOLEN = math.sqrt(LG_U ** 2 - FB_LEN ** 2)                    # u_c with exact lengths
assert (f"{1e10 * FB_DEN:.3f}", f"{100 * FB_DEN_T / FB_DEN:.0f}", f"{1e8 * LG_U ** 4:.3f}") == ("1.652", "76", "4.197")
assert sum(not math.isinf(n) for _, n in FB.values()) == 6
assert (f"{FB_NEED:.4f}", f"{100 * (1 - FB_NEED ** 2 / LG_U ** 2):.0f}") == ("0.0098", "53")
assert max(FB_SHARE.values()) < 53 and (f"{FB_NOLEN:.4f}", f"{1e3 * FB_NOLEN / LG:.2f}") == ("0.0089", "0.90")
assert f"{LG_U / HD_U:.0f}" == "30" and f"{FB_UX95:.3f}" == "0.028"
assert (f"{FB_NU:.1f}", f"{FB_K95:.3f}", f"{100 * FB_P2:.2f}") == ("254.1", "1.969", "95.34")
assert (f"{FB_UX:.6f}", f"{FB_UX95:.6f}", f"{FB_UX:.3f}", f"{FB_UR:.2e}") == ("0.028626", "0.028187", "0.029",
                                                                               "1.46e-03")
assert (DELTA2, DELTA1) == (0.0005, 0.005)
# the comparison
assert f"{PHI_SIM:.2f}" == "49.21" and abs(gamma0(PHI_SIM) - G_SIM) < 1e-9
assert (f"{CMP_U:.6f}", f"{CMP_Z:.2f}", f"{CMP_Z0:.2f}", f"{CMP_HN:.2f}") == ("0.014321", "0.85", "0.85", "2.46")
assert f"{100 * (CMP_U / LG_U - 1):.2f}" == "0.06" and f"{LG - HN_G:.6f}" == "0.035203"
assert (f"{LG - FB_UX:.4f}", f"{PHI_LO:.1f}") == ("9.7935", "30.4")
