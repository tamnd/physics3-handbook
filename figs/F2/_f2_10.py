"""F2, Chapter 10: the numbers of the chapter on goodness of fit, shared by its figures.

Every number the text prints is computed here from unrounded inputs and checked at the end by an assert. The spring
and the rubber cord of the opening, the residual patterns, the simulated chi-square values, the ringing glass of the
lab and the data of the exercises are simulated, as the text and the captions say; each comes from random.Random with
the seed given beside it. The pendulum of Chapter 9 is made again here from its seed 9007. The NIST data set Pontius
is read from the folder nist-strd-pontius in the data of this volume.

A line is y = A + B x, as in Chapter 9; the quadratic is y = A + B x + C x^2.
"""

import csv
import json
import math
import os
import random

_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
_DATA = os.path.join(_ROOT, "data")
_VOL = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
TWO_PI2 = 4 * math.pi ** 2


# ---- general tools ----
class Line:
    """The least-squares line y = A + B x, weighted by 1/u_i^2, or with equal weights 1 when u is None."""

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
        self.nu = n - 2
        k = 1.0 if u is not None else self.chi2 / self.nu
        self.uB = math.sqrt(k / self.sxx)
        self.uA = math.sqrt(k * (1 / self.W + self.xm ** 2 / self.sxx))
        self.nres = None if u is None else [d / v for d, v in zip(self.res, u)]

    def at(self, x0):
        return self.A + self.B * x0


def solve(M, v):
    """The solution of the small linear system M p = v, by Gauss elimination with pivoting."""
    n = len(v)
    a = [list(r) + [b] for r, b in zip(M, v)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[p] = a[p], a[i]
        for k in range(i + 1, n):
            f = a[k][i] / a[i][i]
            for j in range(i, n + 1):
                a[k][j] -= f * a[i][j]
    p = [0.0] * n
    for i in reversed(range(n)):
        p[i] = (a[i][n] - sum(a[i][j] * p[j] for j in range(i + 1, n))) / a[i][i]
    return p


def inverse(M):
    n = len(M)
    cols = [solve(M, [1.0 if i == j else 0.0 for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


class Poly:
    """The least-squares polynomial y = sum p_k (x - x0)^k of the degree deg, weighted by 1/u_i^2, or with equal
    weights when u is None. The centre x0 keeps the normal equations well conditioned; coef() gives the powers of x."""

    def __init__(self, x, y, deg, u=None, x0=0.0, scale=1.0):
        n = len(x)
        self.n, self.deg, self.x0, self.scale = n, deg, x0, scale
        w = [1.0] * n if u is None else [1 / v ** 2 for v in u]
        t = [(xi - x0) / scale for xi in x]
        m = deg + 1
        M = [[sum(wi * ti ** (j + k) for wi, ti in zip(w, t)) for k in range(m)] for j in range(m)]
        v = [sum(wi * yi * ti ** j for wi, yi, ti in zip(w, y, t)) for j in range(m)]
        self.p = solve(M, v)
        self.res = [yi - self.at(xi) for xi, yi in zip(x, y)]
        self.chi2 = sum(wi * d * d for wi, d in zip(w, self.res))
        self.nu = n - m
        k = 1.0 if u is not None else self.chi2 / self.nu
        self.cov = [[k * c for c in r] for r in inverse(M)]
        self.nres = None if u is None else [d / vv for d, vv in zip(self.res, u)]

    def at(self, xi):
        t = (xi - self.x0) / self.scale
        return sum(c * t ** j for j, c in enumerate(self.p))


def _gamma_pq(a, x):
    """The regularized incomplete gamma functions (P, Q) = (lower, upper), each computed directly where it is small:
    the series for x < a + 1, the continued fraction otherwise, so that a tail of 1e-16 keeps its digits."""
    if x <= 0:
        return 0.0, 1.0
    lead = math.exp(-x + a * math.log(x) - math.lgamma(a))
    if x < a + 1:
        term = total = 1 / a
        k = a
        while abs(term) > 1e-17 * abs(total):
            k += 1
            term *= x / k
            total += term
        p = total * lead
        return p, 1 - p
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
    q = lead * h
    return 1 - q, q


def gamma_p(a, x):
    """The regularized lower incomplete gamma function P(a, x)."""
    return _gamma_pq(a, x)[0]


def chi2_sf(x, nu):
    """The probability that chi-square with nu degrees of freedom is x or more."""
    return _gamma_pq(nu / 2, x / 2)[1]


def chi2_cdf(x, nu):
    return _gamma_pq(nu / 2, x / 2)[0]


def chi2_pdf(x, nu):
    if x <= 0:
        return 0.0 if nu > 2 else (0.5 if nu == 2 else float("inf"))
    return math.exp((nu / 2 - 1) * math.log(x) - x / 2 - (nu / 2) * math.log(2) - math.lgamma(nu / 2))


def chi2_quantile(p, nu):
    """The value that chi-square with nu degrees of freedom stays below with the probability p, by bisection."""
    lo, hi = 0.0, 10.0 * nu + 100
    for _ in range(200):
        mid = (lo + hi) / 2
        if chi2_cdf(mid, nu) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def sd(a):
    m = sum(a) / len(a)
    return math.sqrt(sum((v - m) ** 2 for v in a) / (len(a) - 1))


def runs(signs):
    """The number of runs of equal signs in a list of +1 and -1."""
    return 1 + sum(1 for a, b in zip(signs, signs[1:]) if a != b)


def runs_cdf(r, n1, n2):
    """The probability of r runs or fewer among n1 plus signs and n2 minus signs in random order."""
    tot = math.comb(n1 + n2, n1)
    s = 0
    for k in range(2, r + 1):
        if k % 2 == 0:
            m = k // 2
            s += 2 * math.comb(n1 - 1, m - 1) * math.comb(n2 - 1, m - 1)
        else:
            m = (k - 1) // 2
            s += math.comb(n1 - 1, m) * math.comb(n2 - 1, m - 1) + math.comb(n1 - 1, m - 1) * math.comb(n2 - 1, m)
    return s / tot


def runs_mean(n1, n2):
    return 1 + 2 * n1 * n2 / (n1 + n2)


# ---- the pendulum of Chapter 9 (simulated, seed 9007), made again: sec:gof-chi-square ----
PE_SEED = 9007
PE_L = [0.300, 0.540, 0.780, 1.020, 1.260, 1.500]     # m
PE_G, PE_C = 9.8100, 0.0800
PE_UL = 0.0005
PE_SIG_T = 0.010
PE_NPER = 20
_r = random.Random(PE_SEED)
PE_LTRUE = [l + _r.gauss(0, PE_UL) for l in PE_L]
PE_PERIODS = []
for _l in PE_LTRUE:
    _t = 2 * math.pi * math.sqrt((_l + PE_C) / PE_G)
    PE_PERIODS.append([round(_t + _r.gauss(0, PE_SIG_T), 3) for _ in range(PE_NPER)])
PE_T = [sum(p) / PE_NPER for p in PE_PERIODS]
PE_UT = [sd(p) / math.sqrt(PE_NPER) for p in PE_PERIODS]
PE_T2 = [t * t for t in PE_T]
PE_UT2 = [2 * t * u for t, u in zip(PE_T, PE_UT)]
_b = Line(PE_L, PE_T2, PE_UT2).B
for _ in range(20):
    PE_UEFF = [math.sqrt(u ** 2 + (_b * PE_UL) ** 2) for u in PE_UT2]
    PE_FIT = Line(PE_L, PE_T2, PE_UEFF)
    if abs(PE_FIT.B - _b) < 1e-15:
        break
    _b = PE_FIT.B
PE_NRES = PE_FIT.nres
PE_SQ = [z * z for z in PE_NRES]
PE_CHI2 = PE_FIT.chi2
PE_NU = PE_FIT.nu
PE_RED = PE_CHI2 / PE_NU
PE_P = chi2_sf(PE_CHI2, PE_NU)
PE_G_FIT = TWO_PI2 / PE_FIT.B

# ---- the opening: a steel spring and a rubber cord (simulated, seed 10001) ----
# Ten loads; both sets use the same scatter, and the cord adds a bend that has no part along 1 and m, so both give
# the same fitted line.
OP_SEED = 10001
OP_M = [0.050 * k for k in range(1, 11)]               # kg
OP_U = 1.0                                             # mm, the standard uncertainty of each length
OP_A_TRUE, OP_B_TRUE = 200.0, 400.0                    # mm, mm/kg
_r = random.Random(OP_SEED)
OP_E = [_r.gauss(0, OP_U) for _ in OP_M]
_mm = sum(OP_M) / len(OP_M)
_q = [(m - _mm) ** 2 for m in OP_M]
_qm = sum(_q) / len(_q)
OP_BEND = 3.0                                          # mm, the largest depth of the bend below its chord
_q = [v - _qm for v in _q]
_qs = OP_BEND / max(abs(v) for v in _q)
OP_Q = [-_qs * v for v in _q]                          # mm, the bend of the cord (largest at the middle)
OP_Y1 = [round(OP_A_TRUE + OP_B_TRUE * m + e, 1) for m, e in zip(OP_M, OP_E)]
OP_Y2 = [round(OP_A_TRUE + OP_B_TRUE * m + q + e, 1) for m, q, e in zip(OP_M, OP_Q, OP_E)]
OP_UU = [OP_U] * len(OP_M)
OP_F1 = Line(OP_M, OP_Y1, OP_UU)
OP_F2 = Line(OP_M, OP_Y2, OP_UU)
OP_Q1 = Poly(OP_M, OP_Y1, 2, OP_UU, x0=_mm)
OP_Q2 = Poly(OP_M, OP_Y2, 2, OP_UU, x0=_mm)
OP_P1 = chi2_sf(OP_F1.chi2, OP_F1.nu)
OP_P2 = chi2_sf(OP_F2.chi2, OP_F2.nu)
OP_DCHI_1 = OP_F1.chi2 - OP_Q1.chi2
OP_DCHI_2 = OP_F2.chi2 - OP_Q2.chi2
OP_SIGNS2 = [1 if d > 0 else -1 for d in OP_F2.res]
OP_RUNS2 = runs(OP_SIGNS2)
OP_NPLUS2 = OP_SIGNS2.count(1)
OP_NMINUS2 = OP_SIGNS2.count(-1)
OP_RUNS2_P = runs_cdf(OP_RUNS2, OP_NPLUS2, OP_NMINUS2)
OP_RUNS2_MEAN = runs_mean(OP_NPLUS2, OP_NMINUS2)
OP_SIGNS1 = [1 if d > 0 else -1 for d in OP_F1.res]
OP_RUNS1 = runs(OP_SIGNS1)

# ---- sec:gof-chi-square: the chi-square of simulated line fits, for nu = 3, 10 and 30 (seed 10002) ----
# Each experiment fits a line to N = nu + 2 points made from a true line with normal scatter of the stated u.
CS_SEED = 10002
CS_NU = [3, 10, 30]
CS_N = 4000
_r = random.Random(CS_SEED)


def _cs_run(nu, r, ratio=1.0, bend=0.0, n_exp=CS_N):
    n = nu + 2
    x = [k / (n - 1) for k in range(n)]
    u = [1.0] * n
    out = []
    for _ in range(n_exp):
        y = [2.0 + 3.0 * xi + bend * (xi - 0.5) ** 2 + r.gauss(0, ratio) for xi in x]
        out.append(Line(x, y, u).chi2)
    return out


CS_VALS = {nu: _cs_run(nu, _r) for nu in CS_NU}
CS_MEAN = {nu: sum(v) / CS_N for nu, v in CS_VALS.items()}
CS_SD = {nu: sd(v) for nu, v in CS_VALS.items()}

# ---- sec:gof-degrees-of-freedom: the band of the reduced chi-square ----
RD_NU = list(range(1, 51))
RD_LO = [chi2_quantile(0.025, n) / n for n in RD_NU]
RD_HI = [chi2_quantile(0.975, n) / n for n in RD_NU]
RD_MED = [chi2_quantile(0.5, n) / n for n in RD_NU]

# ---- sec:gof-reading ----
RE_CHI2, RE_NU = 18.0, 8
RE_P = chi2_sf(RE_CHI2, RE_NU)
SM_N, SM_RED = 10, 0.2
SM_NU = SM_N - 2
SM_CHI2 = SM_RED * SM_NU
SM_P = chi2_cdf(SM_CHI2, SM_NU)
SM_FACTOR = 1 / math.sqrt(SM_RED)
# the 95 percent range of chi-square for nu = 8
Q8_LO = chi2_quantile(0.025, 8)
Q8_HI = chi2_quantile(0.975, 8)


# the springs of the opening with the uncertainty stated too small (0.5 mm) and too large (2.5 mm)
UN_SMALL, UN_LARGE = 0.5, 2.5                          # mm
UN_CHI_SMALL = OP_F1.chi2 * (OP_U / UN_SMALL) ** 2
UN_CHI_LARGE = OP_F1.chi2 * (OP_U / UN_LARGE) ** 2
UN_P_SMALL = chi2_sf(UN_CHI_SMALL, OP_F1.nu)
UN_P_LARGE = chi2_cdf(UN_CHI_LARGE, OP_F1.nu)

# ---- sec:gof-residual-patterns: four patterns in twenty normalized residuals (simulated, seed 10004) ----
# Each set is a line with unit stated u; the true points carry one flaw each.
PA_SEED = 10004
PA_X = [0.5 * k for k in range(1, 21)]
_r = random.Random(PA_SEED)
_ux = [1.0] * len(PA_X)


def _pa(fn):
    y = [fn(x) + _r.gauss(0, 1) * (1.0 if fn is not _funnel_y else (0.2 + 0.25 * x)) for x in PA_X]
    return Line(PA_X, y, _ux)


def _curve_y(x):
    return 1.0 + 0.8 * x - 0.20 * (x - 5.25) ** 2


def _funnel_y(x):
    return 1.0 + 0.8 * x


def _step_y(x):
    return 1.0 + 0.8 * x + (4.0 if x > 6.0 else 0.0)


PA_CURVE = _pa(_curve_y)
PA_FUNNEL = _pa(_funnel_y)
PA_STEP = _pa(_step_y)
PA_LONE_K = 13
_lone_e = [_r.gauss(0, 1) for _ in PA_X]
_lone_e[PA_LONE_K] += 6.0
PA_LONE = Line(PA_X, [1.0 + 0.8 * x + e for x, e in zip(PA_X, _lone_e)], _ux)
PA_ALL = {"curve": PA_CURVE, "funnel": PA_FUNNEL, "step": PA_STEP, "lone": PA_LONE}
PA_P = {k: chi2_sf(v.chi2, v.nu) for k, v in PA_ALL.items()}
PA_RUNS = {k: runs([1 if d > 0 else -1 for d in v.res]) for k, v in PA_ALL.items()}
_x = PA_X[:PA_LONE_K] + PA_X[PA_LONE_K + 1:]
_y = PA_LONE.y[:PA_LONE_K] + PA_LONE.y[PA_LONE_K + 1:]
PA_LONE_OUT = Line(_x, _y, [1.0] * len(_x))


def pontius():
    with open(os.path.join(_DATA, _VOL, "nist-strd-pontius", "extract", "pontius.csv")) as f:
        rows = list(csv.DictReader(f))
    with open(os.path.join(_DATA, _VOL, "nist-strd-pontius", "extract", "certified.json")) as f:
        cert = json.load(f)["certified"]
    return [float(r["x"]) for r in rows], [float(r["y"]) for r in rows], cert


PO_X, PO_Y, PO_CERT = pontius()
PO_N = len(PO_X)
_xs = 1.0e6
PO_LIN = Poly(PO_X, PO_Y, 1, x0=0.0, scale=_xs)
PO_QUAD = Poly(PO_X, PO_Y, 2, x0=0.0, scale=_xs)
PO_A, PO_B, PO_C = PO_QUAD.p[0], PO_QUAD.p[1] / _xs, PO_QUAD.p[2] / _xs ** 2
PO_UA = math.sqrt(PO_QUAD.cov[0][0])
PO_UB = math.sqrt(PO_QUAD.cov[1][1]) / _xs
PO_UC = math.sqrt(PO_QUAD.cov[2][2]) / _xs ** 2
PO_S_QUAD = math.sqrt(PO_QUAD.chi2 / PO_QUAD.nu)
PO_S_LIN = math.sqrt(PO_LIN.chi2 / PO_LIN.nu)
PO_GOT = {"intercept": PO_A, "linear": PO_B, "quadratic": PO_C, "u_intercept": PO_UA, "u_linear": PO_UB,
          "u_quadratic": PO_UC, "residual_standard_deviation": PO_S_QUAD}


def lre(got, cert):
    return -math.log10(abs(got - cert) / abs(cert)) if got != cert else 15.0


PO_LRE = {k: lre(v, float(PO_CERT[k])) for k, v in PO_GOT.items()}
# the pure error of the two runs: twenty pairs at the same load
_pairs = {}
for _x, _y in zip(PO_X, PO_Y):
    _pairs.setdefault(_x, []).append(_y)
PO_PAIRS = sorted(_pairs.items())
PO_SS_PE = sum((v[0] - v[1]) ** 2 / 2 for _, v in PO_PAIRS)
PO_NU_PE = len(PO_PAIRS)
PO_S_PE = math.sqrt(PO_SS_PE / PO_NU_PE)
PO_U = [PO_S_PE] * PO_N
PO_CHI_LIN = PO_LIN.chi2 / PO_S_PE ** 2
PO_CHI_QUAD = PO_QUAD.chi2 / PO_S_PE ** 2
PO_DCHI = PO_CHI_LIN - PO_CHI_QUAD
PO_NRES_LIN = [d / PO_S_PE for d in PO_LIN.res]
PO_NRES_QUAD = [d / PO_S_PE for d in PO_QUAD.res]
PO_P_LIN = chi2_sf(PO_CHI_LIN, PO_LIN.nu)
PO_P_QUAD = chi2_sf(PO_CHI_QUAD, PO_QUAD.nu)
PO_ZC = PO_C / PO_UC
PO_BEND = -PO_C * (PO_X[-1] - PO_X[0]) ** 2 / 4       # the sag of the curve below its chord at the middle

PO_SIGNS_LIN = [1 if d > 0 else -1 for d in PO_LIN.res]
PO_RUNS_LIN = runs(PO_SIGNS_LIN)
PO_NPLUS_LIN = PO_SIGNS_LIN.count(1)
PO_RUNS_LIN_MEAN = runs_mean(PO_NPLUS_LIN, PO_N - PO_NPLUS_LIN)
PO_RUNS_LIN_P = runs_cdf(PO_RUNS_LIN, PO_NPLUS_LIN, PO_N - PO_NPLUS_LIN)
PO_SIGNS_QUAD = [1 if d > 0 else -1 for d in PO_QUAD.res]
PO_RUNS_QUAD = runs(PO_SIGNS_QUAD)
PO_NPLUS_QUAD = PO_SIGNS_QUAD.count(1)
PO_RUNS_QUAD_MEAN = runs_mean(PO_NPLUS_QUAD, PO_N - PO_NPLUS_QUAD)
PO_NONLIN = -PO_C * PO_X[-1] ** 2 / (PO_A + PO_B * PO_X[-1] + PO_C * PO_X[-1] ** 2)   # the share of the top reading
# mis:gof-high-r: the correlation coefficient of the load and the response
_mx, _my = sum(PO_X) / PO_N, sum(PO_Y) / PO_N
PO_R = (sum((a - _mx) * (b - _my) for a, b in zip(PO_X, PO_Y))
        / math.sqrt(sum((a - _mx) ** 2 for a in PO_X) * sum((b - _my) ** 2 for b in PO_Y)))
# exr:gof-pontius-cubic: one more term
PO_CUB = Poly(PO_X, PO_Y, 3, x0=0.0, scale=_xs)
PO_CHI_CUB = PO_CUB.chi2 / PO_S_PE ** 2
PO_DCHI_CUB = PO_CHI_QUAD - PO_CHI_CUB
PO_D = PO_CUB.p[3] / _xs ** 3
PO_UD_PE = math.sqrt(PO_CUB.cov[3][3] / (PO_CUB.chi2 / PO_CUB.nu)) * PO_S_PE / _xs ** 3   # with u = s_pe
PO_ZD_PE = PO_D / PO_UD_PE
# the quadratic term with u = s_pe in place of s: its square is the change of chi-square
PO_UC_PE = PO_UC * PO_S_PE / PO_S_QUAD
PO_ZC_PE = PO_C / PO_UC_PE

# ---- sec:gof-sound-decay-lab: the ringing glass (simulated, seed 10007) ----
GL_SEED = 10007
GL_TAU = 0.850                                         # s, the decay time of the amplitude
GL_DT = 0.100                                          # s, one reading per 100 ms block of sound
GL_L0 = -12.0                                          # dB, the level at t = 0, on the uncalibrated scale
GL_FLOOR = -64.0                                       # dB, the level of the room noise
GL_U = 0.40                                            # dB, the scatter of one reading
GL_BEAT_F = 1.25                                       # Hz, the beat of two modes
GL_BEAT_A = 0.12                                       # the amplitude of the second mode, relative to the first
GL_T_ALL = [round(GL_DT * k, 3) for k in range(0, 46)]  # s, 0 to 4.5 s
_r = random.Random(GL_SEED)


def _gl_level(t, e):
    a = math.exp(-t / GL_TAU) * math.sqrt(1 + GL_BEAT_A ** 2 + 2 * GL_BEAT_A * math.cos(2 * math.pi * GL_BEAT_F * t))
    p = (10 ** (GL_L0 / 20) * a) ** 2 + (10 ** (GL_FLOOR / 20)) ** 2
    return 10 * math.log10(p) + e


GL_E = [_r.gauss(0, GL_U) for _ in GL_T_ALL]
GL_L_ALL = [round(_gl_level(t, e), 1) for t, e in zip(GL_T_ALL, GL_E)]
GL_FIT_END = 3.0                                       # s, the readings fitted run from 0 to this time
GL_T = [t for t in GL_T_ALL if t <= GL_FIT_END + 1e-9]
GL_L = GL_L_ALL[:len(GL_T)]
GL_UU = [GL_U] * len(GL_T)
GL_FIT = Line(GL_T, GL_L, GL_UU)
GL_P = chi2_sf(GL_FIT.chi2, GL_FIT.nu)
GL_RB = math.sqrt(GL_FIT.chi2 / GL_FIT.nu)
GL_TAU_FIT = -20 / (GL_FIT.B * math.log(10))
GL_UTAU = GL_TAU_FIT * GL_FIT.uB / abs(GL_FIT.B)
GL_UTAU_RB = GL_UTAU * GL_RB
GL_SLOPE_TRUE = -20 / (GL_TAU * math.log(10))
GL_RUNS = runs([1 if d > 0 else -1 for d in GL_FIT.res])
GL_NPLUS = sum(1 for d in GL_FIT.res if d > 0)
GL_RUNS_MEAN = runs_mean(GL_NPLUS, GL_FIT.n - GL_NPLUS)
GL_RUNS_P = runs_cdf(GL_RUNS, GL_NPLUS, GL_FIT.n - GL_NPLUS)
GL_ABOVE = [l - GL_FIT.at(t) for t, l in zip(GL_T_ALL, GL_L_ALL)][len(GL_T):]   # dB, the later readings minus the line
GL_TRUE_3 = GL_L0 + GL_SLOPE_TRUE * GL_FIT_END                               # dB, the glass alone at 3.0 s, no beat
GL_TRUE_END = GL_L0 + GL_SLOPE_TRUE * GL_T_ALL[-1]
GL_ROOM_3 = 10 * math.log10(1 + 10 ** ((GL_FLOOR - GL_TRUE_3) / 10))        # dB, what the room adds at 3.0 s
GL_ROOM_END = 10 * math.log10(1 + 10 ** ((GL_FLOOR - GL_TRUE_END) / 10))
# exr:gof-glass-tau: the fit over three whole beat periods, 0 to 2.4 s
GL_T24 = [t for t in GL_T_ALL if t <= 2.4 + 1e-9]
GL_FIT24 = Line(GL_T24, GL_L_ALL[:len(GL_T24)], [GL_U] * len(GL_T24))
GL_RB24 = math.sqrt(GL_FIT24.chi2 / GL_FIT24.nu)
GL_TAU24 = -20 / (GL_FIT24.B * math.log(10))
GL_UTAU24 = GL_TAU24 * GL_FIT24.uB / abs(GL_FIT24.B)

# ---- the exercises ----
# exr:gof-ohm: the resistor of Chapter 9 (simulated there)
OH_I = [10.0, 20.0, 30.0, 40.0, 50.0]                 # mA
OH_V = [0.456, 0.960, 1.408, 1.892, 2.350]             # V
OH_FIT = Line(OH_I, OH_V, [0.010] * 5)
OH_P = chi2_sf(OH_FIT.chi2, OH_FIT.nu)

# exr:gof-model: eight points, a line and a quadratic (simulated, seed 10011)
MO_SEED = 10011
MO_X = [1.0 * k for k in range(1, 9)]
MO_U = [0.30] * 8
_r = random.Random(MO_SEED)
MO_Y = [round(2.0 + 1.5 * x - 0.065 * (x - 4.5) ** 2 + _r.gauss(0, 0.30), 2) for x in MO_X]
MO_LIN = Line(MO_X, MO_Y, MO_U)
MO_QUAD = Poly(MO_X, MO_Y, 2, MO_U, x0=4.5)
MO_DCHI = MO_LIN.chi2 - MO_QUAD.chi2
MO_P_LIN = chi2_sf(MO_LIN.chi2, MO_LIN.nu)
MO_P_QUAD = chi2_sf(MO_QUAD.chi2, MO_QUAD.nu)
MO_P_D = chi2_sf(MO_DCHI, 1)
MO_C, MO_UC = MO_QUAD.p[2], math.sqrt(MO_QUAD.cov[2][2])

# exr:gof-runs: sixteen residual signs
RU_SIGNS = [1, 1, 1, -1, -1, 1, 1, 1, 1, -1, -1, -1, -1, 1, 1, 1]
RU_RUNS = runs(RU_SIGNS)
RU_NPLUS = RU_SIGNS.count(1)
RU_NMINUS = RU_SIGNS.count(-1)
RU_MEAN = runs_mean(RU_NPLUS, RU_NMINUS)
RU_P = runs_cdf(RU_RUNS, RU_NPLUS, RU_NMINUS)

# exr:gof-chart: the probability of a larger chi-square at a few points
CH_CASES = [(2.0, 4), (1.5, 20), (0.3, 10), (3.0, 3)]   # (reduced chi-square, nu)
CH_P = [chi2_sf(r * n, n) for r, n in CH_CASES]
CH_PLO = [chi2_cdf(r * n, n) for r, n in CH_CASES]

# exr:gof-knee: a glass with two modes that decay at different rates (simulated, seed 10013)
KN_SEED = 10013
KN_TAU1, KN_TAU2 = 0.40, 1.50                         # s
KN_A2 = 0.10                                           # the starting amplitude of the slow mode, relative
KN_T = [round(0.1 * k, 3) for k in range(0, 31)]
_r = random.Random(KN_SEED)
KN_L = [round(-10.0 + 10 * math.log10(math.exp(-2 * t / KN_TAU1) + KN_A2 ** 2 * math.exp(-2 * t / KN_TAU2))
              + _r.gauss(0, GL_U), 1) for t in KN_T]
KN_FIT = Line(KN_T, KN_L, [GL_U] * len(KN_T))
KN_TAU_FIT = -20 / (KN_FIT.B * math.log(10))
KN_T_EQUAL = math.log(1 / KN_A2) / (1 / KN_TAU1 - 1 / KN_TAU2)   # s, when the two modes are equally loud

# exr:gof-patterns: four residual plots to name (simulated, seed 10012)
XP_SEED = 10012
XP_X = [0.5 * k for k in range(1, 21)]
_r = random.Random(XP_SEED)
_ux = [1.0] * 20
XP_ARCH = Line(XP_X, [1.0 + 0.8 * x + 0.30 * (x - 5.25) ** 2 + _r.gauss(0, 1) for x in XP_X], _ux)
XP_WAVE = Line(XP_X, [1.0 + 0.8 * x + 2.0 * math.sin(2 * math.pi * x / 3.0) + _r.gauss(0, 1) for x in XP_X], _ux)
XP_SMALL = Line(XP_X, [1.0 + 0.8 * x + _r.gauss(0, 0.3) for x in XP_X], _ux)
XP_ORDER = [11, 9, 7, 13, 8, 18, 4, 17, 14, 10, 15, 3, 6, 16, 19, 12, 5, 2, 1, 0]   # the place of each point in the
# order of reading, a random order: random.Random(1290).sample(range(20), 20)
XP_DRIFT = Line(XP_X, [1.0 + 0.8 * x + 0.22 * XP_ORDER[k] - 2.1 + _r.gauss(0, 1) for k, x in enumerate(XP_X)], _ux)
XP_ALL = {"arch": XP_ARCH, "wave": XP_WAVE, "small": XP_SMALL, "drift": XP_DRIFT}
XP_SIGNS_DRIFT = [1 if d > 0 else -1 for d in XP_DRIFT.res]
XP_RUNS_X = runs(XP_SIGNS_DRIFT)                                                    # against x
XP_BY_ORDER = sorted(range(len(XP_X)), key=lambda k: XP_ORDER[k])
XP_RUNS_ORDER = runs([XP_SIGNS_DRIFT[k] for k in XP_BY_ORDER])                      # against the order of reading
XP_P_ORDER = runs_cdf(XP_RUNS_ORDER, XP_SIGNS_DRIFT.count(1), XP_SIGNS_DRIFT.count(-1))
# mis:gof-reduced-one: the cord with every u set to 2.5 mm
CORD_U_BIG = 2.5
CORD_CHI_BIG = OP_F2.chi2 * (OP_U / CORD_U_BIG) ** 2

# ---- numbers of the solutions that need one more step ----
OH_UI = 0.05                                           # mA, exr:gof-ohm (c)
OH_UEFF = math.sqrt(0.010 ** 2 + (OH_FIT.B * OH_UI) ** 2)
OH_CHI_EFF = OH_FIT.chi2 * (0.010 / OH_UEFF) ** 2
OH_P_EFF = chi2_sf(OH_CHI_EFF, OH_FIT.nu)
OH_SIGNS = [1 if d > 0 else -1 for d in OH_FIT.res]
SC_P = chi2_cdf(3.1, 12)                               # exr:gof-small-chi
SC_P3 = chi2_sf(3 * 3.1, 12)
CK_SMALL = chi2_cdf(2.0, 12)                           # the checks
CK_D15 = chi2_sf(1.5, 1)
CK_D625 = chi2_sf(6.25, 1)
CK_R4 = chi2_sf(1.4 * 4, 4)
CK_R400 = chi2_sf(1.4 * 400, 400)
KN_EARLY = Line(KN_T[:9], KN_L[:9], [GL_U] * 9)          # exr:gof-knee (c), 0 to 0.8 s
KN_LATE = Line(KN_T[20:], KN_L[20:], [GL_U] * 11)        # 2.0 to 3.0 s
KN_TAU_EARLY = -20 / (KN_EARLY.B * math.log(10))
KN_TAU_LATE = -20 / (KN_LATE.B * math.log(10))
KN_UTAU_EARLY = KN_TAU_EARLY * KN_EARLY.uB / abs(KN_EARLY.B)
KN_UTAU_LATE = KN_TAU_LATE * KN_LATE.uB / abs(KN_LATE.B)


def _kn_clean(t):
    return -10.0 + 10 * math.log10(math.exp(-2 * t / KN_TAU1) + KN_A2 ** 2 * math.exp(-2 * t / KN_TAU2))


KN_CLEAN_LATE = Line(KN_T[20:], [_kn_clean(t) for t in KN_T[20:]], [GL_U] * 11).B
KN_CLEAN_EARLY = Line(KN_T[:9], [_kn_clean(t) for t in KN_T[:9]], [GL_U] * 9).B
KN_SLOPE_SLOW = -20 / (KN_TAU2 * math.log(10))
KN_SLOPE_FAST = -20 / (KN_TAU1 * math.log(10))
KN_FAST_2 = 10 * math.log10(1 + math.exp(-2 * 2.0 / KN_TAU1) / (KN_A2 ** 2 * math.exp(-2 * 2.0 / KN_TAU2)))
CORD_P_BIG = chi2_sf(CORD_CHI_BIG, OP_F2.nu)


def _is(x, printed, nd):
    assert round(x, nd) == printed, (x, printed)


# ---- every number printed in the text, from the unrounded values ----
# sec:gof-chi-square
_is(PE_CHI2, 1.58, 2)
assert PE_NU == 4
_is(PE_P, 0.81, 2)
_is(OP_F1.chi2, 11.6, 1)
_is(OP_P1, 0.17, 2)
_is(OP_F2.chi2, 50.2, 1)
_is(OP_P2 * 1e8, 3.8, 1)
assert OP_RUNS2 == 3
_is(OP_RUNS2_P, 0.083, 3)
_is(OP_RUNS2_MEAN, 5.2, 1)
for _n, _m, _s in ((3, 2.964, 2.384), (10, 9.999, 4.443), (30, 29.961, 7.717)):
    _is(CS_MEAN[_n], _m, 3)
    _is(CS_SD[_n], _s, 3)
# sec:gof-degrees-of-freedom
for _n, _lo, _hi in ((4, 0.121, 2.786), (10, 0.325, 2.048), (30, 0.560, 1.566)):
    _is(RD_LO[_n - 1], _lo, 3)
    _is(RD_HI[_n - 1], _hi, 3)
# sec:gof-reading
_is(RE_P, 0.021, 3)
_is(Q8_LO, 2.18, 2)
_is(Q8_HI, 17.53, 2)
_is(SM_CHI2, 1.6, 1)
_is(SM_P, 0.009, 3)
_is(SM_FACTOR, 2.2, 1)
_is(UN_CHI_SMALL, 46.3, 1)
_is(UN_CHI_LARGE, 1.85, 2)
_is(UN_P_SMALL * 1e7, 2, 0)
_is(Q8_LO / 8, 0.27, 2)
_is(Q8_HI / 8, 2.19, 2)
_is(1 / RE_P, 47, 0)
_is(1 / SM_P, 110, 0)
_is(OP_F1.res[8], 0.003, 3)
# sec:gof-residual-patterns
_is(PA_CURVE.chi2, 61.6, 1)
_is(PA_FUNNEL.chi2, 42.0, 1)
_is(PA_STEP.chi2, 25.8, 1)
_is(PA_P["step"], 0.10, 2)
_is(PA_LONE.chi2, 45.3, 1)
assert (PA_RUNS["curve"], PA_RUNS["funnel"], PA_RUNS["step"]) == (9, 15, 8)
_is(PA_LONE_OUT.chi2, 15.9, 1)
assert PA_LONE_OUT.nu == 17
_is(PA_LONE.B, 0.803, 3)
_is(PA_LONE_OUT.B, 0.744, 3)
_is((PA_LONE.B - PA_LONE_OUT.B) / PA_LONE.uB, 0.76, 2)
# sec:gof-model-choice
_is(OP_F2.A, 200.0, 1)
_is(OP_F2.B, 401.7, 1)
_is(OP_Q2.chi2, 11.3, 1)
assert OP_Q2.nu == 7
_is(OP_DCHI_1, 0.24, 2)
_is(OP_DCHI_2, 38.8, 1)
_is(OP_Q1.p[2], -8, 0)
_is(math.sqrt(OP_Q1.cov[2][2]), 17, 0)
# sec:gof-pontius
assert PO_N == 40 and PO_NU_PE == 20 and PO_LIN.nu == 38 and PO_QUAD.nu == 37
_is(PO_S_PE * 1e4, 2.147, 3)
_is(PO_SS_PE * 1e7, 9.22, 2)
_is(PO_LIN.chi2 * 1e4, 1.791, 3)
_is(PO_QUAD.chi2 * 1e6, 1.558, 3)
_is(PO_CHI_LIN, 3885, 0)
_is(PO_CHI_QUAD, 33.8, 1)
_is(PO_DCHI, 3852, 0)
_is(PO_P_QUAD, 0.62, 2)
_is(PO_C * 1e15, -3.1608, 4)
_is(PO_UC * 1e15, 0.0487, 4)
_is(PO_S_QUAD * 1e4, 2.052, 3)
_is(PO_ZC, -65, 0)
_is(PO_ZC_PE, -62.1, 1)
assert abs(PO_ZC_PE ** 2 - PO_DCHI) < 1e-6 * PO_DCHI
assert min(PO_LRE.values()) >= 11
_is(max(abs(d) for d in PO_LIN.res), 0.0043, 4)
_is(max(abs(z) for z in PO_NRES_LIN), 19.9, 1)
assert (PO_RUNS_LIN, PO_RUNS_QUAD) == (5, 19)
_is(PO_RUNS_LIN_MEAN, 20.2, 1)
_is(PO_RUNS_LIN_P * 1e7, 1.1, 1)
_is(PO_RUNS_QUAD_MEAN, 20.6, 1)
_is(PO_NONLIN * 100, 1.3, 1)
_is(PO_BEND, 0.0064, 4)
_is(PO_BEND / PO_S_PE, 30, 0)
_is(min(PO_Y), 0.110, 3)
_is(max(PO_Y), 2.168, 3)
_is(min(PO_NRES_QUAD), -2.1, 1)
_is(max(PO_NRES_QUAD), 2.0, 1)
_is(PO_R, 0.999994, 6)
_is(PO_CHI_CUB, 32.7, 1)
_is(PO_DCHI_CUB, 1.08, 2)
_is(PO_ZD_PE, 1.04, 2)
# sec:gof-sound-decay-lab
assert len(GL_T_ALL) == 46 and len(GL_T) == 31 and GL_FIT.nu == 29
_is(GL_FIT.A, -11.83, 2)
_is(GL_FIT.uA, 0.14, 2)
_is(GL_FIT.B, -10.320, 3)
_is(GL_FIT.uB, 0.080, 3)
_is(GL_FIT.chi2, 140.7, 1)
_is(GL_FIT.chi2 / GL_FIT.nu, 4.85, 2)
_is(GL_RB, 2.20, 2)
_is(GL_P * 1e16, 1.3, 1)
assert GL_RUNS == 11
_is(GL_RUNS_MEAN, 16.5, 1)
_is(GL_RUNS_P, 0.033, 3)
_is(GL_TAU_FIT, 0.8417, 4)
_is(GL_UTAU, 0.0066, 4)
_is(GL_UTAU_RB, 0.014, 3)
_is(GL_TAU - GL_TAU_FIT, 0.0083, 4)
_is((GL_TAU - GL_TAU_FIT) / GL_UTAU_RB, 0.58, 2)
_is((GL_TAU - GL_TAU_FIT) / GL_UTAU, 1.3, 1)
_is(max(GL_ABOVE), 1.9, 1)
_is(min(GL_FIT.nres), -3.4, 1)
_is(max(GL_FIT.nres), 4.9, 1)
_is(GL_TRUE_3 - GL_FLOOR, 21, 0)
_is(GL_ROOM_3, 0.03, 2)
_is(GL_TRUE_END - GL_FLOOR, 6, 0)
_is(GL_ROOM_END, 1, 0)
# sec:gof-misconceptions
_is(CORD_CHI_BIG, 8.03, 2)
_is(XP_RUNS_X, 10, 0)
_is(XP_RUNS_ORDER, 2, 0)
# the checks
_is(CK_SMALL, 0.0006, 4)
_is(CK_D15, 0.22, 2)
_is(CK_D625, 0.012, 3)
_is(CK_R4, 0.23, 2)
_is(CK_R400 * 1e7, 2, 0)
# the exercises
assert [round(p, 3) for p in CH_P] == [0.092, 0.070, 0.981, 0.029]
_is(CH_PLO[2], 0.02, 2)
_is(XP_ARCH.chi2, 77.1, 1)
_is(OH_FIT.chi2, 6.53, 2)
_is(OH_P, 0.089, 3)
assert [f"{z:+.2f}" for z in OH_FIT.nres] == ["-1.32", "+1.88", "-0.52", "+0.68", "-0.72"]
assert runs(OH_SIGNS) == 5 and OH_SIGNS.count(1) == 2
_is(OH_FIT.B, 0.0472, 4)
_is(OH_UEFF, 0.01027, 5)
_is(OH_CHI_EFF, 6.18, 2)
_is(OH_P_EFF, 0.103, 3)
_is(SC_P, 0.0052, 4)
_is(SC_P3, 0.68, 2)
_is(MO_LIN.A, 1.906, 3)
_is(MO_LIN.B, 1.4476, 4)
_is(MO_LIN.uA, 0.234, 3)
_is(MO_LIN.uB, 0.0463, 4)
_is(MO_LIN.chi2, 9.93, 2)
_is(MO_P_LIN, 0.13, 2)
_is(MO_QUAD.p[0], 8.710, 3)
_is(MO_C, -0.0552, 4)
_is(MO_UC, 0.0231, 4)
_is(MO_QUAD.chi2, 4.24, 2)
_is(MO_DCHI, 5.70, 2)
_is(MO_C / MO_UC, -2.39, 2)
assert RU_RUNS == 5 and RU_NPLUS == 10
_is(RU_MEAN, 8.5, 1)
_is(RU_P, 0.047, 3)
_is(KN_T_EQUAL, 1.26, 2)
assert runs([1 if d > 0 else -1 for d in KN_FIT.res]) == 3
_is(KN_EARLY.B, -21.43, 2)
_is(KN_TAU_EARLY, 0.405, 3)
_is(KN_UTAU_EARLY, 0.010, 3)
_is(KN_LATE.B, -7.01, 2)
_is(KN_TAU_LATE, 1.24, 2)
_is(KN_UTAU_LATE, 0.07, 2)
_is(KN_LATE.uB, 0.38, 2)
_is(KN_FAST_2, 0.27, 2)
_is(KN_SLOPE_SLOW - KN_CLEAN_LATE, 0.24, 2)
_is(KN_CLEAN_LATE - KN_LATE.B, 1.0, 1)
_is((KN_CLEAN_LATE - KN_LATE.B) / KN_LATE.uB, 2.6, 1)
_is(XP_SMALL.chi2, 1.26, 2)
_is(XP_DRIFT.chi2, 23.1, 1)
_is(XP_P_ORDER * 1e5, 1.1, 1)


if __name__ == "__main__":
    print("PE", PE_CHI2, PE_NU, PE_RED, PE_P, PE_G_FIT, [round(z, 3) for z in PE_NRES], [round(z, 3) for z in PE_SQ])
    print("OP y1", OP_Y1)
    print("OP y2", OP_Y2)
    print("OP F1", OP_F1.A, OP_F1.B, OP_F1.uA, OP_F1.uB, OP_F1.chi2, OP_P1, OP_RUNS1)
    print("OP F2", OP_F2.A, OP_F2.B, OP_F2.chi2, OP_P2, [round(z, 2) for z in OP_F2.nres])
    print("OP Q", OP_Q1.chi2, OP_Q2.chi2, OP_DCHI_1, OP_DCHI_2, OP_Q2.p, math.sqrt(OP_Q2.cov[2][2]))
    print("OP runs", OP_SIGNS2, OP_RUNS2, OP_NPLUS2, OP_NMINUS2, OP_RUNS2_P, OP_RUNS2_MEAN)
    print("CS", CS_MEAN, CS_SD, {n: math.sqrt(2 * n) for n in CS_NU})
    print("RD", [(n, round(RD_LO[n - 1], 3), round(RD_HI[n - 1], 3)) for n in (1, 2, 4, 8, 10, 30, 50)])
    print("RE", RE_P, SM_CHI2, SM_P, SM_FACTOR, Q8_LO, Q8_HI)
    print("UN", UN_CHI_SMALL, UN_P_SMALL, UN_CHI_LARGE, UN_P_LARGE)
    for _k, _v in PA_ALL.items():
        print("PA", _k, round(_v.chi2, 2), _v.nu, PA_P[_k], PA_RUNS[_k], [round(z, 1) for z in _v.nres])
    print("PA lone out", PA_LONE_OUT.chi2, PA_LONE_OUT.nu, PA_LONE.B, PA_LONE.uB, PA_LONE_OUT.B)
    print("PO", PO_A, PO_B, PO_C, PO_UA, PO_UB, PO_UC, PO_S_QUAD, PO_S_LIN)
    print("PO lre", {k: round(v, 1) for k, v in PO_LRE.items()})
    print("PO pe", PO_SS_PE, PO_NU_PE, PO_S_PE, PO_CHI_LIN, PO_LIN.nu, PO_CHI_QUAD, PO_QUAD.nu, PO_DCHI, PO_P_LIN,
          PO_P_QUAD, PO_ZC, PO_BEND)
    print("PO nres lin", [round(z, 1) for z in PO_NRES_LIN])
    print("PO nres quad", [round(z, 2) for z in PO_NRES_QUAD])
    print("GL", len(GL_T), GL_FIT.A, GL_FIT.B, GL_FIT.uB, GL_FIT.chi2, GL_FIT.nu, GL_P, GL_RB, GL_TAU_FIT, GL_UTAU,
          GL_UTAU_RB, GL_SLOPE_TRUE, GL_RUNS)
    print("PO runs", PO_RUNS_LIN, PO_NPLUS_LIN, PO_RUNS_LIN_MEAN, PO_RUNS_LIN_P, PO_RUNS_QUAD, PO_NPLUS_QUAD,
          PO_RUNS_QUAD_MEAN, PO_NONLIN)
    print("OH", OH_FIT.chi2, OH_P)
    print("MO", MO_Y, MO_LIN.chi2, MO_QUAD.chi2, MO_DCHI, MO_P_LIN, MO_P_QUAD, MO_P_D, MO_C, MO_UC)
    print("RU", RU_RUNS, RU_NPLUS, RU_NMINUS, RU_MEAN, RU_P)
    print("CH", CH_P, CH_PLO)
    print("KN", KN_L, KN_FIT.B, KN_FIT.chi2, KN_FIT.nu, KN_TAU_FIT, KN_T_EQUAL, [round(z, 1) for z in KN_FIT.nres])
    for _k, _v in XP_ALL.items():
        print("XP", _k, round(_v.chi2, 2), [round(z, 1) for z in _v.nres])
    print("OPQ1", OP_Q1.p, math.sqrt(OP_Q1.cov[2][2]))
    print("GL L", GL_L_ALL)
    print("GL nres", [round(z, 1) for z in GL_FIT.nres])
