"""F2, Chapter 9: the numbers of the chapter on fitting a straight line, shared by its figures.

Every number the text prints is computed here from unrounded inputs and checked at the end by an assert. The five
lengths of a spring, the six lengths and periods of the pendulum lab, the cooling of a cup, the clouds of refitted
lines and the data of the exercises are simulated, as the text and the captions say; each comes from random.Random
with the seed given beside it. Millikan's readings come from data/Q1/millikan1916 (with the misprint of the line 4339
corrected there), and the NIST data set Norris from data/F2/nist-strd-norris.

The line is y = A + B x: A is the intercept and B the slope, as in the text.
"""

import csv
import json
import math
import os
import random

_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
_DATA = os.path.join(_ROOT, "data")
TWO_PI2 = 4 * math.pi ** 2


# ---- general tools ----
class Line:
    """The least-squares line y = A + B x of points (x_i, y_i).

    With the standard uncertainties u_i the weights are 1/u_i^2 and the uncertainties of A and B come from them.
    Without them every weight is 1, and the variance of the scatter s^2 = sum(d^2)/(n - 2) takes the place of u^2."""

    def __init__(self, x, y, u=None):
        n = len(x)
        self.n, self.x, self.y = n, list(x), list(y)
        self.w = [1.0] * n if u is None else [1 / v ** 2 for v in u]
        w = self.w
        self.W = sum(w)
        self.xm = sum(wi * xi for wi, xi in zip(w, x)) / self.W
        self.ym = sum(wi * yi for wi, yi in zip(w, y)) / self.W
        self.sxx = sum(wi * (xi - self.xm) ** 2 for wi, xi in zip(w, x))
        self.sxy = sum(wi * (xi - self.xm) * (yi - self.ym) for wi, xi, yi in zip(w, x, y))
        self.B = self.sxy / self.sxx
        self.A = self.ym - self.B * self.xm
        self.res = [yi - self.A - self.B * xi for xi, yi in zip(x, y)]
        self.chi2 = sum(wi * d * d for wi, d in zip(w, self.res))
        self.s = math.sqrt(self.chi2 / (n - 2)) if n > 2 else float("nan")
        k = self.s ** 2 if u is None else 1.0
        self.uB = math.sqrt(k / self.sxx)
        self.uA = math.sqrt(k * (1 / self.W + self.xm ** 2 / self.sxx))
        self.cAB = -k * self.xm / self.sxx
        self.r = self.cAB / (self.uA * self.uB)
        self.k = k

    def at(self, x0):
        return self.A + self.B * x0

    def u_at(self, x0, cov=True):
        """The standard uncertainty of the predicted value A + B x0, with or without the covariance of A and B."""
        v = self.uA ** 2 + x0 ** 2 * self.uB ** 2 + (2 * x0 * self.cAB if cov else 0.0)
        return math.sqrt(v)


def origin_fit(x, y, u):
    """The weighted line y = B x through the origin: B, u(B), the residuals and the weighted sum of their squares."""
    w = [1 / v ** 2 for v in u]
    sxx = sum(wi * xi * xi for wi, xi in zip(w, x))
    b = sum(wi * xi * yi for wi, xi, yi in zip(w, x, y)) / sxx
    res = [yi - b * xi for xi, yi in zip(x, y)]
    return b, 1 / math.sqrt(sxx), res, sum(wi * d * d for wi, d in zip(w, res))


def pearson(a, b):
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    sab = sum((p - ma) * (q - mb) for p, q in zip(a, b))
    return sab / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))


def sd(a):
    m = sum(a) / len(a)
    return math.sqrt(sum((v - m) ** 2 for v in a) / (len(a) - 1))


# ---- sec:lsq-least-squares: five lengths of a spring (simulated, seed 9001) ----
SP_SEED = 9010
SP_M = [0.100, 0.200, 0.300, 0.400, 0.500]          # kg, the hanging masses
SP_A_TRUE, SP_B_TRUE, SP_SIGMA = 0.2500, 0.4900, 0.0015   # m, m/kg, m
_r = random.Random(SP_SEED)
SP_L = [round(SP_A_TRUE + SP_B_TRUE * m + _r.gauss(0, SP_SIGMA), 3) for m in SP_M]   # m, read to 1 mm
SP_N = len(SP_M)
SP_SX = sum(SP_M)
SP_SY = sum(SP_L)
SP_SXX = sum(m * m for m in SP_M)
SP_SXY = sum(m * l for m, l in zip(SP_M, SP_L))
SP_DEN = SP_N * SP_SXX - SP_SX ** 2
SP_B = (SP_N * SP_SXY - SP_SX * SP_SY) / SP_DEN
SP_A = (SP_SXX * SP_SY - SP_SX * SP_SXY) / SP_DEN
SP_FIT = Line(SP_M, SP_L)
assert abs(SP_FIT.B - SP_B) < 1e-12 and abs(SP_FIT.A - SP_A) < 1e-12
SP_XM, SP_YM = SP_SX / SP_N, SP_SY / SP_N
SP_RES = SP_FIT.res
SP_S = SP_FIT.s
SP_UB, SP_UA, SP_CAB, SP_R = SP_FIT.uB, SP_FIT.uA, SP_FIT.cAB, SP_FIT.r
SP_SUMSQ = sum(d * d for d in SP_RES)
SP_K = 9.81 / SP_B                                   # N/m, the spring constant with g = 9.81 m/s^2
SP_UK = SP_K * SP_UB / SP_B
# the line by eye through the first and the last point
SP_B_ENDS = (SP_L[-1] - SP_L[0]) / (SP_M[-1] - SP_M[0])
SP_A_ENDS = SP_L[0] - SP_B_ENDS * SP_M[0]
SP_RES_ENDS = [l - SP_A_ENDS - SP_B_ENDS * m for m, l in zip(SP_M, SP_L)]
SP_SUMSQ_ENDS = sum(d * d for d in SP_RES_ENDS)
SP_UB_ENDS_SIGMA = math.sqrt(2) / (SP_M[-1] - SP_M[0])   # u(B) of the end line, in units of sigma
SP_UB_FIT_SIGMA = 1 / math.sqrt(SP_FIT.sxx)              # u(B) of the fit, in units of sigma
SP_ENDS_RATIO = SP_UB_ENDS_SIGMA / SP_UB_FIT_SIGMA

# the same five points with weights: the fourth length read with a worse method, u = 6 mm (simulated)
SP_U_W = [0.0015, 0.0015, 0.0015, 0.0060, 0.0015]
SP_WFIT = Line(SP_M, SP_L, SP_U_W)
SP_W4_SHARE = (1 / SP_U_W[3] ** 2) / SP_WFIT.W

# ---- sec:lsq-linear-laws: a cup of water cooling (simulated, seed 9003) ----
CO_SEED = 9003
CO_T = [2.0 * k for k in range(11)]                  # min
CO_ROOM, CO_THETA0, CO_TAU, CO_U = 20.0, 50.0, 15.0, 0.2  # degC, K, min, degC
_r = random.Random(CO_SEED)
CO_TEMP = [round(CO_ROOM + CO_THETA0 * math.exp(-t / CO_TAU) + _r.gauss(0, CO_U), 1) for t in CO_T]
CO_THETA = [v - CO_ROOM for v in CO_TEMP]            # K, the excess over the room, the room taken as exact
CO_LN = [math.log(v) for v in CO_THETA]
CO_ULN = [CO_U / v for v in CO_THETA]
CO_FIT = Line(CO_T, CO_LN, CO_ULN)
CO_TAU_FIT = -1 / CO_FIT.B
CO_UTAU = CO_FIT.uB / CO_FIT.B ** 2
CO_THETA0_FIT = math.exp(CO_FIT.A)
CO_UFIT_PLAIN = Line(CO_T, CO_LN)
CO_TAU_PLAIN = -1 / CO_UFIT_PLAIN.B

# ---- the pendulum at six lengths (simulated, seed 9007): sec:lsq-linear-laws to sec:lsq-pendulum-lengths-lab ----
PE_SEED = 9007
PE_L = [0.300, 0.540, 0.780, 1.020, 1.260, 1.500]     # m, the lengths read to the hook
PE_G, PE_C = 9.8100, 0.0800                           # m/s^2, m: the offset of the centre of mass below the hook
PE_UL = 0.0005                                        # m, u of each length read with the tape
PE_SIG_T = 0.010                                      # s, the scatter of one period from the phone
PE_NPER = 20
_r = random.Random(PE_SEED)
PE_LTRUE = [l + _r.gauss(0, PE_UL) for l in PE_L]
PE_PERIODS = []
for _l in PE_LTRUE:
    _t = 2 * math.pi * math.sqrt((_l + PE_C) / PE_G)
    PE_PERIODS.append([round(_t + _r.gauss(0, PE_SIG_T), 3) for _ in range(PE_NPER)])
PE_T = [sum(p) / PE_NPER for p in PE_PERIODS]         # s, the mean periods
PE_S = [sd(p) for p in PE_PERIODS]                    # s, the experimental standard deviations
PE_UT = [s / math.sqrt(PE_NPER) for s in PE_S]        # s
PE_T2 = [t * t for t in PE_T]                         # s^2
PE_UT2 = [2 * t * u for t, u in zip(PE_T, PE_UT)]     # s^2
PE_REL_T = [u / t for t, u in zip(PE_T, PE_UT)]
PE_REL_T2 = [u / t for t, u in zip(PE_T2, PE_UT2)]

PE_FIT = Line(PE_L, PE_T2, PE_UT2)                    # the weighted fit with u(T^2) only
PE_UFIT = Line(PE_L, PE_T2)                           # the unweighted fit, for comparison
PE_W = [1 / u ** 2 for u in PE_UT2]
PE_WSHARE = [w / PE_FIT.W for w in PE_W]
# the effective variance with u(L), iterated to a fixed point
_b = PE_FIT.B
for _ in range(20):
    PE_UEFF = [math.sqrt(u ** 2 + (_b * PE_UL) ** 2) for u in PE_UT2]
    PE_EFIT = Line(PE_L, PE_T2, PE_UEFF)
    if abs(PE_EFIT.B - _b) < 1e-15:
        break
    _b = PE_EFIT.B
PE_BUL = PE_EFIT.B * PE_UL                            # s^2, the slope times u(L)
PE_UEFF_RISE = [100 * (ue / u - 1) for ue, u in zip(PE_UEFF, PE_UT2)]   # percent

F = PE_EFIT                                           # the fit of the chapter
PE_NRES = [d / u for d, u in zip(F.res, PE_UEFF)]     # the residuals in units of their u
PE_GFIT = TWO_PI2 / F.B
PE_UG = PE_GFIT * F.uB / F.B
PE_CFIT = F.A / F.B
PE_UC = math.sqrt(F.uA ** 2 + PE_CFIT ** 2 * F.uB ** 2 - 2 * PE_CFIT * F.cAB) / F.B
PE_UC_NOCOV = math.sqrt(F.uA ** 2 + PE_CFIT ** 2 * F.uB ** 2) / F.B
PE_UA_C = F.uA / F.B                                  # m, the part of u(c) from u(A) alone
PE_COV_GC = -(PE_GFIT / F.B) * (F.cAB - PE_CFIT * F.uB ** 2) / F.B   # m^2/s^2, u(g, c)
PE_R_GC = PE_COV_GC / (PE_UG * PE_UC)
PE_Z_G = (PE_GFIT - PE_G) / PE_UG
PE_Z_C = (PE_CFIT - PE_C) / PE_UC
# the milestone of the lab: the period at 0.900 m, with the covariance and with g and c taken as independent
LAB_X0 = 0.900
LAB_Y0 = F.at(LAB_X0)
LAB_UY0 = F.u_at(LAB_X0)
LAB_T0 = math.sqrt(LAB_Y0)
LAB_UT0 = LAB_UY0 / (2 * LAB_T0)
_ell = LAB_X0 + PE_CFIT
LAB_UT0_IND = (LAB_T0 / 2) * math.sqrt((PE_UC / _ell) ** 2 + (PE_UG / PE_GFIT) ** 2)
_dTc, _dTg = LAB_T0 / (2 * _ell), -LAB_T0 / (2 * PE_GFIT)
LAB_UT0_GC = math.sqrt(_dTc ** 2 * PE_UC ** 2 + _dTg ** 2 * PE_UG ** 2 + 2 * _dTc * _dTg * PE_COV_GC)
assert abs(LAB_UT0_GC - LAB_UT0) < 1e-12
PE_NRES_MIN, PE_NRES_MAX = min(PE_NRES), max(PE_NRES)
AMP_THETA = math.radians(3.0)
AMP_DT = AMP_THETA ** 2 / 16

# sec:lsq-weighted and sec:lsq-parameter-uncertainty use P, the weighted fit with u(T^2) alone
P = PE_FIT
P_NRES = [d / u for d, u in zip(P.res, PE_UT2)]
P_GU = TWO_PI2 / PE_UFIT.B                             # m/s^2, g from the fit with equal weights
P_GU_DIFF = (P_GU - TWO_PI2 / P.B) / (TWO_PI2 / P.B * P.uB / P.B)
P_G = TWO_PI2 / P.B
P_UG = P_G * P.uB / P.B
P_C = P.A / P.B
P_UYM = 1 / math.sqrt(P.W)                            # s^2, the band at the centroid
P_X0 = 2.000                                          # m, a predicted value
P_Y0 = P.at(P_X0)
P_UY0 = P.u_at(P_X0)
P_UY0_NOCOV = P.u_at(P_X0, cov=False)
P_UY_0 = P.u_at(0.0)
P_UY_END = P.u_at(PE_L[-1])
P_UY_FIRST = P.u_at(PE_L[0])
P_UY0_TERMS = (P.uA ** 2, P_X0 ** 2 * P.uB ** 2, 2 * P_X0 * P.cAB)
# centring: the intercept at the weighted centroid
P_AC = P.at(P.xm)
P_UAC = math.sqrt(1 / P.W)
P_SXX = P.sxx
# the seconds pendulum, T = 2 s: the length to the hook, with and without the covariance
PE_TS = 2.000
PE_LS = (PE_TS ** 2 - F.A) / F.B
_dA, _dB = -1 / F.B, -PE_LS / F.B
PE_ULS = math.sqrt(_dA ** 2 * F.uA ** 2 + _dB ** 2 * F.uB ** 2 + 2 * _dA * _dB * F.cAB)
PE_ULS_NOCOV = math.sqrt(_dA ** 2 * F.uA ** 2 + _dB ** 2 * F.uB ** 2)
# the line forced through the origin
PE_B0, PE_UB0, PE_RES0, PE_CHI2_0 = origin_fit(PE_L, PE_T2, PE_UEFF)
PE_G0 = TWO_PI2 / PE_B0
PE_UG0 = PE_G0 * PE_UB0 / PE_B0
PE_NRES0 = [d / u for d, u in zip(PE_RES0, PE_UEFF)]
PE_Z_G0 = (PE_G0 - PE_GFIT) / PE_UG
# the period itself against the length: a high r and a bad fit
PE_TFIT = Line(PE_L, PE_T, PE_UT)
PE_TLIN = Line(PE_L, PE_T)
PE_R_TL = pearson(PE_L, PE_T)
PE_R_T2L = pearson(PE_L, PE_T2)
PE_NRES_T = [d / u for d, u in zip(PE_TFIT.res, PE_UT)]
# where the points are: twelve points between 0.8 m and 1.0 m against the six of the lab, with a common u(T^2)
PE_UCOMMON = sum(PE_UEFF) / len(PE_UEFF)
_x12 = [0.800 + 0.200 * k / 11 for k in range(12)]
_m12 = sum(_x12) / 12
PE_UB_12 = PE_UCOMMON / math.sqrt(sum((x - _m12) ** 2 for x in _x12))
_m6 = sum(PE_L) / 6
PE_UB_6 = PE_UCOMMON / math.sqrt(sum((x - _m6) ** 2 for x in PE_L))
PE_RATIO_12_6 = PE_UB_12 / PE_UB_6
# the twelve points added to the six: the slope improves little
_x18 = list(PE_L) + _x12
_m18 = sum(_x18) / 18
PE_UB_18 = PE_UCOMMON / math.sqrt(sum((x - _m18) ** 2 for x in _x18))
PE_RATIO_18_6 = PE_UB_18 / PE_UB_6
PE_RATIO_18_SPREAD = math.sqrt(6 / 18)   # eighteen points spread like the six
# the design: three points at each end of 0.3 m to 1.5 m
_ends = [0.3] * 3 + [1.5] * 3
PE_UB_ENDS = PE_UCOMMON / math.sqrt(sum((x - 0.9) ** 2 for x in _ends))
PE_RATIO_ENDS = PE_UB_6 / PE_UB_ENDS

# ---- sec:lsq-parameter-uncertainty: the cloud of refitted lines (simulated, seed 9011) ----
CL_SEED = 9011
CL_N = 2000
_r = random.Random(CL_SEED)
_true = [TWO_PI2 / PE_G * (l + PE_C) for l in PE_L]
CL_A, CL_B, CL_AC = [], [], []
for _ in range(CL_N):
    _y = [t + _r.gauss(0, u) for t, u in zip(_true, PE_UT2)]
    _f = Line(PE_L, _y, PE_UT2)
    CL_A.append(_f.A)
    CL_B.append(_f.B)
    CL_AC.append(_f.at(P.xm))
CL_R = pearson(CL_A, CL_B)
CL_RC = pearson(CL_AC, CL_B)
CL_SA, CL_SB, CL_SAC = sd(CL_A), sd(CL_B), sd(CL_AC)
CL_A_TRUE, CL_B_TRUE = TWO_PI2 / PE_G * PE_C, TWO_PI2 / PE_G

# ---- sec:lsq-millikan: the stopping potentials of Millikan (1916), sodium ----
C_LIGHT = 299792458.0           # m/s, exact
E_CHARGE = 1.602176634e-19      # C, exact since 2019
H_PLANCK = 6.62607015e-34       # J s, exact since 2019
H_OVER_E = H_PLANCK / E_CHARGE  # V s


def _millikan():
    out = {}
    with open(os.path.join(_DATA, "Q1", "millikan1916", "extract", "table1.csv")) as f:
        for r in csv.DictReader(ln for ln in f if not ln.startswith("#")):
            k = int(r["line_A"])
            out.setdefault(k, (float(r["wavelength_air_A"]), []))[1].append(
                (float(r["potential_V"]), float(r["deflection_mm"])))
    return [(k, lam, pts) for k, (lam, pts) in out.items()]


MI_LINES = _millikan()
MI_NAMES = [k for k, _, _ in MI_LINES]
MI_NPTS = [len(p) for _, _, p in MI_LINES]
MI_FIRST = [Line([p for p, _ in pts], [math.sqrt(d) for _, d in pts]) for _, _, pts in MI_LINES]
MI_PS = [-f.A / f.B for f in MI_FIRST]                # V, the stopping readings
MI_UPS = [math.sqrt(f.uA ** 2 + p ** 2 * f.uB ** 2 + 2 * p * f.cAB) / abs(f.B) for f, p in zip(MI_FIRST, MI_PS)]
MI_UPS_NOCOV = [math.sqrt(f.uA ** 2 + p ** 2 * f.uB ** 2) / abs(f.B) for f, p in zip(MI_FIRST, MI_PS)]
MI_NU = [C_LIGHT / (lam * 1e-10) for _, lam, _ in MI_LINES]    # Hz
MI_NU14 = [v / 1e14 for v in MI_NU]
MI_U = Line(MI_NU14, MI_PS)                           # the unweighted fit of Q1, slope in V per 1e14 Hz
MI_B_U = MI_U.B * 1e-14                               # V s
MI_UB_U = MI_U.uB * 1e-14
MI_H_U = E_CHARGE * MI_B_U
MI_UH_U = E_CHARGE * MI_UB_U
MI_W = Line(MI_NU14, MI_PS, MI_UPS)                   # the weighted fit
MI_B_W = MI_W.B * 1e-14
MI_UB_W = MI_W.uB * 1e-14
MI_UB_W_EXT = MI_UB_W * math.sqrt(MI_W.chi2 / (MI_W.n - 2))
MI_NRES_W = [d / u for d, u in zip(MI_W.res, MI_UPS)]
MI_WSHARE = [w / MI_W.W for w in MI_W.w]
MI_H_W = E_CHARGE * MI_B_W
MI_Z_U = (MI_B_U - H_OVER_E) / MI_UB_U
MI_Z_W = (MI_B_W - H_OVER_E) / MI_UB_W
MI_NU0_W = -MI_W.A / MI_W.B                            # 1e14 Hz, where the line crosses P = 0
MI_DIFF_PCT_W = 100 * (MI_B_W / H_OVER_E - 1)
MI_DIFF_PCT_U = 100 * (MI_B_U / H_OVER_E - 1)
# the five lines without 2535
MI_W5 = Line(MI_NU14[:5], MI_PS[:5], MI_UPS[:5])
MI_B_W5, MI_UB_W5 = MI_W5.B * 1e-14, MI_W5.uB * 1e-14
MI_U5 = Line(MI_NU14[:5], MI_PS[:5])
MI_B_U5, MI_UB_U5 = MI_U5.B * 1e-14, MI_U5.uB * 1e-14

# ---- sec:lsq-millikan: the NIST data set Norris ----
with open(os.path.join(_DATA, "F2", "nist-strd-norris", "extract", "norris.csv")) as _f:
    _rows = list(csv.DictReader(_f))
NO_X = [float(r["x"]) for r in _rows]
NO_Y = [float(r["y"]) for r in _rows]
with open(os.path.join(_DATA, "F2", "nist-strd-norris", "extract", "certified.json")) as _f:
    NO_CERT = json.load(_f)["certified"]
NO_FIT = Line(NO_X, NO_Y)
# NIST calls the intercept and the slope B0 and B1. The name of the slope is put together here, because phb reads
# a string constant with the code of a volume as a folder of data/ and would count its files in every picture.
NO_C = {"A": float(NO_CERT["B" + "0"]), "B": float(NO_CERT["B" + "1"]), "u_A": float(NO_CERT["u_B0"]),
        "u_B": float(NO_CERT["u_B1"]), "s": float(NO_CERT["residual_standard_deviation"])}
NO_GOT = {"A": NO_FIT.A, "B": NO_FIT.B, "u_A": NO_FIT.uA, "u_B": NO_FIT.uB, "s": NO_FIT.s}


def lre(q, c):
    """The log relative error of NIST: the number of correct significant digits, at most 15."""
    return 15.0 if q == c else min(15.0, -math.log10(abs(q - c) / abs(c)))


NO_LRE = {k: lre(NO_GOT[k], NO_C[k]) for k in NO_C}
NO_MIN_LRE = min(NO_LRE.values())
# the same slope from the raw sums, n sum(xy) - sum(x) sum(y) over n sum(x^2) - sum(x)^2
_n = len(NO_X)
_sx, _sy = sum(NO_X), sum(NO_Y)
_sxx = sum(v * v for v in NO_X)
_sxy = sum(a * b for a, b in zip(NO_X, NO_Y))
NO_B1_RAW = (_n * _sxy - _sx * _sy) / (_n * _sxx - _sx * _sx)
NO_LRE_RAW = lre(NO_B1_RAW, NO_C["B"])
# exr:lsq-norris (c): x shifted by 10^6, the raw sums against the centred fit
_xs = [v + 1.0e6 for v in NO_X]
_ssx = sum(_xs)
_ssxx = sum(v * v for v in _xs)
_ssxy = sum(a * b for a, b in zip(_xs, NO_Y))
NO_B1_SHIFT_RAW = (_n * _ssxy - _ssx * _sy) / (_n * _ssxx - _ssx * _ssx)
NO_LRE_SHIFT_RAW = lre(NO_B1_SHIFT_RAW, NO_C["B"])
NO_LRE_SHIFT_CENTRED = lre(Line(_xs, NO_Y).B, NO_C["B"])
NO_N = _n
NO_XM = NO_FIT.xm
NO_R = NO_FIT.r
NO_MAXRES = max(NO_FIT.res, key=abs)
NO_MAXRES_X = NO_X[NO_FIT.res.index(NO_MAXRES)]
NO_XMIN, NO_XMAX = min(NO_X), max(NO_X)
# the funnel: the residuals below x = 20 and above x = 700
NO_RES_LO = [d for x, d in zip(NO_X, NO_FIT.res) if x < 20]
NO_RES_HI = [d for x, d in zip(NO_X, NO_FIT.res) if x > 700]

# ---- exercises (all simulated) ----
# exr:lsq-ohm: a resistor, five currents and voltages (seed 9005)
OH_SEED = 9005
OH_I = [0.010, 0.020, 0.030, 0.040, 0.050]            # A
OH_UV = 0.010                                         # V
_r = random.Random(OH_SEED)
OH_V = [round(47.0 * i + _r.gauss(0, OH_UV), 3) for i in OH_I]
OH_FIT = Line(OH_I, OH_V, [OH_UV] * 5)
OH_Z_A = OH_FIT.A / OH_FIT.uA
OH_UI = 0.00005                                       # A, u of each current
OH_BUI = OH_FIT.B * OH_UI                             # V
# exr:lsq-eye: eight points with error bars for a line by eye (seed 9013)
EY_SEED = 9013
EY_X = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
EY_U = 0.40
_r = random.Random(EY_SEED)
EY_Y = [round(1.20 + 0.85 * x + _r.gauss(0, EY_U), 2) for x in EY_X]
EY_FIT = Line(EY_X, EY_Y, [EY_U] * 8)
# exr:lsq-residual-plots: four residual plots (seed 9017); the figure draws them
RP_SEED = 9017
# exr:lsq-cooling uses CO_*; exr:lsq-seconds uses PE_LS; exr:lsq-millikan-five uses MI_W5 and MI_U5
# exr:lsq-phone-size: a phone as a rigid plate, r_g^2 = (a^2 + b^2)/12 (PH_K2 is r_g^2)
PH_A, PH_B = 0.160, 0.075                             # m
PH_K2 = (PH_A ** 2 + PH_B ** 2) / 12
PH_K = math.sqrt(PH_K2)
PH_ELL = PE_L[0] + PE_C                               # m, the pivot to the centre of mass at the shortest length
PH_DT2 = TWO_PI2 / PE_G * PH_K2 / PH_ELL              # s^2
PH_DT2_LONG = TWO_PI2 / PE_G * PH_K2 / (PE_L[-1] + PE_C)
PH_Z = PH_DT2 / PE_UEFF[0]


def _slow_t2(a, d, k2, g):
    """T^2 of the slow mode of a thread of length a to the top of a rigid body with its centre of mass d below
    and the radius of gyration sqrt(k2): the double pendulum, linearized."""
    m11, m12, m22 = a * a, a * d, d * d + k2
    k11, k22 = g * a, g * d
    qa, qb, qc = m11 * m22 - m12 * m12, -(k11 * m22 + k22 * m11), k11 * k22
    return TWO_PI2 / ((-qb - math.sqrt(qb * qb - 4 * qa * qc)) / (2 * qa))


# the same plate on a flexible thread: the extra T^2 over a point at L + c
PH_FLEX = _slow_t2(PE_L[0], PE_C, PH_K2, PE_G) - TWO_PI2 * (PE_L[0] + PE_C) / PE_G
PH_FLEX_LONG = _slow_t2(PE_L[-1], PE_C, PH_K2, PE_G) - TWO_PI2 * (PE_L[-1] + PE_C) / PE_G
# the rigid term added to the six T^2 of the lab, refitted with the same u_eff: it hides in A and B
PH_ADD = [TWO_PI2 / PE_G * PH_K2 / (x + PE_C) for x in PE_L]
PH_FIT = Line(PE_L, [y + a for y, a in zip(PE_T2, PH_ADD)], PE_UEFF)
PH_DG = TWO_PI2 / PH_FIT.B - PE_GFIT                  # m/s^2
PH_DG_U = PH_DG / PE_UG
PH_DC = PH_FIT.A / PH_FIT.B - PE_CFIT                 # m
PH_DRES = max(abs(d1 - d0) / u for d0, d1, u in zip(F.res, PH_FIT.res, PE_UEFF))
# the correction of step 7, with c from the fit and g = 9.81, gives back the fit without the term
_y = [y + a for y, a in zip(PE_T2, PH_ADD)]
PH_CORR = Line(PE_L, [y - TWO_PI2 / 9.81 * PH_K2 / (x + PE_CFIT) for x, y in zip(PE_L, _y)], PE_UEFF)
assert abs(TWO_PI2 / PH_CORR.B - PE_GFIT) < 0.05 * PE_UG and abs(PH_CORR.A / PH_CORR.B - PE_CFIT) < 0.05 * PE_UC


def _is(x, printed, nd):
    assert round(x, nd) == printed, (x, printed)


# ---- every number printed in the text, from the unrounded values ----
# sec:lsq-linear-laws
_is(PE_T2[-1], 6.35695, 5)
_is(PE_UT2[-1], 0.0089766, 7)
# sec:lsq-least-squares, the spring
_is(SP_B, 0.487, 3)
_is(SP_A, 0.2511, 4)
_is(SP_XM, 0.300, 3)
_is(SP_YM, 0.3972, 4)
for _d, _p in zip(SP_RES, [0.2, 0.5, -0.2, -1.9, 1.4]):
    _is(_d * 1e3, _p, 1)
_is(SP_SUMSQ * 1e6, 5.9, 1)
_is(SP_K, 20.14, 2)
_is(SP_B_ENDS, 0.490, 3)
_is(SP_A_ENDS, 0.251, 3)
_is(SP_SUMSQ_ENDS * 1e6, 10.0, 1)
_is(SP_ENDS_RATIO, 1.118, 3)
# sec:lsq-weighted, the pendulum with u(T^2)
_is(P.B, 4.02241, 5)
_is(P.A, 0.32679, 5)
_is(P_G, 9.8146, 4)
_is(P_UG, 0.0176, 4)
_is(P_GU, 9.8206, 4)
_is(PE_W[0], 38182, 0)
_is(PE_W[4], 9414, 0)
_is(PE_WSHARE[0] * 100, 32, 0)
_is(P.xm, 0.737, 3)
# sec:lsq-parameter-uncertainty
_is(SP_S * 1e3, 1.402, 3)
_is(SP_UB, 0.004435, 6)
_is(SP_UA, 0.001471, 6)
_is(SP_R, -0.90, 2)
_is(P.uA, 0.0060496, 7)
_is(P.uB, 0.0072147, 7)
_is(P.r, -0.88, 2)
_is(P_Y0, 8.37161, 5)
_is(P_UY0, 0.00956, 5)
_is(P_UY0_NOCOV, 0.01565, 5)
_is(P_UYM, 0.00289, 5)
_is(P_UY_0, 0.00605, 5)
_is(P_UY_END, 0.00622, 5)
_is(P.A / P.uA, 54, 0)
# sec:lsq-residuals
_is(PE_BUL, 0.00201, 5)
_is(PE_UEFF[0], 0.00550, 5)
_is(PE_UEFF_RISE[0], 7.4, 1)
_is(PE_B0, 4.36095, 5)
_is(PE_UB0, 0.00356, 5)
_is(PE_G0, 9.0527, 4)
_is(PE_UG0, 0.0074, 4)
_is(PE_CHI2_0, 2608, 0)
_is(PE_Z_G0, -41.5, 1)
_is(PE_NRES0[0], 40, 0)
_is(PE_NRES0[-1], -20, 0)
_is(PE_R_TL, 0.9948, 4)
_is(PE_TFIT.chi2, 3293, 0)
_is(PE_NRES_T[0], -36.0, 1)
_is(max(PE_NRES_T), 27.5, 1)
_is(PE_NRES_T[-1], -26.7, 1)
# sec:lsq-millikan
_is(min(MI_UPS), 0.014, 3)
_is(max(MI_UPS), 0.034, 3)
_is(min(MI_UPS_NOCOV), 0.05, 2)
_is(max(MI_UPS_NOCOV), 0.26, 2)
for _a, _b in zip(MI_UPS_NOCOV[:3], MI_UPS[:3]):
    assert 10 <= _a / _b <= 20
_is(MI_PS[-1] - MI_PS[0], 2.62, 2)
_is(MI_NU14[-1] - MI_NU14[0], 6.34, 2)
_is(MI_B_U * 1e15, 4.1712, 4)
_is(MI_UB_U * 1e15, 0.0565, 4)
_is(MI_U.s, 0.028, 3)
_is(MI_H_U * 1e34, 6.683, 3)
_is(MI_UH_U * 1e34, 0.091, 3)
for _v, _p in zip(MI_WSHARE, [26.7, 18.9, 10.7, 21.9, 17.4, 4.5]):
    _is(_v * 100, _p, 1)
_is(MI_B_W * 1e15, 4.1588, 4)
_is(MI_UB_W * 1e15, 0.0429, 4)
_is(MI_W.A, -4.3234, 4)
_is(MI_W.uA, 0.0332, 4)
_is(MI_W.r, -0.976, 3)
_is((MI_B_W - H_OVER_E) * 1e15, 0.0231, 4)
_is(MI_Z_W, 0.54, 2)
for _v, _p in zip(MI_NRES_W, [0.78, -0.73, -2.33, 1.33, 0.13, -0.01]):
    _is(_v, _p, 2)
_is(MI_W.chi2, 8.35, 2)
_is(MI_DIFF_PCT_W, 0.56, 2)
_is(MI_DIFF_PCT_U, 0.86, 2)
_is(math.sqrt(MI_W.chi2 / 4), 1.45, 2)
_is(MI_UB_W_EXT * 1e15, 0.062, 3)
_is(NO_FIT.A, -0.26232307377404, 14)
_is(NO_FIT.B, 1.00211681802045, 14)
_is(NO_FIT.uA, 0.23281823430115, 14)
_is(NO_FIT.uB, 0.00042979684819994, 17)
_is(NO_FIT.s, 0.88479639614438, 14)
_is(NO_MIN_LRE, 13.3, 1)
_is(max(NO_LRE.values()), 14.4, 1)
_is(NO_LRE_RAW, 14.4, 1)
_is(NO_MAXRES, -2.35, 2)
_is(max(NO_FIT.res), 1.79, 2)
# sec:lsq-pendulum-lengths-lab, the fit with u_eff
_is(F.A, 0.327035, 6)
_is(F.B, 4.022173, 6)
_is(F.uA, 0.0064064, 7)
_is(F.uB, 0.0075298, 7)
_is(F.cAB * 1e5, -4.2515, 4)
_is(F.r, -0.881, 3)
_is(PE_GFIT, 9.815, 3)
_is(PE_UG, 0.018, 3)
_is(PE_CFIT * 1e3, 81.3, 1)
_is(PE_UC * 1e3, 1.7, 1)
_is(PE_UC_NOCOV * 1e3, 1.60, 2)
_is(PE_R_GC, 0.90, 2)
_is(PE_Z_G, 0.28, 2)
_is(PE_Z_C, 0.76, 2)
_is(LAB_Y0, 3.94699, 5)
_is(LAB_UY0, 0.00323, 5)
_is(LAB_T0, 1.98670, 5)
_is(LAB_UT0, 0.00081, 5)
_is(LAB_UT0_IND, 0.00255, 5)
_is(LAB_UT0_IND / LAB_UT0, 3, 0)
# sec:lsq-misconceptions
_is(100 * (1 - PE_RATIO_18_6), 2.3, 1)
_is(PE_RATIO_12_6, 4.6, 1)
_is(PE_GFIT * 0.001, 0.0098, 4)
# exercises
_is(CO_TAU_FIT, 15.083, 3)
_is(CO_UTAU, 0.087, 3)
_is(CO_THETA0_FIT, 49.79, 2)
_is(CO_FIT.chi2, 9.63, 2)
_is(CO_TAU_PLAIN, 15.022, 3)
_is(OH_FIT.B, 47.2, 1)
_is(OH_FIT.uB, 0.316, 3)
_is(OH_FIT.A, -0.0028, 4)
_is(OH_FIT.uA, 0.0105, 4)
_is(OH_Z_A, -0.27, 2)
_is(OH_FIT.chi2, 6.53, 2)
_is(OH_BUI, 0.00236, 5)
_is(EY_FIT.A, 1.449, 3)
_is(EY_FIT.uA, 0.312, 3)
_is(EY_FIT.B, 0.7786, 4)
_is(EY_FIT.uB, 0.0617, 4)
_is(EY_FIT.chi2, 9.74, 2)
_is(PE_RATIO_ENDS, 1.46, 2)
_is(MI_B_W5 * 1e15, 4.1590, 4)
_is(MI_UB_W5 * 1e15, 0.051, 3)
_is(MI_B_U5 * 1e15, 4.170, 3)
_is(MI_UB_U5 * 1e15, 0.107, 3)
_is(NO_LRE_SHIFT_RAW, 8.9, 1)
_is(NO_LRE_SHIFT_CENTRED, 14.0, 1)
_is(PE_LS, 0.913179, 6)
_is(PE_ULS, 0.00081, 5)
_is(PE_ULS_NOCOV, 0.00234, 5)
_is(PH_K, 0.051, 3)
_is(PH_K2, 0.00260, 5)
_is(PH_DT2, 0.0276, 4)
_is(PH_DT2_LONG, 0.0066, 4)
_is(PH_Z, 5.0, 1)
_is(PH_FLEX, 0.0295, 4)
_is(PH_FLEX_LONG, 0.0068, 4)
assert 1.01 < PH_FLEX_LONG / PH_DT2_LONG < PH_FLEX / PH_DT2 < 1.10   # a few percent larger than the rigid plate
_is(PH_DG, 0.045, 3)
_is(PH_DG_U, 2.5, 1)
_is(PH_DC * 1e3, 7.9, 1)
_is(PH_DRES, 0.55, 2)
_is(min(NO_RES_LO), -0.66, 2)
_is(max(NO_RES_LO), 0.56, 2)
_is(min(NO_RES_HI), -2.35, 2)
_is(max(NO_RES_HI), 1.79, 2)
assert max(abs(d) for d in NO_RES_LO) < 0.7 and max(abs(d) for d in NO_RES_HI) > 1.7


if __name__ == "__main__":
    import pprint
    g = {k: v for k, v in globals().items() if k.isupper() and not k.startswith("_")}
    for k in sorted(g):
        v = g[k]
        if isinstance(v, Line):
            print(k, "A", v.A, "uA", v.uA, "B", v.B, "uB", v.uB, "cAB", v.cAB, "r", v.r, "xm", v.xm, "W", v.W,
                  "chi2", v.chi2, "s", v.s, "res", v.res)
        elif k in ("PE_PERIODS", "CL_A", "CL_B", "CL_AC", "PE_LTRUE"):
            continue
        else:
            print(k, v)
