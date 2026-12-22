"""F2, Chapter 7: the numbers of the correlation chapter, shared by its figures.

Every number the text prints is computed here from unrounded inputs and checked at the end by an assert. The paired
readings of the two thermometers, the clouds, the histograms and the readings of the coin lab are simulated, as the
text and the captions say; each comes from random.Random with the seed given beside it.
"""

import math
import random

PI = math.pi
R3 = math.sqrt(3)

# ---- two lengths from one tape (ex:cov-tape, ex:cov-sum-difference) ----
L1, L2 = 1.200, 0.800                           # m
U_K = 0.002 / R3                                # the scale factor of the tape, +-0.2 percent as a rectangle
U_READ = 0.0003                                 # m: the reading of each end pair, independent
U_L1 = math.hypot(L1 * U_K, U_READ)
U_L2 = math.hypot(L2 * U_K, U_READ)
COV_L = L1 * L2 * U_K ** 2                      # m^2: the shared scale factor
R_L = COV_L / (U_L1 * U_L2)
U_SUM = math.sqrt(U_L1 ** 2 + U_L2 ** 2 + 2 * COV_L)
U_SUM_IND = math.hypot(U_L1, U_L2)
U_DIF = math.sqrt(U_L1 ** 2 + U_L2 ** 2 - 2 * COV_L)
U_DIF_CHECK = math.hypot((L1 - L2) * U_K, math.sqrt(2) * U_READ)


def u_sum_dif(r, u1=U_L1, u2=U_L2):
    """u of the sum and of the difference of two estimates with the correlation coefficient r."""
    return math.sqrt(u1 ** 2 + u2 ** 2 + 2 * r * u1 * u2), math.sqrt(max(u1 ** 2 + u2 ** 2 - 2 * r * u1 * u2, 0.0))


# the simulated paired errors of the two lengths, one point per tape of the same make (sec:cov-shared-error)
_rt = random.Random(20261401)
PAIRS = []
for _ in range(400):
    dk = _rt.uniform(-0.002, 0.002)
    PAIRS.append((L1 * dk + _rt.gauss(0, U_READ), L2 * dk + _rt.gauss(0, U_READ)))


def sample_r(pairs):
    n = len(pairs)
    ma = sum(a for a, _ in pairs) / n
    mb = sum(b for _, b in pairs) / n
    sab = sum((a - ma) * (b - mb) for a, b in pairs) / (n - 1)
    sa = math.sqrt(sum((a - ma) ** 2 for a, _ in pairs) / (n - 1))
    sb = math.sqrt(sum((b - mb) ** 2 for _, b in pairs) / (n - 1))
    return sab / (sa * sb)


R_PAIRS = sample_r(PAIRS)

# the simulated sums and differences of 10 000 tapes (fig:cov-sum-difference)
_rs = random.Random(20261402)
SUMS, DIFS = [], []
for _ in range(10000):
    dk = _rs.uniform(-0.002, 0.002)
    e1, e2 = L1 * dk + _rs.gauss(0, U_READ), L2 * dk + _rs.gauss(0, U_READ)
    SUMS.append(e1 + e2)
    DIFS.append(e1 - e2)


def sd(v):
    m = sum(v) / len(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))


SD_SUMS, SD_DIFS = sd(SUMS), sd(DIFS)

# ---- paired readings: two thermometers in one bath (ex:cov-thermometers) ----
_rb = random.Random(20261403)
_bath = [40.00 + 0.06 * k + _rb.gauss(0, 0.05) for k in range(6)]        # degrees C, a bath that drifts
TA = [round(t + 0.12 + _rb.gauss(0, 0.015), 2) for t in _bath]
TB = [round(t - 0.05 + _rb.gauss(0, 0.015), 2) for t in _bath]
N_T = len(TA)
TA_BAR, TB_BAR = sum(TA) / N_T, sum(TB) / N_T
S_A = math.sqrt(sum((a - TA_BAR) ** 2 for a in TA) / (N_T - 1))
S_B = math.sqrt(sum((b - TB_BAR) ** 2 for b in TB) / (N_T - 1))
S_AB = sum((a - TA_BAR) * (b - TB_BAR) for a, b in zip(TA, TB)) / (N_T - 1)
U_A, U_B = S_A / math.sqrt(N_T), S_B / math.sqrt(N_T)
U_AB = S_AB / N_T                               # the covariance of the two means
R_AB = U_AB / (U_A * U_B)
DT = [a - b for a, b in zip(TA, TB)]
DT_BAR = TA_BAR - TB_BAR
U_DT = math.sqrt(U_A ** 2 + U_B ** 2 - 2 * U_AB)
U_DT_IND = math.hypot(U_A, U_B)
U_DT_DIRECT = sd(DT) / math.sqrt(N_T)

# ---- the ratio of two masses on one scale (ex:cov-ratio) ----
M1, M2 = 250.0, 100.0                           # g
U_KS = 0.01 / R3                                # the calibration factor of the scale, +-1 percent
U_RES = 0.05 / R3                               # g: a display of 0.1 g
UR_M1 = math.hypot(U_KS, U_RES / M1)
UR_M2 = math.hypot(U_KS, U_RES / M2)
RATIO = M1 / M2
UR_RATIO = math.hypot(U_RES / M1, U_RES / M2)
UR_RATIO_IND = math.hypot(UR_M1, UR_M2)
R_M = U_KS ** 2 / (UR_M1 * UR_M2)

# ---- the density of one coin (ex:cov-coin) ----
M_C, U_MC = 5.000, 0.005                        # g: a jeweller's scale
D_C, H_C = 21.21, 1.95                          # mm
U_0 = 0.02 / R3                                 # mm: the error of the caliper near these lengths, shared
U_R0 = 0.005 / R3                               # mm: the display of 0.01 mm, for each reading
U_DC, U_HC = math.hypot(U_0, U_R0), math.hypot(U_0, U_R0)
COV_DH = U_0 ** 2
R_DH = COV_DH / (U_DC * U_HC)
RHO_C = 4 * M_C / (PI * D_C ** 2 * H_C) * 1000  # g/cm^3
TERMS_C = dict(m=(U_MC / M_C) ** 2, D=(2 * U_DC / D_C) ** 2, H=(U_HC / H_C) ** 2,
               DH=2 * 2 * 1 * COV_DH / (D_C * H_C))   # relative variances; the powers are -2 and -1
UR_RHO_IND = math.sqrt(TERMS_C["m"] + TERMS_C["D"] + TERMS_C["H"])
UR_RHO = math.sqrt(sum(TERMS_C.values()))

# ---- the pendulum of Chapter 5 with its two lengths on one tape (ex:cov-pendulum) ----
import _f2_05 as _p5                            # noqa: E402

U_CLASS = 0.0005 / R3                           # m: the class of the tape, shared by ell and d
P5_U_ELL, P5_U_D = _p5.U_ELL, _p5.U_D_AFTER
COV_ELL_D = U_CLASS ** 2
R_ELL_D = COV_ELL_D / (P5_U_ELL * P5_U_D)
_h = 1e-7


def _p5_c(k):
    a, b = dict(_p5.AFTER_X), dict(_p5.AFTER_X)
    a[k] += _h
    b[k] -= _h
    return (_p5.model(**a) - _p5.model(**b)) / (2 * _h)


P5_C = {k: _p5_c(k) for k in _p5.NAMES}
P5_TERMS = {k: (P5_C[k] * _p5.AFTER_U[k]) ** 2 for k in _p5.NAMES}
P5_CROSS = 2 * P5_C["ell"] * P5_C["d"] * COV_ELL_D
UC5 = _p5.UC_A                                  # u_c of Chapter 5, from the steps
UC5_COV = math.sqrt(UC5 ** 2 + P5_CROSS)
U_L5 = math.sqrt(P5_U_ELL ** 2 + P5_U_D ** 2 + 2 * COV_ELL_D)
P5_CROSS_SHARE = P5_CROSS / UC5_COV ** 2
G5 = _p5.G_A

# ---- the ratio of two masses of CODATA (ex:cov-codata), from data/F2/codata-correlations ----
UR_ME, UR_MP, UR_MN = 28 / 91093837139, 52 / 167262192595, 85 / 167492750056
R_ME_MP, R_MP_MN, R_MP_MD = 0.99845, 0.61281, 0.99991
UR_MD = 10 / 33435837768
UR_PE = math.sqrt(UR_ME ** 2 + UR_MP ** 2 - 2 * R_ME_MP * UR_ME * UR_MP)
UR_PE_IND = math.hypot(UR_ME, UR_MP)
UR_PE_PUB = 32 / 1836152673426
UR_PE_285 = math.sqrt((28.5 / 91093837139) ** 2 + UR_MP ** 2 - 2 * R_ME_MP * (28.5 / 91093837139) * UR_MP)
UR_NP = math.sqrt(UR_MN ** 2 + UR_MP ** 2 - 2 * R_MP_MN * UR_MN * UR_MP)
UR_NP_IND = math.hypot(UR_MN, UR_MP)
UR_DP = math.sqrt(UR_MD ** 2 + UR_MP ** 2 - 2 * R_MP_MD * UR_MD * UR_MP)
UR_DP_PUB = 84 / 19990075012699

# ---- the lab: the density of a stack of ten coins (sec:cov-coin-lab), simulated readings ----
LAB_M = 50.0                                    # g, the kitchen scale
LAB_URK = 0.005 / R3                            # the calibration of the scale, +-0.5 percent
LAB_U_M = math.hypot(LAB_M * LAB_URK, 0.05 / R3)
LAB_UR_M = LAB_U_M / LAB_M
LAB_D = [21.20, 21.21, 21.22, 21.20, 21.21]     # mm, five coins
LAB_H = [19.52, 19.47, 19.55, 19.49, 19.51]     # mm, five stackings of ten coins
LAB_DM, LAB_HM = sum(LAB_D) / 5, sum(LAB_H) / 5
LAB_SD, LAB_SH = sd(LAB_D), sd(LAB_H)
LAB_UD = math.sqrt(LAB_SD ** 2 / 5 + U_0 ** 2 + U_R0 ** 2)
LAB_UH = math.sqrt(LAB_SH ** 2 / 5 + U_0 ** 2 + U_R0 ** 2)
LAB_COV = U_0 ** 2
LAB_R = LAB_COV / (LAB_UD * LAB_UH)
LAB_RHO = 4 * LAB_M / (PI * LAB_DM ** 2 * LAB_HM) * 1000         # g/cm^3
LAB_TERMS = dict(m=LAB_UR_M ** 2, D=(2 * LAB_UD / LAB_DM) ** 2, H=(LAB_UH / LAB_HM) ** 2,
                 DH=4 * LAB_COV / (LAB_DM * LAB_HM))
LAB_UR_IND = math.sqrt(LAB_TERMS["m"] + LAB_TERMS["D"] + LAB_TERMS["H"])
LAB_UR = math.sqrt(sum(LAB_TERMS.values()))
LAB_U_RHO, LAB_U_RHO_IND = LAB_RHO * LAB_UR, LAB_RHO * LAB_UR_IND
LAB_GEO_IND = math.sqrt(LAB_TERMS["D"] + LAB_TERMS["H"])
LAB_GEO = math.sqrt(LAB_TERMS["D"] + LAB_TERMS["H"] + LAB_TERMS["DH"])
LAB_CAL_SHARE = LAB_URK ** 2 / LAB_UR ** 2
RHO_ALLOY = 8.9
LAB_GAP = (RHO_ALLOY - LAB_RHO) / LAB_U_RHO

# ---- the dependence without correlation (fig:cov-r-zero), simulated ----
_rz = random.Random(20261404)
RZ = []
for _ in range(400):
    _x = _rz.gauss(0, 1)
    RZ.append((_x, _x * _x))
R_RZ = sample_r(RZ)


# ---- the exercises ----
# exr:cov-paired: two channels of one logger
EQ = [1.02, 1.05, 0.99, 1.04, 1.00]
EW = [2.01, 2.06, 1.97, 2.05, 1.99]
EQ_BAR, EW_BAR = sum(EQ) / 5, sum(EW) / 5
EQ_S, EW_S = sd(EQ), sd(EW)
EQW_S = sum((q - EQ_BAR) * (w - EW_BAR) for q, w in zip(EQ, EW)) / 4
EQW_R = EQW_S / (EQ_S * EW_S)
EQ_U, EW_U, EQW_U = EQ_S / math.sqrt(5), EW_S / math.sqrt(5), EQW_S / 5
EWQ_DIF = EW_BAR - EQ_BAR
EWQ_U = math.sqrt(EQ_U ** 2 + EW_U ** 2 - 2 * EQW_U)
EWQ_U_IND = math.hypot(EQ_U, EW_U)
EWQ_S_DIRECT = sd([w - q for q, w in zip(EQ, EW)])
EWQ_U_DIRECT = EWQ_S_DIRECT / math.sqrt(5)

# exr:cov-resistors: one multimeter, a shared factor of 0.1 percent
ER1, ER2, EURK, EUDISP = 100.00, 220.00, 0.001, 0.005 / R3
EU_R1, EU_R2 = math.hypot(ER1 * EURK, EUDISP), math.hypot(ER2 * EURK, EUDISP)
ECOV_R = ER1 * ER2 * EURK ** 2
ER_R = ECOV_R / (EU_R1 * EU_R2)
EU_RS = math.sqrt(EU_R1 ** 2 + EU_R2 ** 2 + 2 * ECOV_R)
EU_RS_IND = math.hypot(EU_R1, EU_R2)
EUR_RATIO = math.hypot(EUDISP / ER1, EUDISP / ER2)
EUR_RATIO_IND = math.hypot(EU_R1 / ER1, EU_R2 / ER2)

# exr:cov-not-a-matrix
_R3 = [[1, 0.9, -0.9], [0.9, 1, 0.9], [-0.9, 0.9, 1]]
_c3 = [1, -1, 1]
CVC_BAD = sum(_c3[i] * _R3[i][j] * _c3[j] for i in range(3) for j in range(3))

# exr:cov-rectangle: a table top read with one tape, in mm
EA, EB, EUK, EUREAD = 600.0, 400.0, 0.001, 0.3
EU_A, EU_B = math.hypot(EA * EUK, EUREAD), math.hypot(EB * EUK, EUREAD)
ECOV_AB = EA * EB * EUK ** 2
ER_AB = ECOV_AB / (EU_A * EU_B)
EU_P = 2 * math.sqrt(EU_A ** 2 + EU_B ** 2 + 2 * ECOV_AB)
EU_P_IND = 2 * math.hypot(EU_A, EU_B)
EU_AREA = math.sqrt((EB * EU_A) ** 2 + (EA * EU_B) ** 2 + 2 * EA * EB * ECOV_AB)
EU_AREA_IND = math.hypot(EB * EU_A, EA * EU_B)
EUR_AREA = EU_AREA / (EA * EB)

# exr:cov-tare: one tare for two samples, in g
EZ, EGA, EGB, EU_G = 85.20, 135.64, 120.07, 0.02
EMA, EMB = EGA - EZ, EGB - EZ
EU_M = EU_G * math.sqrt(2)
ECOV_M = EU_G ** 2
ER_MAB = ECOV_M / EU_M ** 2
EU_MDIF = math.sqrt(2 * EU_M ** 2 - 2 * ECOV_M)
EU_MSUM = math.sqrt(2 * EU_M ** 2 + 2 * ECOV_M)
EM_RATIO = EMA / EMB
EUR_MRATIO = math.sqrt((EU_M / EMA) ** 2 + (EU_M / EMB) ** 2 - 2 * ECOV_M / (EMA * EMB))
EUR_MRATIO_IND = math.hypot(EU_M / EMA, EU_M / EMB)

# exr:cov-three-lengths: three shelves on one tape, in mm
E3L, E3UK, E3UR = [500.0, 300.0, 200.0], 0.001, 0.2
E3V = [[E3L[i] * E3L[j] * E3UK ** 2 + (E3UR ** 2 if i == j else 0) for j in range(3)] for i in range(3)]
E3U = math.sqrt(sum(map(sum, E3V)))
E3U_IND = math.sqrt(sum(E3V[i][i] for i in range(3)))
E3U_ONE = math.hypot(1000 * E3UK, E3UR)

# exr:cov-tree-heights: two heights of one tree with one eye height and one zero of the phone
ET_U1, ET_U2, ET_UHE = 0.169, 0.143, 0.02
ET_C1, ET_C2 = 37.271, 30.190                   # m/rad, from Chapter 6
ET_UZ = math.radians(0.3 / R3)
ET_COV_Z = ET_C1 * ET_C2 * ET_UZ ** 2
ET_COV = ET_UHE ** 2 + ET_COV_Z
ET_R = ET_COV / (ET_U1 * ET_U2)
ET_U_MEAN = 0.5 * math.sqrt(ET_U1 ** 2 + ET_U2 ** 2 + 2 * ET_COV)
ET_U_MEAN_IND = 0.5 * math.hypot(ET_U1, ET_U2)
ET_Z_SHARE = ET_COV_Z / ET_COV

# exr:cov-codata-ratio (b), with the printed uncertainties of the text of the exercise
EUR_DP_PRINTED = math.sqrt(2.991 ** 2 + 3.109 ** 2 - 2 * 0.99991 * 2.991 * 3.109)
EUR_NP_PRINTED = math.sqrt(5.075 ** 2 + 3.109 ** 2 - 2 * 0.61281 * 5.075 * 3.109)

# exr:cov-lab-result: the terms of the lab in percent squared, as printed
EL_T = dict(m=0.08667, D=0.01384, H=0.00856, DH=0.01289)
EL_TOT, EL_TOT_IND = sum(EL_T.values()), EL_T["m"] + EL_T["D"] + EL_T["H"]
EL_UC, EL_UC_IND = 7.2555 * math.sqrt(EL_TOT) / 100, 7.2555 * math.sqrt(EL_TOT_IND) / 100
EL_B, EL_B_IND = math.sqrt(0.005 + EL_T["D"] + EL_T["H"] + EL_T["DH"]), math.sqrt(0.005 + EL_T["D"] + EL_T["H"])
EL_B_RATIO = EL_B / EL_B_IND


# ---- the numbers the text prints, each at its printed precision ----
def _is(x, printed, nd):
    assert round(x, nd) == printed, (x, printed)


# the tape
_is(1000 * U_K, 1.1547, 4); _is(1000 * U_L1, 1.41774, 5); _is(1000 * U_L2, 0.97125, 5)
_is(1e6 * COV_L, 1.28, 2); _is(R_L, 0.930, 3); _is(R_PAIRS, 0.934, 3)
_is(1000 * U_SUM, 2.348, 3); _is(1000 * U_SUM_IND, 1.719, 3); _is(1000 * U_DIF, 0.627, 3)
_is(1000 * U_DIF_CHECK, 0.627, 3); _is(1000 * SD_SUMS, 2.353, 3); _is(1000 * SD_DIFS, 0.628, 3)
_is(1000 * u_sum_dif(-1)[0], 0.446, 3); _is(1000 * u_sum_dif(1)[0], 2.389, 3)
_is(100 * (L1 * U_K) ** 2 / U_L1 ** 2, 95.5, 1)
# the thermometers
assert TA == [40.14, 40.12, 40.23, 40.34, 40.33, 40.36] and TB == [39.94, 39.95, 40.06, 40.15, 40.15, 40.20]
_is(TA_BAR, 40.25333, 5); _is(TB_BAR, 40.07500, 5); _is(S_A, 0.105767, 6); _is(S_B, 0.110408, 6)
_is(S_AB * (N_T - 1), 0.0579, 4); _is(S_AB, 0.01158, 5); _is(U_A, 0.043179, 6); _is(U_B, 0.045074, 6)
_is(U_AB, 0.00193, 5); _is(R_AB, 0.9916, 4); _is(DT_BAR, 0.17833, 5)
_is(U_DT, 0.0060, 4); _is(U_DT_DIRECT, 0.0060, 4); _is(U_DT_IND, 0.0624, 4)
# the masses on one scale
_is(100 * UR_M1, 0.57747, 5); _is(100 * UR_M2, 0.57807, 5); _is(100 * UR_RATIO, 0.031, 3)
_is(100 * UR_RATIO_IND, 0.82, 2); _is(R_M, 0.99855, 5)
# one coin
_is(U_0, 0.011547, 6); _is(U_R0, 0.0028868, 7); _is(U_DC, 0.011902, 6); _is(1e4 * COV_DH, 1.3333, 4)
_is(R_DH, 0.941, 3); _is(RHO_C, 7.25712, 5); _is(100 * UR_RHO_IND, 0.62862, 5); _is(100 * UR_RHO, 0.72395, 5)
_is(100 * (UR_RHO / UR_RHO_IND - 1), 15, 0)
# the pendulum of Chapter 5
_is(R_ELL_D, 0.13, 2); _is(100 * (UC5_COV / UC5 - 1), 3.5, 1); _is(100 * P5_CROSS_SHARE, 7, 0)
# CODATA
_is(1e11 * UR_PE, 1.757, 3); _is(1e10 * UR_PE_IND, 4.37, 2); _is(1e11 * UR_PE_PUB, 1.74, 2)
_is(1e11 * UR_PE_285, 1.748, 3); _is(UR_PE_IND / UR_PE_PUB, 25, 0)
_is(1e10 * UR_NP, 4.01, 2); _is(1e10 * UR_NP_IND, 5.95, 2); _is(1e11 * UR_DP, 1.25, 2)
_is(UR_DP / UR_DP_PUB, 3, 0)
# the lab
_is(LAB_DM, 21.208, 3); _is(LAB_HM, 19.508, 3); _is(100 * LAB_UR_M, 0.29439, 5)
_is(LAB_UD, 0.012477, 6); _is(LAB_UH, 0.018046, 6); _is(LAB_R, 0.592, 3)
_is(LAB_RHO, 7.2555, 4); _is(LAB_RHO, 7.256, 3)
_is(1e4 * LAB_TERMS["m"], 0.08667, 5); _is(1e4 * LAB_TERMS["D"], 0.01384, 5)
_is(1e4 * LAB_TERMS["H"], 0.00856, 5); _is(1e4 * LAB_TERMS["DH"], 0.01289, 5)
_is(100 * LAB_UR_IND, 0.3303, 4); _is(100 * LAB_UR, 0.3492, 4)
_is(LAB_U_RHO, 0.025, 3); _is(LAB_U_RHO, 0.0253, 4); _is(LAB_U_RHO_IND, 0.0240, 4)
_is(100 * (LAB_U_RHO / LAB_U_RHO_IND - 1), 5.7, 1); _is(100 * LAB_CAL_SHARE, 68, 0)
_is(100 * LAB_GEO_IND, 0.150, 3); _is(100 * LAB_GEO, 0.188, 3); _is(LAB_GAP, 65, 0)
_is(R_RZ, -0.01, 2)
# the coin, the pendulum, CODATA and the lab, the steps
_is(1e4 * TERMS_C["m"], 0.01000, 5); _is(1e4 * TERMS_C["D"], 0.01260, 5); _is(1e4 * TERMS_C["H"], 0.37256, 5)
_is(1e4 * TERMS_C["DH"], 0.12895, 5); _is(1e4 * (TERMS_C["m"] + TERMS_C["D"] + TERMS_C["H"]), 0.39516, 5)
_is(1e4 * sum(TERMS_C.values()), 0.52411, 5); _is(RHO_C, 7.2571, 4)
_is(RHO_C * UR_RHO, 0.053, 3); _is(RHO_C * UR_RHO_IND, 0.046, 3)
_is(2 / D_C + 1 / H_C, 0.60712, 5); _is(100 * (2 / D_C + 1 / H_C) * U_0, 0.70104, 5)
_is(100 * 2 * U_R0 / D_C, 0.02722, 5); _is(100 * U_R0 / H_C, 0.14804, 5)
_is(100 * math.sqrt(TERMS_C["m"] + ((2 / D_C + 1 / H_C) * U_0) ** 2 + (2 * U_R0 / D_C) ** 2 + (U_R0 / H_C) ** 2),
    0.72395, 5)
_is(1e4 * UR_RATIO ** 2, 9.667e-4, 7)
_is(P5_U_ELL * 1000, 0.500, 3); _is(P5_U_D * 1000, 1.2583, 4); _is(1e6 * COV_ELL_D, 0.083333, 6)
_is(1e6 * P5_U_D ** 2, 1.583333, 6); _is(R_ELL_D, 0.1325, 4); _is(P5_C["ell"], 12.161, 3)
_is(1e5 * P5_CROSS, 2.4650, 4); _is(UC5, 0.018651, 6); _is(1e4 * UC5 ** 2, 3.4787, 4); _is(UC5_COV, 0.019301, 6)
_is(G5, 9.808, 3); _is(1000 * U_L5, 1.414, 3)
_is(1e10 * UR_ME, 3.0738, 4); _is(1e10 * UR_MP, 3.1089, 4); _is(1e20 * UR_PE ** 2, 0.03086, 5)
_is(math.sqrt(2 * (1 - R_ME_MP)), 0.056, 3)
_is(100 * LAB_URK, 0.2887, 4); _is(LAB_M * LAB_URK, 0.1443, 4); _is(0.05 / R3, 0.0289, 4); _is(LAB_U_M, 0.1472, 4)
_is(LAB_SD, 0.0084, 4); _is(LAB_SH, 0.0303, 4); _is(LAB_SD / math.sqrt(5), 0.0037, 4)
_is(LAB_SH / math.sqrt(5), 0.0136, 4)
# the exercises
_is(EQ_S, 0.025495, 6); _is(EW_S, 0.038471, 6); _is(EQW_S, 0.000975, 6); _is(EQW_R, 0.9941, 4)
_is(EQ_U, 0.011402, 6); _is(EW_U, 0.017205, 6); _is(EQW_U, 0.000195, 6); _is(EWQ_DIF, 0.996, 3)
_is(EWQ_U, 0.0060, 4); _is(EWQ_U_IND, 0.0206, 4); _is(EWQ_S_DIRECT, 0.013416, 6); _is(EWQ_U_DIRECT, 0.0060, 4)
_is(EU_R1, 0.10004, 5); _is(EU_R2, 0.22002, 5); _is(ECOV_R, 0.022, 3); _is(ER_R, 0.9995, 4)
_is(EU_RS, 0.3200, 4); _is(EU_RS_IND, 0.2417, 4); _is(100 * EUR_RATIO, 0.0032, 4); _is(100 * EUR_RATIO_IND, 0.141, 3)
_is(CVC_BAD, -2.4, 1)
_is(EU_A, 0.6708, 4); _is(EU_B, 0.5000, 4); _is(ECOV_AB, 0.24, 2); _is(ER_AB, 0.716, 3)
_is(EU_P, 2.173, 3); _is(EU_P_IND, 1.673, 3); _is(EU_AREA, 526.5, 1); _is(EU_AREA_IND, 402.5, 1)
_is(100 * EUR_AREA, 0.219, 3)
_is(EMA, 50.44, 2); _is(EMB, 34.87, 2); _is(EU_M, 0.028284, 6); _is(ER_MAB, 0.5, 1)
_is(EU_MDIF, 0.0283, 4); _is(EU_MSUM, 0.0490, 4); _is(EM_RATIO, 1.4465, 4)
_is(100 * EUR_MRATIO, 0.0719, 4); _is(100 * EUR_MRATIO_IND, 0.0986, 4)
_is(E3U, 1.058, 3); _is(E3U_IND, 0.707, 3); _is(E3U_ONE, 1.020, 3)
_is(ET_UZ, 0.0030230, 7); _is(ET_COV_Z, 0.010283, 6); _is(ET_COV, 0.010683, 6); _is(ET_R, 0.44, 2)
_is(ET_U_MEAN, 0.133, 3); _is(ET_U_MEAN_IND, 0.111, 3); _is(100 * ET_Z_SHARE, 96, 0)
_is(EUR_NP_PRINTED, 4.01, 2); _is(EUR_DP_PRINTED, 0.125, 3)
_is(EL_TOT, 0.12196, 5); _is(EL_TOT_IND, 0.10907, 5); _is(EL_UC, 0.0253, 4); _is(EL_UC_IND, 0.0240, 4)
_is(EL_B, 0.2007, 4); _is(EL_B_IND, 0.1655, 4); _is(EL_B_RATIO, 1.213, 3)
_is(100 * EL_T["DH"] / EL_TOT, 11, 0); _is(100 * EL_T["DH"] / EL_B ** 2, 32, 0)


if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and isinstance(v, (int, float)):
            print(f"{k:14s} {v!r}")
    print("TA", TA, "TB", TB)
    print({k: v * 1e4 for k, v in TERMS_C.items()})
