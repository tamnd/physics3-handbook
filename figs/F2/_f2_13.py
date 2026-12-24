"""F2, Chapter 13, Reporting a result: the numbers of the chapter and the helpers of its figures.

Every printed number of the chapter is computed here from unrounded intermediates, and the asserts at the end
check the values that the text prints.
"""
import math

import numpy as np

import _f2_05 as _c5
import _f2_07 as _c7
import _f2_12 as _c12


def _betacf(a, b, x):
    """The continued fraction of the incomplete beta function (modified Lentz)."""
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1, a - 1
    c, d = 1.0, 1 - qab * x / qap
    d = 1 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 400):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d
        d = 1 / (d if abs(d) > tiny else tiny)
        c = 1 + aa / c
        c = c if abs(c) > tiny else tiny
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d
        d = 1 / (d if abs(d) > tiny else tiny)
        c = 1 + aa / c
        c = c if abs(c) > tiny else tiny
        de = d * c
        h *= de
        if abs(de - 1) < 1e-15:
            break
    return h


def betai(a, b, x):
    """The regularized incomplete beta function I_x(a, b)."""
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    lbt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    if x < (a + 1) / (a + b + 2):
        return math.exp(lbt) * _betacf(a, b, x) / a
    return 1 - math.exp(lbt) * _betacf(b, a, 1 - x) / b


def t_cover(k, nu):
    """The probability that a Student t variable with nu degrees of freedom lies within -k to +k."""
    if math.isinf(nu):
        return math.erf(k / math.sqrt(2))
    return 1 - betai(nu / 2, 0.5, nu / (nu + k * k))


def t_factor(p, nu):
    """The coverage factor k with t_cover(k, nu) = p, by bisection."""
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if t_cover(mid, nu) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def nu_eff(us, nus):
    """The Welch-Satterthwaite effective degrees of freedom of u_c^2 = sum of us^2 (eq:rpt-welch).

    An infinite nu drops its term from the denominator; u_c is the root sum of squares of us unless given."""
    den = sum(u ** 4 / n for u, n in zip(us, nus) if not math.isinf(n))
    return sum(u * u for u in us) ** 2 / den


def nu_eff_uc(uc, us, nus):
    """As nu_eff, with u_c given, for a budget whose u_c also holds a covariance term of inputs with infinite nu."""
    return uc ** 4 / sum(u ** 4 / n for u, n in zip(us, nus) if not math.isinf(n))


def c4(n):
    """The mean of s over sigma for n readings from a normal law."""
    return math.sqrt(2 / (n - 1)) * math.exp(math.lgamma(n / 2) - math.lgamma((n - 1) / 2))


def rel_u_s(n):
    """The relative standard deviation of s, sigma(s)/<s>, for n readings from a normal law (GUM Table E.1)."""
    return math.sqrt(1 - c4(n) ** 2) / c4(n)


def p_rect(k):
    """The coverage probability of +-k u for a rectangular distribution."""
    return min(k / math.sqrt(3), 1.0)


def p_tri(k):
    """The coverage probability of +-k u for a symmetric triangular distribution."""
    return 1 - (1 - k / math.sqrt(6)) ** 2 if k < math.sqrt(6) else 1.0


INF = float("inf")

# ---- sec:rpt-expanded ----
P_NORMAL = [math.erf(k / math.sqrt(2)) for k in (1, 2, 3)]       # 0.6827, 0.9545, 0.9973
K95_N = t_factor(0.95, INF)                                     # 1.960
K99_N = t_factor(0.99, INF)                                     # 2.576
K95_RECT = 0.95 * math.sqrt(3)                                  # 1.645
K95_TRI = math.sqrt(6) * (1 - math.sqrt(0.05))                  # 1.902
P2_TRI = p_tri(2.0)                                             # 0.966
K95_T4 = t_factor(0.95, 4)                                      # 2.776
P2_T4 = t_cover(2.0, 4)                                         # 0.884

# the pendulum of Chapter 5 with the covariance of Chapter 7 (ex:rpt-pendulum)
MS_G = _c5.G_A
MS_U = _c7.UC5_COV
MS_UX = 2 * MS_U                                                # U with k = 2
MS_LO, MS_HI = MS_G - MS_UX, MS_G + MS_UX
MS_LAW_LO, MS_LAW_HI = MS_G - K95_N * MS_U, MS_G + K95_N * MS_U  # the 95 percent interval of the law, Chapter 11

# ---- sec:rpt-dof ----
# the budget of Chapter 5: the Type A part of T has nu = 4, r_g^2 and C_b nu = 8, the rest are taken as exact
MS_CT = _c5.CH_A["T"] / _c5.AFTER_U["T"]                        # m/s^2 per s
MS_TA = MS_CT * _c5.S_MEAN                                      # the Type A part of T in g
MS_TERMS = {"T": (MS_TA, 4), "k2": (_c5.CH_A["k2"], 8), "cair": (_c5.CH_A["cair"], 8)}
MS_DEN = {k: u ** 4 / n for k, (u, n) in MS_TERMS.items()}
MS_NU = MS_U ** 4 / sum(MS_DEN.values())                        # 273.2
MS_K95 = t_factor(0.95, math.floor(MS_NU))                      # 1.969
MS_P2 = t_cover(2.0, math.floor(MS_NU))

# the thickness of a book with a caliper (ex:rpt-book)
BK_X = np.array([24.31, 24.40, 24.33, 24.42, 24.36])            # mm, five readings
BK_M = float(BK_X.mean())
BK_S = float(BK_X.std(ddof=1))
BK_UA = BK_S / math.sqrt(len(BK_X))
BK_UB = 0.02 / math.sqrt(3)                                     # mm, the caliper's limit of 0.02 mm as a rectangle
BK_UC = math.hypot(BK_UA, BK_UB)
BK_NU = nu_eff([BK_UA, BK_UB], [len(BK_X) - 1, INF])
BK_K = t_factor(0.95, math.floor(BK_NU))
BK_U = BK_K * BK_UC
BK_U2 = 2 * BK_UC
BK_P2 = t_cover(2.0, math.floor(BK_NU))

# the t factor for 95 percent at a few degrees of freedom (fig:rpt-tfactor)
TF_NU = (1, 2, 3, 4, 5, 6, 8, 10, 20, 30, 50, 100)
TF_K = [t_factor(0.95, n) for n in TF_NU]

# the resistor of exr:rpt-budget
RB_U = (2.0, 3.0, 1.5)                                          # mOhm
RB_NU = (INF, 5, 12)
RB_UC = math.sqrt(sum(u * u for u in RB_U))
RB_NUE = nu_eff(RB_U, RB_NU)
RB_K = t_factor(0.95, math.floor(RB_NUE))
RB_UX = RB_K * RB_UC
RB_UX2 = 2 * RB_UC
RB_P2 = t_cover(2.0, math.floor(RB_NUE))

# the smallest number of degrees of freedom for which +-2u holds at least 95 percent
NU_K2 = next(n for n in range(1, 1000) if t_cover(2.0, n) >= 0.95)

# the stopwatch of exr:rpt-five-readings: five timings of ten swings, a display of 0.01 s
SW_X = np.array([18.02, 17.96, 18.05, 17.99, 18.03])            # s
SW_M = float(SW_X.mean())
SW_UA = float(SW_X.std(ddof=1)) / math.sqrt(len(SW_X))
SW_UB = 0.005 / math.sqrt(3)
SW_UC = math.hypot(SW_UA, SW_UB)
SW_NU = nu_eff([SW_UA, SW_UB], [len(SW_X) - 1, INF])
SW_K = t_factor(0.95, math.floor(SW_NU))
SW_U = SW_K * SW_UC

# exr:rpt-intermediate: the book with the mean rounded to 24.4 mm and s to 0.05 mm before the budget
BR_UA = 0.05 / math.sqrt(len(BK_X))
BR_UC = math.hypot(BR_UA, BK_UB)
BR_NU = nu_eff([BR_UA, BK_UB], [len(BK_X) - 1, INF])
BR_K = t_factor(0.95, math.floor(BR_NU))
BR_U = BR_K * BR_UC
BR_SHIFT = 24.4 - BK_M

# ---- sec:rpt-rounding ----
UU_N = (2, 3, 4, 5, 10, 20, 30, 50)
UU_GUM = (0.76, 0.52, 0.42, 0.36, 0.24, 0.16, 0.13, 0.10)       # GUM Table E.1
UU = [rel_u_s(n) for n in UU_N]

# the final g of the lab of Chapter 12 (ex:rpt-lab-digits)
LG = _c12.LC_G
LG_U = _c12.LC_UG
LG_UX = 2 * LG_U
LG_R = _c12.LC_R                                                # the correlation of g_pend and g_ball

# rounding an intermediate: T_0 of the line of Chapter 12 to three and four digits
RD_T0 = _c12.LP_A
RD_G = _c12.LP_G
RD_UG = _c12.LP_UG
RD_DG3 = RD_G * ((RD_T0 / 1.80) ** 2 - 1)
RD_DG4 = RD_G * ((RD_T0 / 1.799) ** 2 - 1)

# G of CODATA 2022 in the concise form 6.674 30(15) x 10^-11
CG_G, CG_U = 6.67430, 0.00015
CG_UR = CG_U / CG_G

# ---- sec:rpt-plots ----
OV_EQUAL_1 = math.sqrt(2)                                       # zeta at which bars of +-u touch, equal u
OV_EQUAL_2 = 2 * math.sqrt(2)                                   # zeta at which bars of +-2u touch
OV_A = 2.4                                                      # the gap in u of panel (a) of fig:rpt-overlap
OV_B = 3.4                                                      # the gap in u of panel (b)
OV_ZA = OV_A / math.sqrt(2)
OV_ZB = OV_B / math.sqrt(2)

# the line of Part B of lab:sys-corrections, with its band (fig:rpt-plot)
PL_H = _c12.LB_HP
PL_M = _c12.LB_M
PL_UM = _c12.LB_UM
PL_A, PL_B = _c12.LB_A, _c12.LB_B
PL_UA, PL_UB, PL_CAB = _c12.LB_UA, _c12.LB_UB, _c12.LB_CAB


def pl_band(h):
    """The standard uncertainty of the line of Part B at the phone height h (eq:lsq-band), in s."""
    return math.sqrt(PL_UA ** 2 + h * h * PL_UB ** 2 + 2 * h * PL_CAB)


PL_HMIN = -PL_CAB / PL_UB ** 2                                  # where the band is narrowest
PL_RES = (PL_M - (PL_A + PL_B * PL_H)) / PL_UM                  # the residuals in units of u

PL_CHI2 = float((PL_RES ** 2).sum())                            # one degree of freedom

# the bars of fig:rpt-bars: s of the ten drops, u of their mean, and U with t for nine degrees of freedom
BA_S = _c12.LB_S
BA_K = t_factor(0.95, 9)

# the 95 percent interval of the simulation of sec:mcp-milestone-lab, as printed there (figs/F2/f2-11-lab-pendulum.py)
MC_LO, MC_HI = 9.771571, 9.845477
MC_K = (MC_HI - MC_LO) / 2 / MS_U                                # the half-width in units of u_c, 1.91

# ---- checks of the printed values ----
assert [round(p, 4) for p in P_NORMAL] == [0.6827, 0.9545, 0.9973]
assert f"{K95_N:.3f}" == "1.960" and f"{K99_N:.3f}" == "2.576" and f"{K95_RECT:.3f}" == "1.645"
assert f"{K95_TRI:.3f}" == "1.902" and f"{P2_TRI:.3f}" == "0.966"
assert f"{K95_T4:.3f}" == "2.776" and f"{P2_T4:.3f}" == "0.884"

# sec:rpt-expanded and ex:rpt-pendulum
assert f"{100 * P2_T4:.1f}" == "88.4" and f"{100 * P2_TRI:.1f}" == "96.6"
assert f"{math.sqrt(3):.2f}" == "1.73" and f"{math.sqrt(6):.2f}" == "2.45"
assert (f"{MS_G:.6f}", f"{MS_U:.6f}", f"{MS_UX:.6f}") == ("9.808494", "0.019301", "0.038602")
assert (f"{MS_LO:.6f}", f"{MS_HI:.6f}") == ("9.769892", "9.847096")
assert (f"{MS_LAW_LO:.4f}", f"{MS_LAW_HI:.4f}") == ("9.7707", "9.8463") and f"{MC_K:.2f}" == "1.91"
assert f"{MS_UX:.3f}" == "0.039" and f"{MS_U:.3f}" == "0.019"
# sec:rpt-dof, tbl:rpt-welch and ex:rpt-book
assert [f"{t_factor(0.95, n):.3f}" for n in (1, 2, 4, 30)] == ["12.706", "4.303", "2.776", "2.042"]
assert f"{abs(MS_TA):.6f}" == "0.001208" and f"{MS_TERMS['k2'][0]:.6f}" == "0.007943"
assert f"{MS_TERMS['cair'][0]:.6f}" == "0.002970"
assert [f"{_c5.CH_A[k]:.6f}" for k in ("ell", "d", "th")] == ["0.006081", "0.015303", "0.001738"]
assert f"{abs(MS_CT * _c5.U_CLOCK):.6f}" == "0.000566"
assert (f"{MS_DEN['T']:.3g}", f"{MS_DEN['k2']:.4g}", f"{MS_DEN['cair']:.3g}") == ("5.33e-13", "4.977e-10", "9.73e-12")
assert f"{sum(MS_DEN.values()):.4g}" == "5.08e-10" and f"{MS_U ** 4:.5g}" == "1.3877e-07"
assert f"{MS_NU:.1f}" == "273.2" and f"{MS_K95:.3f}" == "1.969" and f"{100 * MS_P2:.2f}" == "95.35"
assert round(100 * MS_DEN["k2"] / sum(MS_DEN.values())) == 98
assert (f"{BK_M:.3f}", f"{BK_S:.5f}", f"{BK_UA:.6f}", f"{BK_UB:.6f}") == ("24.364", "0.04615", "0.020640", "0.011547")
assert (f"{BK_UC:.6f}", f"{BK_NU:.2f}", f"{BK_K:.3f}") == ("0.023650", "6.90", "2.447")
assert (f"{BK_U:.4f}", f"{BK_U2:.3f}", f"{BK_P2:.3f}") == ("0.0579", "0.047", "0.908")
assert NU_K2 == 61 and t_cover(2.0, 60) < 0.95
# sec:rpt-rounding and ex:rpt-lab-digits
assert f"{UU[1 + 2]:.2f}" == "0.36" and f"{UU[-1]:.2f}" == "0.10" and f"{100 / math.sqrt(2 * 273):.1f}" == "4.3"
assert f"{math.sqrt(0.01 / 0.001):.1f}" == "3.2" and f"{LG_R:.3f}" == "0.051"
assert (f"{LG:.9f}", f"{LG_U:.9f}", f"{LG_UX:.9f}") == ("9.822150034", "0.014312944", "0.028625887")
assert (f"{LG_U:.3f}", f"{LG_UX:.3f}", f"{LG:.3f}") == ("0.014", "0.029", "9.822")
assert (f"{RD_T0:.6f}", f"{RD_G:.6f}", f"{RD_UG:.6f}") == ("1.798621", "9.808345", "0.019268")
assert (f"{RD_DG3:.6f}", f"{abs(RD_DG3) / RD_UG:.2f}", f"{RD_DG4:.4f}") == ("-0.015024", "0.78", "-0.0041")
assert f"{CG_UR:.1e}" == "2.2e-05" and f"{0.000092 / 6.674255:.1e}" == "1.4e-05"
# sec:rpt-plots
assert (f"{OV_EQUAL_1:.2f}", f"{OV_EQUAL_2:.2f}") == ("1.41", "2.83")
assert f"{OV_ZA:.2f}" == "1.70" and f"{OV_ZB:.2f}" == "2.40" and f"{math.sqrt(10):.1f}" == "3.2"
assert f"{PL_HMIN:.3f}" == "0.542" and f"{1e3 * pl_band(PL_HMIN):.3f}" == "0.365"
assert [f"{r:.2f}" for r in PL_RES] == ["-0.31", "0.52", "-0.27"] and f"{PL_CHI2:.2f}" == "0.44"
assert f"{BA_K:.3f}" == "2.262"
# the answers
assert f"{math.sqrt(0.3 ** 2 + 0.4 ** 2 + 1.2 ** 2):.1f}" == "1.3" and f"{0.05 / math.hypot(0.02, 0.02):.2f}" == "1.77"
assert f"{math.sqrt(3) * 0.30:.2f}" == "0.52" and f"{K95_RECT * 0.30:.2f}" == "0.49"
assert f"{BA_K * 0.12:.2f}" == "0.27" and f"{0.5 ** 4 / (0.4 ** 4 / 4):.2f}" == "9.77"
assert f"{1 / math.sqrt(18):.2f}" == "0.24" and f"{0.7 / (math.sqrt(2) * 0.3):.2f}" == "1.65"
assert f"{0.99 * math.sqrt(3):.3f}" == "1.715"
assert (f"{SW_M:.3f}", f"{SW_UA:.4f}", f"{SW_UB:.4f}", f"{SW_UC:.4f}") == ("18.010", "0.0158", "0.0029", "0.0161")
assert (f"{SW_NU:.2f}", f"{SW_K:.3f}", f"{SW_U:.3f}") == ("4.27", "2.776", "0.045")
assert (f"{RB_UC:.2f}", f"{RB_NUE:.2f}", f"{RB_K:.3f}", f"{RB_UX:.1f}") == ("3.91", "13.99", "2.160", "8.4")
assert (f"{RB_UX2:.1f}", f"{100 * RB_P2:.1f}") == ("7.8", "93.3")
assert (f"{0.00043 / 6.67248:.1e}", f"{0.00070 / 6.67398:.1e}") == ("6.4e-05", "1.0e-04")
assert f"{2 * 0.000078:.5f}" == "0.00016"
assert (f"{BR_UC:.4f}", f"{BR_NU:.2f}", f"{BR_U:.3f}") == ("0.0252", "6.42", "0.062")
assert (f"{BR_SHIFT:.3f}", f"{BR_SHIFT / BK_U:.2f}") == ("0.036", "0.62")
