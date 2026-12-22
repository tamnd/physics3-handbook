"""F2, Chapter 8: the numbers of the chapter on combining measurements, shared by its figures.

Every number the text prints is computed here from unrounded inputs and checked at the end by an assert. The values of
g from the second pendulum, the phone at rest, the short and the long pendulum, the free-fall lab and the sets of
consistent results are simulated, as the text and the captions say; each comes from random.Random with the seed given
beside it, or is stated as a simulated value. The values of G come from data/F2/codata-g and those of h from
data/F2/planck-2017.
"""

import csv
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _f2_05 as _p5                            # noqa: E402
import _f2_06 as _p6                            # noqa: E402
import _f2_07 as _p7                            # noqa: E402

R3 = math.sqrt(3)
_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "F2")


# ---- general tools ----
def wmean(x, u):
    """The weighted mean of independent results, its standard uncertainty, chi-square and the Birge ratio."""
    w = [1 / v ** 2 for v in u]
    sw = sum(w)
    m = sum(wi * xi for wi, xi in zip(w, x)) / sw
    chi2 = sum(wi * (xi - m) ** 2 for wi, xi in zip(w, x))
    rb = math.sqrt(chi2 / (len(x) - 1)) if len(x) > 1 else float("nan")
    return m, 1 / math.sqrt(sw), chi2, rb


def plain_mean(x):
    """The unweighted mean and its experimental standard deviation of the mean."""
    n = len(x)
    m = sum(x) / n
    s = math.sqrt(sum((v - m) ** 2 for v in x) / (n - 1))
    return m, s / math.sqrt(n)


def gamma_p(a, x):
    """The regularized lower incomplete gamma function P(a, x), by its series or its continued fraction."""
    if x <= 0:
        return 0.0
    if x < a + 1:
        term = total = 1 / a
        k = a
        while abs(term) > 1e-16 * abs(total):
            k += 1
            term *= x / k
            total += term
        return total * math.exp(-x + a * math.log(x) - math.lgamma(a))
    b, c, d = x + 1 - a, 1e300, 1 / (x + 1 - a)
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = 1 / d if abs(d) > 1e-300 else 1e300
        c = b + an / c if abs(c) > 1e-300 else 1e-300
        h *= d * c
        if abs(d * c - 1) < 1e-16:
            break
    return 1 - math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi2_sf(x, nu):
    """The probability that chi-square with nu degrees of freedom exceeds x."""
    return 1 - gamma_p(nu / 2, x / 2)


def chi2_quantile(p, nu):
    """The value that chi-square with nu degrees of freedom stays below with the probability p, by bisection."""
    lo, hi = 0.0, 10.0 * nu + 100
    for _ in range(200):
        mid = (lo + hi) / 2
        if 1 - chi2_sf(mid, nu) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def gls2(x1, u1, x2, u2, r):
    """The weighted mean of two results with the correlation coefficient r: the weight of x1, the mean and its u."""
    c = r * u1 * u2
    den = u1 ** 2 + u2 ** 2 - 2 * c
    w1 = (u2 ** 2 - c) / den
    return w1, w1 * x1 + (1 - w1) * x2, math.sqrt((u1 ** 2 * u2 ** 2 - c ** 2) / den)


def mean_n(x, V):
    """The weighted mean of n results with the uncertainty matrix V, its u and chi-square (generalized)."""
    n = len(x)
    A = [list(row) + [1.0 if i == j else 0.0 for j in range(n)] for i, row in enumerate(V)]
    for i in range(n):                          # Gauss-Jordan inverse
        p = max(range(i, n), key=lambda k: abs(A[k][i]))
        A[i], A[p] = A[p], A[i]
        f = A[i][i]
        A[i] = [v / f for v in A[i]]
        for k in range(n):
            if k != i:
                g = A[k][i]
                A[k] = [a - g * b for a, b in zip(A[k], A[i])]
    W = [row[n:] for row in A]
    s = sum(sum(row) for row in W)
    m = sum(sum(W[i][j] * x[j] for j in range(n)) for i in range(n)) / s
    e = [v - m for v in x]
    chi2 = sum(e[i] * W[i][j] * e[j] for i in range(n) for j in range(n))
    return m, 1 / math.sqrt(s), chi2


# ---- result A: the phone pendulum of Chapters 5 and 7 ----
G_A = _p7.G5                                    # m/s^2
U_A = _p7.UC5_COV                               # with the covariance of ell and d of Chapter 7
C_ELL, C_D = _p7.P5_C["ell"], _p7.P5_C["d"]     # (m/s^2)/m
U_CLASS = _p7.U_CLASS                           # m: the class of the steel tape, shared by every length it reads

# ---- the free-fall lab (sec:cmb-free-fall-lab), simulated readings ----
FF_G_TRUE, FF_H_TRUE = 9.8100, 1.0000            # the simulated truth
FF_C_SOUND = 343.0                              # m/s, the speed of sound near 20 degC
FF_PATH = 1.00                                  # m, from the floor to the phone on the table
FF_DELAY = FF_PATH / FF_C_SOUND                 # s, the late sound of the impact
FF_T_TRUE = math.sqrt(2 * FF_H_TRUE / FF_G_TRUE)
_rng = random.Random(20260801)
FF_T = [round(FF_T_TRUE + FF_DELAY + _rng.gauss(0, 0.0020), 3) for _ in range(10)]
FF_N = len(FF_T)
FF_TBAR = sum(FF_T) / FF_N
FF_S = math.sqrt(sum((t - FF_TBAR) ** 2 for t in FF_T) / (FF_N - 1))
FF_ST = FF_S / math.sqrt(FF_N)                  # s, Type A
FF_H = 1.000                                    # m, read on the tape
FF_UH_ENDS = math.sqrt(2) * 0.0005 / R3         # two ends read to the nearest mm
FF_UH_BALL = 0.002 / R3                         # the bottom of the ball over the edge of the ruler, +-2 mm
FF_UH = math.sqrt(U_CLASS ** 2 + FF_UH_ENDS ** 2 + FF_UH_BALL ** 2)
G_F = 2 * FF_H / FF_TBAR ** 2
FF_CH = 2 / FF_TBAR ** 2                        # dg/dH
FF_CT = -4 * FF_H / FF_TBAR ** 3                # dg/dt
FF_UGH, FF_UGT = FF_CH * FF_UH, abs(FF_CT) * FF_ST
U_F = math.hypot(FF_UGH, FF_UGT)
FF_SHIFT = G_F - 2 * FF_H / (FF_TBAR - FF_DELAY) ** 2   # the change of g that the late sound makes

# ---- the difference of A and F, with and without the shared tape (ex:cmb-difference) ----
D_AF = G_F - G_A
U_D_IND = math.hypot(U_A, U_F)
COV_AF = (C_ELL + C_D) * FF_CH * U_CLASS ** 2   # one class error in ell, d and H
R_AF = COV_AF / (U_A * U_F)
U_D_COV = math.sqrt(U_A ** 2 + U_F ** 2 - 2 * COV_AF)
Z_IND, Z_COV = D_AF / U_D_IND, D_AF / U_D_COV
WM_AF, UWM_AF, CHI2_AF, RB_AF = wmean([G_A, G_F], [U_A, U_F])

# ---- three values of g (ex:cmb-three, ex:cmb-chi2), simulated B and C ----
G_B, U_B = 9.8160, 0.0108                       # a classmate's pendulum of 2 m, simulated
G_C, U_C = 9.7790, 0.0350                       # a second phone at rest, its accelerometer, simulated
X3, U3 = [G_A, G_B, G_C], [U_A, U_B, U_C]
W3 = [1 / v ** 2 for v in U3]
SW3 = sum(W3)
WM3, UWM3, CHI2_3, RB3 = wmean(X3, U3)
PM3, UPM3 = plain_mean(X3)
UPM3P = math.sqrt(sum(v * v for v in U3)) / len(U3)   # u of the plain mean, propagated from the three u (mis:cmb-plain-mean)
P_CHI2_3 = chi2_sf(CHI2_3, 2)
SHARE3 = [w / SW3 for w in W3]

# ---- one result far off: the three and the free fall (ex:cmb-far-off) ----
X4, U4 = X3 + [G_F], U3 + [U_F]
WM4, UWM4, CHI2_4, RB4 = wmean(X4, U4)
P_CHI2_4 = chi2_sf(CHI2_4, 3)
UWM4_EXP = RB4 * UWM4
RES4 = [(x - WM4) / u for x, u in zip(X4, U4)]

# ---- the variance of a combination of two results against the weight (fig:cmb-variance-weight) ----
def var_comb(a, u1=U_A, u2=U_B):
    """The variance of a x1 + (1 - a) x2 for independent results."""
    return a ** 2 * u1 ** 2 + (1 - a) ** 2 * u2 ** 2


A_BEST = U_B ** 2 / (U_A ** 2 + U_B ** 2)

# ---- two correlated results: a short and a long pendulum, one bent hook (ex:cmb-correlated), simulated ----
CR_L1, CR_L2 = 0.400, 2.000                     # m
CR_G1, CR_G2 = 9.7905, 9.8062                   # m/s^2, simulated
CR_I1, CR_I2 = 0.0080, 0.0030                   # m/s^2, the independent parts
CR_U0 = 0.0015 / R3                             # m, the bent hook, +-1.5 mm, the same in both lengths
CR_S1, CR_S2 = CR_G1 / CR_L1 * CR_U0, CR_G2 / CR_L2 * CR_U0
CR_U1, CR_U2 = math.hypot(CR_S1, CR_I1), math.hypot(CR_S2, CR_I2)
CR_COV = CR_S1 * CR_S2
CR_R = CR_COV / (CR_U1 * CR_U2)
CR_W1, CR_M, CR_UM = gls2(CR_G1, CR_U1, CR_G2, CR_U2, CR_R)
CR_M_IND, CR_UM_IND, _c2, _rb = wmean([CR_G1, CR_G2], [CR_U1, CR_U2])
CR_R_EDGE = CR_U2 / CR_U1                       # above this r the mean leaves the interval

# ---- the Birge ratio of simulated consistent data (fig:cmb-birge-n) ----
BN_NS = list(range(2, 21))


def rb_quantile(p, n):
    """The quantile of R_B for n consistent results with right uncertainties."""
    return math.sqrt(chi2_quantile(p, n - 1) / (n - 1))


_rng_b = random.Random(20260802)
BN_SIM = {}
for _n in BN_NS:
    _rbs = []
    for _ in range(2000):
        _u = [0.5 + _rng_b.random() for _ in range(_n)]
        _x = [_rng_b.gauss(0, v) for v in _u]
        _rbs.append(wmean(_x, _u)[3])
    _rbs.sort()
    BN_SIM[_n] = (_rbs[len(_rbs) // 2], _rbs[int(0.95 * len(_rbs))])
RB95 = {n: rb_quantile(0.95, n) for n in (2, 3, 4, 5, 8, 14, 16)}
RB50 = {n: rb_quantile(0.50, n) for n in (3, 4, 16)}

# ---- G (sec:cmb-big-g), from data/F2/codata-g ----
with open(os.path.join(_DATA, "codata-g", "extract", "g.csv"), newline="") as _f:
    G_ROWS = list(csv.DictReader(_f))
G_ID = [r["id"] for r in G_ROWS]
G_X = [float(r["G"]) for r in G_ROWS]           # 1e-11 m^3 kg^-1 s^-2
G_U = [float(r["u"]) for r in G_ROWS]
G_YEAR = [int(r["year"]) for r in G_ROWS]
G_METHOD = [r["method"] for r in G_ROWS]
G_N = len(G_X)
G_R = {("NIST-82", "LANL-97"): 0.351, ("HUST-05", "HUST-09"): 0.134, ("HUST-09", "HUST_T-18"): 0.068}
G_V = [[G_U[i] ** 2 if i == j else 0.0 for j in range(G_N)] for i in range(G_N)]
for (_a, _b), _r in G_R.items():
    _i, _j = G_ID.index(_a), G_ID.index(_b)
    G_V[_i][_j] = G_V[_j][_i] = _r * G_U[_i] * G_U[_j]
G_M, G_UM, G_CHI2 = mean_n(G_X, G_V)
G_RB = math.sqrt(G_CHI2 / (G_N - 1))
G_M_IND, G_UM_IND, G_CHI2_IND, G_RB_IND = wmean(G_X, G_U)
G_EXP = 3.9                                     # the expansion factor of CODATA 2018 and 2022
G_UM_EXP = G_EXP * G_UM
G_CHI2_EXP = G_CHI2 / G_EXP ** 2
G_RB_EXP = G_RB / G_EXP
G_RES = {i: (x - G_M) / u for i, x, u in zip(G_ID, G_X, G_U)}
G_CODATA, G_U_CODATA = 6.67430, 0.00015
G_P_CHI2 = chi2_sf(G_CHI2, G_N - 1)
G_P_EXP = chi2_sf(G_CHI2_EXP, G_N - 1)
G_SPREAD = max(G_X) - min(G_X)
G_UR_MIN = min(u / x for u, x in zip(G_U, G_X))
G_RANGE_REL = G_SPREAD / G_M
G_N_OUT = sum(1 for v in G_RES.values() if abs(v) > 2)
G_EXP_MIN = max(abs(v) for v in G_RES.values()) / 2   # the factor that brings every residual to 2 or less
# the methods
G_TORSION = [i for i, m in enumerate(G_METHOD) if "torsion" in m.lower()]
G_OTHER = [i for i in range(G_N) if i not in G_TORSION]

# ---- h (sec:cmb-planck), from data/F2/planck-2017 ----
with open(os.path.join(_DATA, "planck-2017", "extract", "planck.csv"), newline="") as _f:
    H_ROWS = list(csv.DictReader(_f))
H_ID = [r["id"] for r in H_ROWS]
H_X = [float(r["h_J_s"]) * 1e34 for r in H_ROWS]        # 1e-34 J s
H_U = [float(r["u_h_J_s"]) * 1e34 for r in H_ROWS]
H_METHOD = [r["method"] for r in H_ROWS]
H_UR = [float(r["ur_printed"]) for r in H_ROWS]
H_M, H_UM, H_CHI2, H_RB = wmean(H_X, H_U)
_k = [i for i, m in enumerate(H_METHOD) if m.startswith("Kibble")]
_s = [i for i, m in enumerate(H_METHOD) if m == "XRCD"]
H_MK, H_UMK, H_CHI2K, H_RBK = wmean([H_X[i] for i in _k], [H_U[i] for i in _k])
H_MS, H_UMS, H_CHI2S, H_RBS = wmean([H_X[i] for i in _s], [H_U[i] for i in _s])
H_D = H_MK - H_MS
H_UD = math.hypot(H_UMK, H_UMS)
H_ZETA = H_D / H_UD
H_P_CHI2 = chi2_sf(H_CHI2, len(H_X) - 1)
H_EXP = 1.7
H_UM_EXP = H_EXP * H_UM
H_CODATA, H_U_CODATA = 6.626070150, 0.000000069
H_FIXED = 6.62607015
H_N5 = sum(1 for v in H_UR if v <= 5e-8)
H_N2 = sum(1 for v in H_UR if v <= 2e-8)
H_RES = {i: (x - H_M) / u for i, x, u in zip(H_ID, H_X, H_U)}
H_RES_EXP_MAX = max(abs(v) for v in H_RES.values()) / H_EXP
H_D_REL = H_D / H_M                             # the gap of the methods, relative
H_ABOVE = (H_M - H_CODATA) / H_UM               # our mean above the CODATA value, in our u
H_UR_M = H_UM / H_M

# ---- G: the pair of ex:cmb-g-pair and the subsets of the text and the exercises ----
GP_D = G_X[G_ID.index("JILA-18")] - G_X[G_ID.index("BIPM-14")]
GP_UD = math.hypot(G_U[G_ID.index("JILA-18")], G_U[G_ID.index("BIPM-14")])
GP_Z = GP_D / GP_UD
GP_UD_EXP = G_EXP * GP_UD
GP_Z_EXP = GP_D / GP_UD_EXP
G_U_BIRGE = G_RB * G_UM                         # Birge's own rule
G_UR_EXP = G_UM_EXP / G_M


def g_subset(idx):
    """The generalized weighted mean, u, chi2 and R_B of a subset of the values of G, with the correlations."""
    x = [G_X[i] for i in idx]
    v = [[G_V[i][j] for j in idx] for i in idx]
    m, um, c2 = mean_n(x, v)
    return m, um, c2, math.sqrt(c2 / (len(idx) - 1))


G_DROP = [i for i in range(G_N) if G_ID[i] not in ("BIPM-14", "JILA-18")]
G_M14, G_UM14, G_CHI2_14, G_RB14 = g_subset(G_DROP)
G_MT, G_UMT, G_CHI2_T, G_RBT = g_subset(G_TORSION)
G_MO, G_UMO, G_CHI2_O, G_RBO = g_subset(G_OTHER)
G_DTO = G_MT - G_MO
G_UDTO = math.hypot(G_UMT, G_UMO)               # the two groups share no correlated pair
G_ZTO = G_DTO / G_UDTO

# ---- A and B, and the plain mean at a = 1/2 (sec:cmb-two-results, sec:cmb-weighted-mean) ----
D_AB = G_B - G_A
U_D_AB = math.hypot(U_A, U_B)
Z_AB = D_AB / U_D_AB
U_MIN_AB = math.sqrt(var_comb(A_BEST))
M_AB = A_BEST * G_A + (1 - A_BEST) * G_B
U_HALF_AB = math.sqrt(var_comb(0.5))
W3_ROUND = [2700.0, 8600.0, 820.0]
WM3_ROUND = sum(w * x for w, x in zip(W3_ROUND, X3)) / sum(W3_ROUND)
WSUM3 = sum(w * x for w, x in zip(W3, X3))
W4 = [1 / v ** 2 for v in U4]
WSUM4 = sum(w * x for w, x in zip(W4, X4))
SW4 = sum(W4)
WM4_SHIFT = WM4 - WM3

# ---- the lab: what would explain the gap, and what the sound does ----
FF_H_NEED = -D_AF / G_F * FF_H                  # m, how short H would have to read
FF_REL_SHIFT = -FF_SHIFT / (G_F - FF_SHIFT)
WM_AF_FROM_A, WM_AF_FROM_F = G_A - WM_AF, WM_AF - G_F

# ---- exr:cmb-lab-result: a first correction of the sound, the delay known to +-0.3 ms ----
LR_UDELAY = 0.0003 / R3
LR_T = FF_TBAR - FF_DELAY
LR_UT = math.hypot(FF_ST, LR_UDELAY)
LR_G = 2 * FF_H / LR_T ** 2
LR_CT = -4 * FF_H / LR_T ** 3
LR_CH = 2 / LR_T ** 2
LR_U = math.hypot(LR_CH * FF_UH, LR_CT * LR_UT)
LR_D = LR_G - G_A
LR_UD = math.hypot(LR_U, U_A)
LR_Z = LR_D / LR_UD
LR_WM, LR_UWM, LR_CHI2, LR_RB = wmean([G_A, LR_G], [U_A, LR_U])

# ---- exr:cmb-predict-check: the values of the Predict ----
PR_X, PR_U = [9.81, 9.78], [0.02, 0.04]
PR_WM, PR_UWM, PR_CHI2, PR_RB = wmean(PR_X, PR_U)
PR_Z = (PR_X[1] - PR_X[0]) / math.hypot(*PR_U)

# ---- exr:cmb-scales: one parcel on two kitchen scales, simulated, kg ----
SC_X, SC_U = [1.254, 1.262], [0.004, 0.003]
SC_Z = (SC_X[1] - SC_X[0]) / math.hypot(*SC_U)
SC_WM, SC_UWM, SC_CHI2, SC_RB = wmean(SC_X, SC_U)

# ---- exr:cmb-thermometers: one water bath, three thermometers, simulated, degC ----
TH_X, TH_U = [20.4, 20.12, 20.6], [0.3, 0.05, 0.2]
TH_WM, TH_UWM, TH_CHI2, TH_RB = wmean(TH_X, TH_U)
TH_RES = [(x - TH_WM) / u for x, u in zip(TH_X, TH_U)]
TH_P = chi2_sf(TH_CHI2, 2)

# ---- exr:cmb-resistors: one resistor, five students, simulated, ohm ----
RS_X, RS_U = [99.82, 99.90, 99.86, 100.31, 99.79], [0.05, 0.08, 0.04, 0.10, 0.06]
RS_WM, RS_UWM, RS_CHI2, RS_RB = wmean(RS_X, RS_U)
RS_RES = [(x - RS_WM) / u for x, u in zip(RS_X, RS_U)]
RS_WM4, RS_UWM4, RS_CHI2_4, RS_RB4 = wmean(RS_X[:3] + RS_X[4:], RS_U[:3] + RS_U[4:])
RS_LEAD = 0.42                                  # ohm, the two leads of the fourth student, measured
RS_X_CORR = RS_X[:3] + [RS_X[3] - RS_LEAD] + RS_X[4:]
RS_WMC, RS_UWMC, RS_CHI2_C, RS_RBC = wmean(RS_X_CORR, RS_U)

# ---- exr:cmb-tree: the three heights of the tree lab of Chapter 6, with their shared inputs ----
TR_X = [r["H"] for r in _p6.LAB]
TR_U = [r["u"] for r in _p6.LAB]
TR_CTH = [r["c_th"] for r in _p6.LAB]
TR_V = [[(TR_U[i] ** 2 if i == j else _p6.U_HE ** 2 + TR_CTH[i] * TR_CTH[j] * _p6.U_CAL ** 2)
         for j in range(3)] for i in range(3)]
TR_R = [[TR_V[i][j] / (TR_U[i] * TR_U[j]) for j in range(3)] for i in range(3)]
TR_M, TR_UM, TR_CHI2 = mean_n(TR_X, TR_V)
TR_M_IND, TR_UM_IND, TR_CHI2_IND, TR_RB_IND = wmean(TR_X, TR_U)
TR_TRUE = _p6.TOP_TRUE
TR_Z = (TR_M - TR_TRUE) / TR_UM


def _wts(V):
    """The weights of the generalized mean: the row sums of the inverse of V over the sum of all its elements."""
    n = len(V)
    a = [list(r) + [1.0 if i == j else 0.0 for j in range(n)] for i, r in enumerate(V)]
    for c in range(n):
        p = max(range(c, n), key=lambda k: abs(a[k][c]))
        a[c], a[p] = a[p], a[c]
        piv = a[c][c]
        a[c] = [v / piv for v in a[c]]
        for k in range(n):
            if k != c:
                f = a[k][c]
                a[k] = [v - f * w for v, w in zip(a[k], a[c])]
    inv = [r[n:] for r in a]
    rows = [sum(r) for r in inv]
    tot = sum(rows)
    return [v / tot for v in rows]


TR_W = _wts(TR_V)

# ---- fig:cmb-bars (mis:cmb-touching-bars): bars of +-u that touch, and bars that overlap with a correlation ----
BA_X, BA_U = [10.0, 10.7], [0.3, 0.4]
BA_Z = (BA_X[1] - BA_X[0]) / math.hypot(*BA_U)
BO_X, BO_U, BO_R = [10.0, 10.4], [0.3, 0.4], 0.9
BO_UD = math.sqrt(BO_U[0] ** 2 + BO_U[1] ** 2 - 2 * BO_R * BO_U[0] * BO_U[1])
BO_Z = (BO_X[1] - BO_X[0]) / BO_UD
BO_Z_IND = (BO_X[1] - BO_X[0]) / math.hypot(*BO_U)


# ---- what the text prints of the lab correction and the tree ----
LR_UGH, LR_UGT = LR_CH * FF_UH, abs(LR_CT) * LR_UT
LR_SHARE_F = (1 / LR_U ** 2) / (1 / LR_U ** 2 + 1 / U_A ** 2)
TR_Z_IND = (TR_M_IND - TR_TRUE) / TR_UM_IND
RES3 = [(x - WM3) / u for x, u in zip(X3, U3)]


# ---- every printed number, at its printed precision ----
def _is(x, printed, nd):
    assert round(x, nd) == printed, (x, printed)


# index and sec:cmb-two-results
_is(G_A, 9.8085, 4); _is(U_A, 0.0193, 4); _is(G_F, 9.6905, 4); _is(U_F, 0.0290, 4); _is(-D_AF, 0.118, 3)
_is(G_A, 9.808494, 6); _is(U_A, 0.0193009, 7); _is(G_F, 9.690463, 6); _is(U_F, 0.0289525, 7)
_is(1000 * U_CLASS, 0.288675, 6); _is(D_AF, -0.118031, 6); _is(U_D_IND, 0.034796, 6); _is(Z_IND, -3.39, 2)
_is(C_ELL, 12.1613, 4); _is(C_ELL + C_D, 24.3226, 4); _is(FF_CH, 9.69046, 5); _is(1e5 * COV_AF, 1.9641, 4)
_is(R_AF, 0.035, 3); _is(U_D_COV, 0.034227, 6); _is(Z_COV, -3.45, 2); _is(D_AF, -0.1180, 4)
_is(U_D_IND, 0.0348, 4); _is(U_D_COV, 0.0342, 4); _is(Z_AB, 0.34, 2); _is(G_B, 9.8160, 4)
_is(G_UR_MIN * 1e5, 1.2, 1); _is(G_RANGE_REL * 1e4, 5.5, 1)
# sec:cmb-weighted-mean
_is(A_BEST, 0.238, 3); _is(100 * (1 - A_BEST), 76, 0); _is(U_MIN_AB, 0.00942, 5); _is(U_HALF_AB, 0.0111, 4)
_is(PM3, 9.8012, 4); _is(UPM3P, 0.0138, 4)
_is(U_A, 0.019300867, 9); _is(W3[0], 2684.3946, 4); _is(W3[1], 8573.3882, 4); _is(W3[2], 816.3265, 4)
_is(SW3, 12074.1093, 4); _is(WSUM3, 118469.104, 3); _is(WM3, 9.81183, 5); _is(UWM3, 0.009101, 6)
_is(100 * SHARE3[0], 22.2, 1); _is(100 * SHARE3[1], 71.0, 1); _is(100 * SHARE3[2], 6.8, 1)
_is(WM3_ROUND, 9.81182, 5); _is(WM3, 9.8118, 4); _is(UWM3, 0.0091, 4)
# sec:cmb-consistency
_is(WM3, 9.811830, 6); _is(RES3[0], -0.173, 3); _is(RES3[1], 0.386, 3); _is(RES3[2], -0.938, 3)
_is(CHI2_3, 1.06, 2); _is(RB3, 0.73, 2); _is(P_CHI2_3, 0.59, 2); _is(RB50[3], 0.83, 2)
_is(RB95[2], 1.96, 2); _is(RB95[3], 1.73, 2); _is(RB95[4], 1.61, 2); _is(RB95[5], 1.54, 2); _is(RB95[8], 1.42, 2)
_is(RB95[14], 1.31, 2); _is(RB95[16], 1.29, 2)
_is(U_F, 0.02895252, 8); _is(W4[3], 1192.9638, 4); _is(SW4, 13267.0731, 4); _is(WSUM4, 130029.48, 2)
_is(WM4, 9.80092, 5); _is(UWM4, 0.008682, 6); _is(WM4, 9.8009, 4); _is(UWM4, 0.0087, 4)
_is(RES4[0], 0.393, 3); _is(RES4[1], 1.397, 3); _is(RES4[2], -0.626, 3); _is(RES4[3], -3.815, 3)
_is(CHI2_4, 17.05, 2); _is(RB4, 2.38, 2); _is(P_CHI2_4, 0.0007, 4); _is(RES4[3] ** 2, 14.55, 2)
_is(-WM4_SHIFT, 0.0109, 4); _is(-WM4_SHIFT / UWM3, 1.2, 1); _is(UWM4_EXP, 0.0207, 4)
# sec:cmb-correlated
_is(1000 * CR_U0, 0.866025, 6); _is(CR_S1, 0.0211971, 7); _is(CR_S2, 0.00424621, 8)
_is(CR_U1, 0.0226565, 7); _is(CR_U2, 0.00519907, 8); _is(1e5 * CR_COV, 9.0007, 4); _is(CR_R, 0.764, 3)
_is(CR_R_EDGE, 0.229, 3); _is(1e5 * CR_U2 ** 2, 2.703, 3); _is(1e5 * CR_U1 ** 2, 51.332, 3)
_is(2e5 * CR_COV, 18.001, 3); _is(1e5 * CR_COV, 9.001, 3)
_is(CR_W1, -0.1748, 4); _is(CR_M, 9.80894, 5); _is(CR_UM, 0.00400, 5); _is(CR_M_IND, 9.80541, 5)
_is(CR_UM_IND, 0.00507, 5); _is(CR_M - CR_M_IND, 0.0035, 4); _is(CR_M, 9.8089, 4); _is(CR_UM, 0.0040, 4)
_is(CR_M_IND, 9.8054, 4); _is(CR_UM_IND, 0.0051, 4); _is(CR_U1, 0.0227, 4); _is(CR_U2, 0.0052, 4)
# sec:cmb-big-g
_is(G_N, 16, 0); _is(min(G_X), 6.67191, 5); _is(max(G_X), 6.67559, 5); _is(G_SPREAD / G_M / G_UR_MIN, 48, 0)
_is(1e5 * G_UR_MIN, 1.15, 2); _is(G_M, 6.674300, 6); _is(G_UM, 0.000038, 6); _is(G_CHI2, 195.7, 1)
_is(G_RB, 3.61, 2); _is(G_M_IND, 6.674290, 6); _is(G_RB_IND, 3.63, 2); _is(G_N_OUT, 9, 0)
_is(G_RES["BIPM-14"], 7.75, 2); _is(G_RES["JILA-18"], -6.80, 2); _is(G_RES["BIPM-14"], 7.748, 3)
_is(G_EXP_MIN, 3.87, 2); _is(G_UM_EXP, 0.000148, 6); _is(G_CHI2_EXP, 12.9, 1); _is(G_RB_EXP, 0.93, 2)
_is(G_P_EXP, 0.61, 2); _is(1e5 * G_UR_EXP, 2.2, 1); _is(G_U_BIRGE, 0.000137, 6)
_is(G_X[G_ID.index("BIPM-14")], 6.67554, 5); _is(G_U[G_ID.index("BIPM-14")], 0.00016, 5)
_is(G_X[G_ID.index("JILA-18")], 6.67260, 5); _is(G_U[G_ID.index("JILA-18")], 0.00025, 5)
_is(GP_D, -0.00294, 5); _is(GP_UD, 0.00029682, 8); _is(GP_Z, -9.9, 1); _is(GP_UD_EXP, 0.0011576, 7)
_is(GP_Z_EXP, -2.54, 2); _is(-GP_Z / G_EXP, 2.5, 1)
_is(G_RB14, 2.61, 2); _is(len(G_TORSION), 12, 0); _is(G_RBT, 3.6, 1); _is(G_RBO, 3.6, 1)
_is(1e6 * G_UM / G_M, 5.7, 1)
# sec:cmb-planck
_is(H_M, 6.626070157, 9); _is(H_UM, 0.000000038, 9); _is(1e9 * H_UR_M, 5.7, 1); _is(H_CHI2, 23.4, 1)
_is(H_RB, 1.83, 2); _is(H_P_CHI2, 0.0015, 4); _is(H_RES["IAC-17"], 3.26, 2); _is(H_RES["NIST-17"], -2.53, 2)
_is(H_RES["NIST-15"], -2.10, 2); _is(max(abs(v) for k, v in H_RES.items()
                                        if k not in ("IAC-17", "NIST-17", "NIST-15")) + 0.05, 1.1, 1)
_is(H_MK, 6.626070064, 9); _is(H_UMK, 0.000000049, 9); _is(H_MS, 6.626070292, 9); _is(H_UMS, 0.000000059, 9)
_is(H_MK, 6.6260700636, 10); _is(H_UMK, 0.0000000488, 10); _is(H_MS, 6.6260702925, 10)
_is(H_UMS, 0.0000000589, 10); _is(H_D, -0.0000002289, 10); _is(H_UD, 0.0000000765, 10); _is(H_ZETA, -2.99, 2)
_is(H_RBK, 1.60, 2); _is(H_RBS, 1.50, 2); _is(H_RES_EXP_MAX, 1.92, 2); _is(H_UM, 0.0000000376, 10)
_is(H_UM_EXP, 0.000000064, 9); _is(H_ABOVE, 0.18, 2); _is(H_N5, 6, 0); _is(H_N2, 4, 0)
_is(-1e9 * H_D_REL, 35, 0)
# sec:cmb-free-fall-lab
_is(FF_TBAR, 0.4543, 4); _is(1000 * FF_S, 1.9465, 4); _is(1000 * FF_ST, 0.61554, 5); _is(1000 * U_CLASS, 0.28868, 5)
_is(1000 * FF_UH_ENDS, 0.40825, 5); _is(1000 * FF_UH_BALL, 1.1547, 4); _is(1000 * FF_UH, 1.2583, 4)
_is(FF_CH, 9.690463, 6); _is(FF_CT, -42.6611, 4); _is(FF_UGH, 0.012194, 6); _is(FF_UGT, 0.026260, 6)
_is(U_F, 0.028953, 6); _is(G_F, 9.690, 3); _is(U_F, 0.029, 3); _is(1000 * FF_TBAR, 454.3, 1)
_is(FF_UGH, 0.0122, 4); _is(FF_UGT, 0.0263, 4); _is(U_A, 0.019301, 6)
_is(WM_AF, 9.7722, 4); _is(UWM_AF, 0.0161, 4); _is(RB_AF, 3.39, 2); _is(WM_AF_FROM_A, 0.0363, 4)
_is(WM_AF_FROM_F, 0.0817, 4); _is(WM_AF_FROM_A / UWM_AF, 2.3, 1); _is(WM_AF_FROM_F / UWM_AF, 5.1, 1)
_is(1000 * FF_H_NEED, 12.2, 1); _is(FF_H_NEED / FF_UH, 9.7, 1); _is(1000 * FF_DELAY, 2.9155, 4)
_is(1000 * FF_DELAY, 2.9, 1); _is(100 * FF_REL_SHIFT, 1.3, 1); _is(-FF_SHIFT, 0.1256, 4)
_is(200 * 0.001 / FF_TBAR, 0.4, 1)
# sec:cmb-misconceptions
_is(BA_Z, 1.4, 1); _is(BO_UD, 0.184, 3); _is(BO_Z, 2.17, 2); _is(BO_Z_IND, 0.8, 1); _is(math.sqrt(2), 1.41, 2)
_is(TR_UM_IND, 0.101, 3); _is(TR_UM, 0.130, 3)
# the exercises and their solutions
_is(PR_WM, 9.804, 3); _is(PR_UWM, 0.0179, 4); _is(PR_Z, -0.67, 2)
_is(SC_Z, 1.6, 1); _is(1 / SC_U[1] ** 2, 111111, 0); _is(sum(1 / v ** 2 for v in SC_U), 173611, 0)
_is(SC_WM, 1.2591, 4); _is(SC_UWM, 0.0024, 4)
_is(1 / TH_U[0] ** 2, 11.111, 3); _is(sum(1 / v ** 2 for v in TH_U), 436.111, 3); _is(TH_WM, 20.1546, 4)
_is(TH_WM, 20.155, 3); _is(TH_UWM, 0.048, 3); _is(TH_RES[0], 0.82, 2); _is(TH_RES[1], -0.69, 2)
_is(TH_RES[2], 2.23, 2); _is(TH_CHI2, 6.11, 2); _is(TH_RB, 1.75, 2); _is(TH_P, 0.047, 3)
_is(1 / RS_U[4] ** 2, 277.78, 2); _is(sum(1 / v ** 2 for v in RS_U), 1559.03, 2); _is(RS_WM, 99.870, 3)
_is(RS_UWM, 0.025, 3); _is(RS_CHI2, 22.3, 1); _is(RS_RB, 2.36, 2); _is(RS_RES[0], -1.00, 2)
_is(RS_RES[1], 0.37, 2); _is(RS_RES[2], -0.25, 2); _is(RS_RES[3], 4.40, 2); _is(RS_RES[4], -1.34, 2)
_is(RS_X_CORR[3], 99.89, 2); _is(RS_WMC, 99.843, 3); _is(RS_UWMC, 0.025, 3); _is(RS_CHI2_C, 1.90, 2)
_is(RS_RBC, 0.69, 2)
_is(TR_X[0], 16.803, 3); _is(TR_X[1], 16.595, 3); _is(TR_X[2], 16.328, 3); _is(TR_U[0], 0.169, 3)
_is(TR_U[1], 0.143, 3); _is(TR_U[2], 0.269, 3); _is(TR_CTH[0], 37.271, 3); _is(TR_CTH[1], 30.190, 3)
_is(TR_CTH[2], 45.497, 3); _is(_p6.U_HE, 0.02, 2); _is(math.sqrt(_p6.U_CAL ** 2), 0.0030230, 7)
_is(1e6 * _p6.U_CAL ** 2, 9.1385, 4)
_is(TR_V[0][1], 0.010683, 6); _is(TR_V[0][2], 0.015896, 6); _is(TR_V[1][2], 0.012952, 6)
_is(TR_R[0][1], 0.44, 2); _is(TR_R[0][2], 0.35, 2); _is(TR_R[1][2], 0.34, 2)
_is(TR_W[0], 0.334, 3); _is(TR_W[1], 0.617, 3); _is(TR_W[2], 0.049, 3); _is(TR_M, 16.651, 3)
_is(TR_M_IND, 16.632, 3); _is(TR_TRUE, 16.50, 2); _is(TR_Z, 1.16, 2); _is(TR_Z_IND, 1.30, 2)
_is(100 * (TR_UM / TR_UM_IND - 1), 28, 0)
_is(G_M14, 6.674267, 6); _is(G_UM14, 0.000039, 6); _is(G_CHI2_14, 88.7, 1); _is(G_MT, 6.674355, 6)
_is(G_UMT, 0.000041, 6); _is(G_RBT, 3.59, 2); _is(G_MO, 6.673921, 6); _is(G_UMO, 0.000107, 6)
_is(G_RBO, 3.64, 2); _is(G_UDTO, 0.000114, 6); _is(G_ZTO, 3.80, 2)
_is(LR_T, 0.45138455, 8); _is(LR_T, 0.45138, 5); _is(1000 * LR_UDELAY, 0.173205, 6); _is(1000 * FF_DELAY, 2.91545, 5); _is(1000 * LR_UT, 0.63944, 5)
_is(LR_G, 9.816047, 6); _is(LR_G, 9.8160, 4); _is(LR_CH, 9.81605, 5); _is(LR_CT, -43.4931, 4)
_is(LR_UGH, 0.012352, 6); _is(LR_UGT, 0.027811, 6); _is(LR_U, 0.030431, 6); _is(LR_U, 0.0304, 4)
_is(LR_D, 0.007553, 6); _is(LR_UD, 0.036036, 6); _is(LR_Z, 0.21, 2); _is(1 / U_A ** 2, 2684, 0)
_is(1 / LR_U ** 2, 1080, 0); _is(LR_WM, 9.8107, 4); _is(LR_UWM, 0.0163, 4); _is(LR_RB, 0.21, 2)
_is(100 * LR_SHARE_F, 29, 0); _is(1000 * LR_T, 451.4, 1)


if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and isinstance(v, (int, float)):
            print(f"{k:14s} {v!r}")
    print("FF_T", FF_T)
    print("RES4", RES4, "SHARE3", SHARE3)
    print("RB95", RB95, "RB50", RB50)
    print("BN_SIM", {n: tuple(round(v, 3) for v in BN_SIM[n]) for n in (2, 4, 8, 16, 20)})
    print("G_RES", {k: round(v, 2) for k, v in G_RES.items()})
    print("H_RES", {k: round(v, 2) for k, v in H_RES.items()})
    print("H_X", H_X)
