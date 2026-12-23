"""F2, Chapter 12: the numbers of the chapter on systematic errors and the history of constants, shared by its figures.

Every number that the text prints is computed here from unrounded inputs and checked at the end by an assert. The
readings of the tape, of the coin in water and of the lab are simulated, as the text and the captions say. Their
normal draws are those of _f2_11.normals(seed, n): MT19937 with the Box-Muller rule, which the moving figure of the
chapter draws in the same way. The values of the history come from the data sets named beside them.
"""

import csv
import math
import os

import numpy as np

import _f2_07 as _c7
from _f2_11 import normals

DEG = math.pi / 180
_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F2")


# ---- a steel tape in the sun (sec:sys-what, ex:sys-tape) ----
TP_X = 28.4500           # m, the mean of the ten readings in the sun
TP_S = 1.5e-3            # m, their standard deviation
TP_N = 10
TP_A, TP_UA = 11.5e-6, 1.0e-6        # per K, the expansion of steel and its u
TP_T, TP_UT, TP_T0 = 35.0, 1.0, 20.0  # degrees C: the tape, its u, the calibration
TP_DT = TP_T - TP_T0
TP_C = TP_X * TP_A * TP_DT                       # m, the correction
TP_UC_T = TP_X * TP_A * TP_UT
TP_UC_A = TP_X * TP_UA * TP_DT
TP_UC = math.hypot(TP_UC_T, TP_UC_A)
TP_L = TP_X + TP_C
TP_UM = TP_S / math.sqrt(TP_N)
TP_U = math.hypot(TP_UM, TP_UC)

# the dots of fig:sys-dots, in mm from the true length: (a) ten readings at 20 C, (b) the ten readings of the example,
# whose draws are shifted and scaled to the mean and the s of the example (simulated)
DOT_SEED_A, DOT_SEED_B = 1240, 1202
DOTS_A = 1.5 * normals(DOT_SEED_A, TP_N)
_zb = normals(DOT_SEED_B, TP_N)
DOTS_B = -TP_C * 1e3 + 1.5 * (_zb - _zb.mean()) / _zb.std(ddof=1)
DOTS_A_MEAN, DOTS_A_S = float(DOTS_A.mean()), float(DOTS_A.std(ddof=1))
DOTS_B_MEAN, DOTS_B_S = float(DOTS_B.mean()), float(DOTS_B.std(ddof=1))

# the running mean of fig:sys-offset: up to 1000 readings with sigma = 1.5 mm and b = -TP_C (simulated)
OFF_SEED, OFF_N, OFF_SIGMA = 1203, 1000, 1.5
OFF_B = -TP_C * 1e3
OFF_X = OFF_B + OFF_SIGMA * normals(OFF_SEED, OFF_N)
OFF_RUN = np.cumsum(OFF_X) / np.arange(1, OFF_N + 1)


def band_reaches_zero(sigma=OFF_SIGMA, b=OFF_B, n_max=OFF_N):
    """Whether the band b +- 2 sigma/sqrt(n) reaches zero for any n from 1 to n_max."""
    n = np.arange(1, n_max + 1)
    return bool((np.abs(b) <= 2 * sigma / np.sqrt(n)).any())


# ---- the amplitude of a pendulum (sec:sys-finding, fig:sys-amplitude) ----
def agm(a, b):
    for _ in range(60):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def period_ratio(deg):
    """T/T0 for the amplitude deg, exactly: pi/(2K(sin(theta0/2))) inverted, by the arithmetic-geometric mean."""
    return 1 / agm(1.0, math.cos(deg * DEG / 2))


def amp_series(deg, terms=1):
    t = deg * DEG
    return 1 + t ** 2 / 16 + (11 * t ** 4 / 3072 if terms > 1 else 0)


def g_err(deg, corrected=False):
    """The relative error of g = 4 pi^2 L/T^2 from the period at the amplitude deg, in percent, without the
    correction or with the factor (1 + theta0^2/16)^2."""
    f = amp_series(deg) ** 2 if corrected else 1.0
    return 100 * (f / period_ratio(deg) ** 2 - 1)


def amp_ucorr(deg, udeg=1.0):
    """u of the factor (1 + theta0^2/16)^2 for u(theta0) = udeg degrees: its derivative times u."""
    t = deg * DEG
    return 2 * amp_series(deg) * t / 8 * udeg * DEG


# ---- the coin of Chapter 7 by a second method (ex:sys-coin) ----
CN_M = _c7.LAB_M                 # g, the stack of ten coins
CN_MW = 5.6                      # g, the water pushed aside (simulated reading)
CN_RW = 0.9982                   # g/cm^3, water at 20 C
CN_UDISP = 0.05 / math.sqrt(3)   # g, the display of the scale as a rectangle
CN_RHO = CN_M * CN_RW / CN_MW
CN_UR = math.hypot(CN_UDISP / CN_M, CN_UDISP / CN_MW)
CN_U = CN_RHO * CN_UR
CN_VCYL = math.pi * (_c7.LAB_DM / 10) ** 2 / 4 * (_c7.LAB_HM / 10)     # cm^3
CN_V = CN_MW / CN_RW
CN_AIR = CN_VCYL - CN_V
CN_CYL_RHO, CN_CYL_U = _c7.LAB_RHO, _c7.LAB_U_RHO
CN_ALLOY = _c7.RHO_ALLOY


# ---- a scale that warms up (exr:sys-drift, simulated): 40 readings of a 200 g mass, one a minute ----
EXD_SEED, EXD_N, EXD_RATE, EXD_SIGMA = 1210, 40, 0.0015, 0.008   # g per minute, g
EXD_T = np.arange(float(EXD_N))
EXD_X = np.round(200.00 + EXD_RATE * EXD_T + EXD_SIGMA * normals(EXD_SEED, EXD_N), 2)
EXD_MEAN, EXD_S = float(EXD_X.mean()), float(EXD_X.std(ddof=1))
EXD_UM = EXD_S / math.sqrt(EXD_N)
_A = np.vstack([np.ones(EXD_N), EXD_T]).T
(EXD_A, EXD_B), *_ = np.linalg.lstsq(_A, EXD_X, rcond=None)
EXD_SR = float(math.sqrt(((EXD_X - EXD_A - EXD_B * EXD_T) ** 2).sum() / (EXD_N - 2)))
EXD_UB = EXD_SR / math.sqrt(((EXD_T - EXD_T.mean()) ** 2).sum())

# ---- Michelson 1879 (sec:sys-michelson), from data/F2/michelson-1879 ----
with open(os.path.join(_DATA, "michelson-1879", "extract", "observations.csv"), newline="") as _f:
    MI_ROWS = list(csv.DictReader(_f))
MI_V = np.array([float(r["V_air_km_s"]) for r in MI_ROWS])        # km/s in air, as printed in the table
MI_TF = np.array([float(r["temperature_F"]) for r in MI_ROWS])    # degrees Fahrenheit
MI_DATE = [r["date"] for r in MI_ROWS]
MI_N = len(MI_V)
MI_MEAN = float(MI_V.mean())
MI_S = float(MI_V.std(ddof=1))
MI_U = MI_S / math.sqrt(MI_N)
MI_COR_T, MI_COR_VAC = 12.0, 80.0          # km/s, the corrections of p. 141: temperature and vacuum
MI_FINAL, MI_LIMIT = 299944.0, 51.0        # km/s, the result in vacuum and its limiting error
MI_REVISED, MI_REV_LIMIT = 299910.0, 50.0  # km/s, the result as revised in 1891
C_KMS = 299792.458                         # km/s, exact since 1983
MI_GAP = MI_FINAL - C_KMS
MI_REV_GAP = MI_REVISED - C_KMS
MI_VAC = MI_MEAN + MI_COR_T + MI_COR_VAC        # the mean with both corrections, in vacuum
# the first set of the table: the angle of eq:sys-michelson from its deflection and radius
MI_FT = 0.3048
MI_L = 1986.23 * MI_FT                     # m, the distance between the mirrors
MI_PHI1 = math.atan(114.0e-3 / (28.672 * MI_FT))
MI_V1 = 8 * math.pi * 257.36 * MI_L / MI_PHI1 / 1e3   # km/s
# the days: the mean of each day, and the one-way analysis of variance over the 18 days
MI_DAYS = sorted(set(MI_DATE))
MI_DAY_V = [MI_V[[d == e for d in MI_DATE]] for e in MI_DAYS]
MI_DAY_MEAN = np.array([float(v.mean()) for v in MI_DAY_V])
_ssb = sum(len(v) * (v.mean() - MI_MEAN) ** 2 for v in MI_DAY_V)
_ssw = sum(((v - v.mean()) ** 2).sum() for v in MI_DAY_V)
MI_DF1, MI_DF2 = len(MI_DAYS) - 1, MI_N - len(MI_DAYS)
MI_SW = float(math.sqrt(_ssw / MI_DF2))                 # the scatter within a day
MI_F = float((_ssb / MI_DF1) / (_ssw / MI_DF2))
MI_DAY_S = float(MI_DAY_MEAN.std(ddof=1))
MI_DAY_U = MI_DAY_S / math.sqrt(len(MI_DAYS))           # u of the mean from the 18 daily means


# ---- the constants that moved (sec:sys-history), from data/F2/codata-history ----
def _rows(name):
    with open(os.path.join(_DATA, "codata-history", "extract", name), newline="") as fh:
        return list(csv.DictReader(fh))


CD_ROWS = _rows("codata.csv")
CD_BEFORE = _rows("before.csv")
CD_MILLIKAN = _rows("millikan.csv")
CD_YEARS = (1973, 1986, 1998, 2002, 2006, 2010, 2014, 2018, 2022)      # the CODATA adjustments
CD_SYMS = ("h", "e", "G", "N_A", "alpha_inv", "m_e", "R_inf", "k")


def cd_value(sym, year):
    """The value and the standard uncertainty of a constant in an adjustment, from codata.csv (u is 0 if exact)."""
    r = [r for r in CD_ROWS if r["symbol"] == sym and int(r["year"]) == year]
    assert len(r) == 1, (sym, year)
    return float(r[0]["value"]), float(r[0]["u"])


def _shifts():
    out = []
    for s in CD_SYMS:
        for a, b in zip(CD_YEARS[:-1], CD_YEARS[1:]):
            (x0, u0), (x1, u1) = cd_value(s, a), cd_value(s, b)
            if u0 > 0:
                out.append((s, a, b, (x1 - x0) / u0, u1 / u0))
    return out


CD_SHIFTS = _shifts()                                # (symbol, from, to, z, u_new/u_old)
CD_Z = np.array([z for _, _, _, z, _ in CD_SHIFTS])
CD_NZ = len(CD_Z)
CD_OVER = [int(np.sum(np.abs(CD_Z) > k)) for k in (1, 2, 3)]
CD_NORM = [CD_NZ * math.erfc(k / math.sqrt(2)) for k in (1, 2, 3)]      # a standard normal law
CD_GREW = [(s, a, b, r) for s, a, b, _, r in CD_SHIFTS if r > 1]        # the shifts where the new u is larger

# the worked example: 1/alpha from 2006 to 2010
AL_X0, AL_U0 = cd_value("alpha_inv", 2006)
AL_X1, AL_U1 = cd_value("alpha_inv", 2010)
AL_D = AL_X1 - AL_X0
AL_Z = AL_D / AL_U0
AL_P = math.erfc(abs(AL_Z) / math.sqrt(2))           # the chance of a shift at least this large, both signs
# the Rydberg constant from 2014 to 2018 (an exercise)
RY_X0, RY_U0 = cd_value("R_inf", 2014)
RY_X1, RY_U1 = cd_value("R_inf", 2018)
RY_Z = (RY_X1 - RY_X0) / RY_U0
# G from 1986 to 1998, where the uncertainty grew
GG_X0, GG_U0 = cd_value("G", 1986)
GG_X1, GG_U1 = cd_value("G", 1998)

# the elementary charge for the opening figure: (a) single values and reviews to 1941, in 1e-19 C, with the
# uncertainty that each source printed (Millikan's limits, Birge's probable errors turned into standard ones);
# (b) the reviews and adjustments from 1952 to 2014, in parts per million of the exact value of 2019
E_EXACT = 1.602176634e-19
E_EARLY = [(int(r["year"]), float(r["value_si"]) * 1e19, float(r["u_stated_si"]) * 1e19, r["source"])
           for r in CD_MILLIKAN if r["source"] in ("millikan1913", "millikan1917", "bearden1931")
           or (r["source"] == "birge1929" and "recomputed" not in r["method"])]
for _r in CD_BEFORE:
    if _r["symbol"] == "e" and (_r["source"], _r["quantity_printed"]) in (("birge1929", "e"),
                                                                          ("birge1941", "e = F/N_0")):
        E_EARLY.append((int(_r["values_as_of"][:4]), float(_r["value_si"]) * 1e19,
                        float(_r["u_standard_si"]) * 1e19, _r["source"]))
E_EARLY.sort(key=lambda t: (t[0], t[3]))
E_LATE = []
for _r in CD_BEFORE:
    if _r["symbol"] == "e" and (_r["source"], _r["unit_printed"]) in (("dumond1953", "esu"), ("cohen1955", "esu"),
                                                                      ("taylor1969", "C")):
        E_LATE.append((int(_r["values_as_of"][:4]), float(_r["value_si"]), float(_r["u_standard_si"])))
E_LATE.sort()
for _y in CD_YEARS:
    _x, _u = cd_value("e", _y)
    if _u > 0:
        E_LATE.append((_y, _x, _u))
E_LATE_PPM = [(y, (x - E_EXACT) / E_EXACT * 1e6, u / E_EXACT * 1e6) for y, x, u in E_LATE]
E_MIL_Z = (E_EARLY[1][1] - E_EXACT * 1e19) / E_EARLY[1][2]      # Millikan 1917 in his own uncertainty

# the shifts where the new value is more than three times as accurate, and the root mean square of z
CD_SHARP = np.array([z for _, _, _, z, r in CD_SHIFTS if r < 1 / 3])
CD_RMS = float(np.sqrt(np.mean(CD_Z ** 2)))
CD_SHARP_RMS = float(np.sqrt(np.mean(CD_SHARP ** 2)))
# the conventional electrical constants of 1990 against the exact ones of 2019
KJ_SI = 2 * E_EXACT / 6.62607015e-34          # Hz/V
RK_SI = 6.62607015e-34 / E_EXACT ** 2         # ohm
KJ_90, RK_90 = 483597.9e9, 25812.807

# Michelson's values against the temperature (exr:sys-michelson-temp): a straight line by least squares, and the
# slope within the days, from the values less their daily means
def _line(x, y):
    xm, ym = x.mean(), y.mean()
    b = float(((x - xm) * (y - ym)).sum() / ((x - xm) ** 2).sum())
    a = float(ym - b * xm)
    s = float(math.sqrt(((y - a - b * x) ** 2).sum() / (len(x) - 2)))
    return a, b, s / math.sqrt(float(((x - xm) ** 2).sum())), s


MT_A, MT_B, MT_UB, MT_S = _line(MI_TF, MI_V)
MT_TD, MT_VD = MI_TF.copy(), MI_V.copy()
for _e in MI_DAYS:
    _ix = np.array([d == _e for d in MI_DATE])
    MT_TD[_ix] -= MI_TF[_ix].mean()
    MT_VD[_ix] -= MI_V[_ix].mean()
MT_BW = float((MT_TD * MT_VD).sum() / (MT_TD ** 2).sum())
MT_UBW = float(math.sqrt(((MT_VD - MT_BW * MT_TD) ** 2).sum() / (MI_N - len(MI_DAYS) - 1)) / math.sqrt((MT_TD ** 2).sum()))

# the Rydberg constant from 1998 to 2022 (exr:sys-rydberg), in 1e-6 /m from the value of 2022
RY_YEARS = (1998, 2002, 2006, 2010, 2014, 2018, 2022)
RY_REF = cd_value("R_inf", 2022)[0]
RY_PTS = [(y, (cd_value("R_inf", y)[0] - RY_REF) * 1e6, cd_value("R_inf", y)[1] * 1e6) for y in RY_YEARS]

# Bailey's chances of a disagreement larger than z for the constants, and for a normal law [@bailey2017, p. 5]
BL_Z = (1, 2, 3, 5, 10)
BL_P = (0.42, 0.22, 0.14, 0.078, 0.029)
BL_NORMAL = tuple(math.erfc(z / math.sqrt(2)) for z in BL_Z)

# the speed of light from 1874 to 1958 (fig:sys-light), from the main series of light-speed-history with a stated
# uncertainty. Birge's probable errors become standard uncertainties by 1/0.6745; the post-war uncertainties are
# drawn as printed, since the sources mostly do not say what kind they are
PE = 0.6745


def _ls_rows(name):
    with open(os.path.join(_DATA, "light-speed-history", "extract", name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


LS_ROWS = [r for r in _ls_rows("measurements.csv")
           if r["main_series"] == "1" and r["uncertainty_km_s"] and 1874 <= float(r["year"]) <= 1958]
LS_PTS = [(float(r["year"]), float(r["value_km_s"]) - C_KMS,
           float(r["uncertainty_km_s"]) / (PE if r["uncertainty_kind"] == "probable error" else 1.0),
           r["id"]) for r in LS_ROWS]
LS_BIRGE = [p for p in LS_PTS if p[3].startswith("birge-")]
LS_LATE = [p for p in LS_PTS if p[0] >= 1947]
LS_CLUSTER = [p for p in LS_BIRGE if 1932 <= p[0] <= 1940]          # four results from 1932 to 1940
LS_REC = {r["id"]: r for r in _ls_rows("recommended.csv")}

# the answers of exr:sys-alpha-term, exr:sys-viscosity, exr:sys-rydberg, exr:sys-tails and exr:sys-kj
AT_DA = -1.9144 - (-1.7283)                          # the change of the eighth-order coefficient [@mohr2012, p. 1546]
AT_REL = -2 * AT_DA * (1 / 137.036 / math.pi) ** 3   # the relative change of alpha, a rise
AT_UOLD = AL_U0 / AL_X0                              # the relative uncertainty of 2006
VS_ETA, VS_E, VS_EX = 1824.0, 4.774, 4.80320         # 1e-7 cgs, 1e-10 esu, 1e-10 esu
VS_NEED = VS_ETA * (VS_EX / VS_E) ** (2 / 3)
VS_NEW = VS_E * (1830.0 / VS_ETA) ** 1.5
VS_FRAC = (VS_NEW - VS_E) / (VS_EX - VS_E)
RY_ZETA = RY_PTS[4][1] / math.hypot(RY_PTS[4][2], RY_PTS[6][2])
TL_RATIO3, TL_RATIO10 = BL_P[2] / BL_NORMAL[2], BL_P[4] / BL_NORMAL[4]
TL_MIX3 = 0.5 * BL_NORMAL[2] + 0.5 * math.erfc(1 / math.sqrt(2))
TL_MIX10 = 0.5 * BL_NORMAL[4] + 0.5 * math.erfc(10 / 3 / math.sqrt(2))
KJ_EPS, RK_EPS = KJ_90 / KJ_SI - 1, RK_SI / RK_90 - 1
KJ_CELL = 1.018 * (1 + KJ_EPS)
KJ_POWER = (1 + KJ_EPS) ** 2 / (1 + RK_EPS) - 1


# ---- drawing ----
def numline(c, f, ticks, name, y=0.0, fmt=None):
    """A horizontal number line of the frame f at the data height y, with ticks, their numbers and the name of the
    quantity at the right end."""
    from phb.figlib import style
    x0, x1 = f.xr
    c.path([f(x0, y), f(x1, y) + (0.1, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in ticks:
        c.tick(f(t, y), (0, 1))
        c.label(f(t, y), fmt(t) if fmt else f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(x1, y) + (0.1, 0), name, pos="right", gap=3)


def hbar(c, f, lo, hi, y, color="ink", mark=0.05):
    """A horizontal bar from lo to hi at the data height y, with end marks."""
    from phb.figlib import style
    p, q = f(lo, y), f(hi, y)
    c.segment(p, q, color=color, width=style.VECTOR)
    for x in (p[0], q[0]):
        c.segment((x, p[1] - mark), (x, p[1] + mark), color=color, width=style.VECTOR)


def _is(x, printed, nd):
    assert f"{x:.{nd}f}" == printed, (x, printed)


_is(TP_C * 1e3, "4.908", 3); _is(TP_L, "28.4549", 4)
_is(TP_UC_T * 1e3, "0.327", 3); _is(TP_UC_A * 1e3, "0.427", 3); _is(TP_UC * 1e3, "0.538", 3)
_is(TP_UM * 1e3, "0.474", 3); _is(TP_U * 1e3, "0.717", 3)
_is(DOTS_A_MEAN, "0.13", 2); _is(DOTS_A_S, "1.5", 1)
_is(DOTS_B_MEAN, "-4.908", 3); _is(DOTS_B_S, "1.500", 3)
_is(OFF_B, "-4.908", 3); assert not band_reaches_zero()
_is(period_ratio(10), "1.0019072", 7); _is(period_ratio(30), "1.0174088", 7)
_is(g_err(10), "-0.38", 2); _is(g_err(30), "-3.39", 2); _is(g_err(30, True), "-0.054", 3)
assert abs(g_err(10, True)) < 0.001
_is(CN_RHO, "8.9125", 4); _is(100 * CN_UR, "0.519", 3); _is(CN_U, "0.046", 3)
_is(CN_VCYL, "6.891", 3); _is(CN_V, "5.610", 3); _is(CN_AIR, "1.281", 3); _is(100 * CN_AIR / CN_VCYL, "18.6", 1)
_is(CN_VCYL / CN_V, "1.23", 2); _is(CN_CYL_RHO, "7.2555", 4); _is(CN_CYL_U, "0.025", 3)
_is(EXD_MEAN, "200.0302", 4); _is(EXD_S, "0.0187", 4); _is(EXD_UM, "0.0030", 4)
_is(EXD_A, "200.0020", 4); _is(EXD_B * 1e3, "1.45", 2); _is(EXD_UB * 1e3, "0.11", 2); _is(EXD_SR, "0.0081", 4)
assert EXD_X.min() == 199.99 and EXD_X.max() == 200.07

_is(MI_MEAN, "299852.4", 1); _is(MI_S, "79.0", 1); _is(MI_U, "7.9", 1); assert MI_N == 100 and len(MI_DAYS) == 18
_is(MI_GAP, "151.542", 3); _is(MI_GAP / MI_U, "19.2", 1); _is(MI_GAP / MI_LIMIT, "2.97", 2)
_is(MI_REV_GAP / MI_U, "14.9", 1); _is(MI_REV_GAP / MI_REV_LIMIT, "2.35", 2)
_is(MI_VAC, "299944.4", 1); _is(MI_VAC - C_KMS, "151.9", 1); _is((MI_VAC - C_KMS) / MI_U, "19.2", 1)
_is(MI_L, "605.4", 1); _is(28.672 * MI_FT, "8.739", 3); _is(MI_PHI1, "0.0130", 4); _is(MI_V1 / 1e5, "3.0", 1)
_is(MI_SW, "62.5", 1); _is(MI_DAY_S, "58.6", 1); _is(MI_DAY_U, "13.8", 1); _is((MI_VAC - C_KMS) / MI_DAY_U, "11.0", 1)
_is(float(np.sqrt(np.mean([MI_SW ** 2 / len(v) for v in MI_DAY_V]))), "32.1", 1)
_is(float(MI_DAY_MEAN.min()), "299740.0", 1); _is(float(MI_DAY_MEAN.max()), "299958.0", 1)
_r1, _r2 = MI_V[:54], MI_V[54:]
_is(float(_r1.mean() - _r2.mean()), "45.1", 1)
_is(float((_r1.mean() - _r2.mean()) / math.hypot(_r1.std(ddof=1) / math.sqrt(54), _r2.std(ddof=1) / math.sqrt(46))), "3.1", 1)
assert math.erfc((MI_VAC - C_KMS) / MI_U / math.sqrt(2)) < 1e-80
_is(MI_REV_GAP, "117.542", 3); _is(150 / C_KMS * 1e4, "5.0", 1); _is(114 * 150 / C_KMS, "0.057", 3)
assert MI_MEAN + MI_COR_T + MI_COR_VAC - MI_FINAL < 0.5


assert CD_NZ == 60 and CD_OVER == [33, 9, 5]
_is(CD_NORM[0], "19.0", 1); _is(CD_NORM[1], "2.73", 2); _is(CD_NORM[2], "0.16", 2)
_is(AL_X0, "137.035999679", 9); _is(AL_X1, "137.035999074", 9); _is(AL_D * 1e9, "-605", 0)
_is(AL_Z, "-6.44", 2); _is(AL_U1 / AL_U0, "0.47", 2); _is(AL_D / AL_U1, "-13.8", 1); _is(AL_D / AL_X0 * 1e9, "-4.41", 2)
assert 1e-10 < AL_P < 2e-10
_is(RY_Z, "-5.35", 2); _is(GG_U1 / GG_U0, "11.8", 1)
assert [t[3] for t in E_EARLY] == ["millikan1913", "millikan1917", "birge1929", "birge1929", "bearden1931",
                                    "birge1941"], E_EARLY
_is(E_MIL_Z, "-5.84", 2)
assert [y for y, _, _ in E_LATE_PPM] == [1952, 1955, 1963, 1969, 1973, 1986, 1998, 2002, 2006, 2010, 2014]

_is(100 * (1 - E_EARLY[1][1] / (E_EXACT * 1e19)), "0.61", 2); _is(100 * (E_EARLY[4][1] / (E_EXACT * 1e19) - 1), "0.058", 3)
_d = dict((y, (d, u)) for y, d, u in E_LATE_PPM)
_is(-_d[1955][0], "71.8", 1); _is(-_d[1963][0], "47.8", 1); _is(-_d[1955][0] / _d[1955][1], "3.8", 1)
_is(-_d[1963][0] / _d[1963][1], "3.8", 1); _is(_d[1969][0] - _d[1963][0], "57.2", 1)
_is((_d[1969][0] - _d[1963][0]) / _d[1963][1], "4.6", 1)
_is(KJ_SI / 1e9, "483597.848", 3); _is((KJ_90 - KJ_SI) / KJ_SI * 1e7, "1.07", 2); _is((RK_SI - RK_90) / RK_SI * 1e8, "1.78", 2)
_is(CD_RMS, "1.87", 2); _is(CD_SHARP_RMS, "1.81", 2); assert len(CD_SHARP) == 31 and len(CD_GREW) == 7
assert [f"{z:+.2f}" for s, a, _, z, _ in CD_SHIFTS if a == 1973 and s in ("h", "e", "N_A", "m_e")] == ["-2.79", "-2.58",
                                                                                                   "+2.96", "-3.07"]
_is((cd_value("G", 2018)[0] - cd_value("G", 2014)[0]) / cd_value("G", 2014)[1], "0.71", 2)
_is(2 * 0.1861 * (1 / AL_X1 / math.pi) ** 3 * 1e9, "4.66", 2)

_is(MT_B, "2.42", 2); _is(MT_UB, "0.89", 2); _is(MT_BW, "0.34", 2); _is(MT_UBW, "1.08", 2)
assert MI_TF.min() == 58 and MI_TF.max() == 90; _is(MT_B * 32, "77", 0)
assert [f"{d:.0f}" for _, d, _ in RY_PTS] == ["392", "368", "370", "382", "351", "3", "0"]
assert [f"{u:.0f}" for _, _, u in RY_PTS] == ["83", "73", "73", "55", "65", "21", "12"]
assert [f"{p:.2g}" for p in BL_NORMAL] == ["0.32", "0.046", "0.0027", "5.7e-07", "1.5e-23"]

_is(AT_DA, "-0.1861", 4); _is(AT_REL * 1e9, "4.66", 2); _is(AT_UOLD * 1e10, "6.86", 2); _is(AT_REL / AT_UOLD, "6.8", 1)
_is(VS_NEED, "1831.4", 1); _is((VS_NEED / VS_ETA - 1) * 100, "0.41", 2); _is((1830.0 / VS_ETA - 1) * 150, "0.49", 2); _is(VS_NEW, "4.798", 3); _is(VS_FRAC, "0.81", 2); _is((VS_EX - VS_NEW) / VS_EX * 100, "0.12", 2)
_is(RY_ZETA, "5.31", 2); _is(TL_RATIO3, "52", 0); assert f"{TL_RATIO10:.1e}" == "1.9e+21"; _is(TL_MIX3, "0.160", 3)
_is(TL_MIX10 * 1e4, "4.29", 2); _is(BL_P[4] / TL_MIX10, "68", 0)
_is(KJ_EPS * 1e7, "1.067", 3); _is(RK_EPS * 1e8, "1.78", 2); _is((KJ_CELL - 1.018) * 1e6, "0.109", 3)
_is(KJ_POWER * 1e7, "1.96", 2); _is(MT_B / MT_UB, "2.72", 2); _is(MT_B * 32, "77.4", 1); _is((MT_B - MT_BW) / MT_UBW, "1.9", 1)


if __name__ == "__main__":
    print("dots a", DOTS_A_MEAN, DOTS_A_S, "b", DOTS_B_MEAN, DOTS_B_S)
    print("offset band reaches zero", band_reaches_zero(), "run at 10, 100, 1000", OFF_RUN[9], OFF_RUN[99], OFF_RUN[-1])
    print("amp ucorr 10, 30", amp_ucorr(10), amp_ucorr(30))
    print("coin", CN_RHO, CN_U, 2 * CN_U, CN_CYL_RHO, 2 * CN_CYL_U)
    print("michelson F", MI_F, MI_DF1, MI_DF2, "sw", MI_SW, "day s", MI_DAY_S, "day u", MI_DAY_U)
