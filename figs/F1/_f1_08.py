"""F1, Chapter 8: the shared numbers, data and fits of the figures of scaling in biology.

The 13 groups of Kleiber (1932) come from data/F1/kleiber-1932, and the mammals of AnAge from data/F1/mammal-bmr.
The fits by least squares on log-log axes are computed here, with asserts against the numbers of the text. The law of
the heart rate is the one of Brody (1945), and the exponents of the other studies are the values that they print.
"""

from __future__ import annotations

import csv
import math
import os

from _f1_04 import fit

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "F1")
KCAL, DAY, YEAR = 4184.0, 86400.0, 365.25 * 86400.0             # J, s, s


def lg(x: float) -> float:
    return math.log10(x)


def ssr_fixed(xs, ys, alpha):
    """The sum of the squared residuals of the best line of the fixed slope alpha, and its intercept."""
    a = sum(y - alpha * x for x, y in zip(xs, ys)) / len(xs)
    return sum((y - a - alpha * x) ** 2 for x, y in zip(xs, ys)), a


def fit_quadratic(xs, ys):
    """y = b0 + b1 x + b2 x^2 by least squares: the coefficients, their standard uncertainties and their covariance
    matrix."""
    n = len(xs)
    cols = [[1.0] * n, list(xs), [x * x for x in xs]]
    A = [[sum(p * q for p, q in zip(ci, cj)) for cj in cols] for ci in cols]
    r = [sum(p * y for p, y in zip(ci, ys)) for ci in cols]
    inv = _inv3(A)
    b = [sum(inv[i][j] * r[j] for j in range(3)) for i in range(3)]
    s2 = sum((y - b[0] - b[1] * x - b[2] * x * x) ** 2 for x, y in zip(xs, ys)) / (n - 3)
    cov = [[s2 * inv[i][j] for j in range(3)] for i in range(3)]
    return b, [math.sqrt(cov[i][i]) for i in range(3)], cov


def _inv3(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    adj = [[e * i - f * h, c * h - b * i, b * f - c * e],
           [f * g - d * i, a * i - c * g, c * d - a * f],
           [d * h - e * g, b * g - a * h, a * e - b * d]]
    return [[v / det for v in row] for row in adj]


# ------------------------------------------------------------------------------------------ Kleiber 1932
KL_CSV = os.path.join(DATA, "kleiber-1932", "extract", "table1.csv")
KLEIBER = [(int(r["group"]), r["animal"], r["class"], float(r["mass_kg"]), float(r["cal_per_day"]) * KCAL / DAY)
           for r in csv.DictReader(open(KL_CSV))]                    # (group, animal, class, kg, W)
KL_X = [lg(m) for _, _, _, m, _ in KLEIBER]
KL_Y = [lg(p) for *_, p in KLEIBER]
KL_B, KL_UB, KL_A, KL_UA = fit(KL_X, KL_Y)                          # the exponent and log10 of the power at 1 kg
KL_SSR = {al: ssr_fixed(KL_X, KL_Y, al) for al in (2 / 3, 3 / 4)}
KL_SSR_MIN = sum((y - KL_A - KL_B * x) ** 2 for x, y in zip(KL_X, KL_Y))
KL_MAM = [(x, y) for (g, a, c, m, p), x, y in zip(KLEIBER, KL_X, KL_Y) if c == "mammal"]
KL_MAM_B, KL_MAM_UB, _, _ = fit([x for x, _ in KL_MAM], [y for _, y in KL_MAM])
KL_C34 = sum(p / m**0.75 for *_, m, p in KLEIBER) / len(KLEIBER)   # W per kg^0.75, the mean of the 13 groups


def kl_row(animal: str):
    return next(r for r in KLEIBER if r[1] == animal)


def two_point(a1: str, a2: str) -> float:
    """The exponent from two groups of Kleiber's table."""
    _, _, _, m1, p1 = kl_row(a1)
    _, _, _, m2, p2 = kl_row(a2)
    return math.log(p2 / p1) / math.log(m2 / m1)


# ------------------------------------------------------------------------------------------ Huxley's fiddler crab
# Huxley (1932), Table I: the mean mass x of the body without the large claw and the mean mass y of the large claw,
# in mg, of 25 groups of 401 male Uca pugnax, with the claw that his formula of each phase gives (printed). Typed from
# the scan of the book (archive.org, problemsofrelati00huxl, page 12).
HUX_1 = [(1, 57.6, 5.3, 5.16), (2, 80.3, 9.0, 8.89), (3, 109.2, 13.7, 14.59), (4, 156.1, 25.1, 25.88),
         (5, 199.7, 38.3, 38.90), (6, 238.3, 52.5, 51.76), (7, 270.0, 59.0, 63.53), (8, 300.2, 78.1, 75.34),
         (9, 355.2, 104.5, 98.63), (10, 420.1, 135.0, 129.4), (11, 470.1, 164.9, 155.2), (12, 535.7, 195.6, 191.9),
         (13, 617.9, 243.0, 242.7), (14, 680.6, 271.6, 283.8), (15, 743.3, 319.2, 327.3)]
HUX_2 = [(16, 872.4, 417.6, 406.8), (17, 983.1, 460.8, 472.4), (18, 1079.9, 537.0, 531.9), (19, 1165.5, 593.8, 585.6),
         (20, 1211.7, 616.8, 628.7),
         (21, 1291.3, 670.0, 665.6), (22, 1363.2, 699.3, 720.6), (23, 1449.1, 777.8, 769.1),
         (24, 1807.9, 1009.1, 1015.0), (25, 2235.0, 1380.0, 1327.0)]
HUX_LAW = ((0.0073, 1.62), (0.083, 1.255))                         # Huxley's b and k of the two phases, mg
for rows, (b, k) in zip((HUX_1, HUX_2), HUX_LAW):
    for g, x, y, yc in rows:                                         # the typing against the printed formula;
        tol = 0.025 if g in (20, 22) else 0.009                      # Huxley's own values are 2.2 % and 1.1 % off
        assert abs(b * x**k / yc - 1) < tol, (g, b * x**k, yc)
HX1 = fit([lg(x) for _, x, _, _ in HUX_1], [lg(y) for _, _, y, _ in HUX_1])
HX2 = fit([lg(x) for _, x, _, _ in HUX_2], [lg(y) for _, _, y, _ in HUX_2])
HX2_ENDS = math.log(HUX_2[-1][2] / HUX_2[0][2]) / math.log(HUX_2[-1][1] / HUX_2[0][1])

# ------------------------------------------------------------------------------------------ AnAge
BMR_CSV = os.path.join(DATA, "mammal-bmr", "extract", "bmr.csv")
LONG_CSV = os.path.join(DATA, "mammal-bmr", "extract", "longevity.csv")
BMR = [(r["species"], r["common_name"], r["order"], float(r["body_mass_g"]) / 1000, float(r["metabolic_rate_W"]))
       for r in csv.DictReader(open(BMR_CSV))]                       # (species, name, order, kg, W)
BMR_X = [lg(m) for *_, m, _ in BMR]
BMR_Y = [lg(p) for *_, p in BMR]
BMR_B, BMR_UB, BMR_A, BMR_UA = fit(BMR_X, BMR_Y)
BMR_RES = [y - BMR_A - BMR_B * x for x, y in zip(BMR_X, BMR_Y)]
BMR_SD = math.sqrt(sum(r * r for r in BMR_RES) / (len(BMR) - 2))   # dex
BMR_Q, BMR_UQ, BMR_COV = fit_quadratic(BMR_X, BMR_Y)                # log10 W against log10 kg


def local_exponent(m: float):
    """The slope of the quadratic fit at the mass m in kg, b1 + 2 b2 log10 m, and its standard uncertainty from the
    covariance of b1 and b2, which come from the same points."""
    x = lg(m)
    s = BMR_Q[1] + 2 * BMR_Q[2] * x
    var = BMR_COV[1][1] + 4 * x * x * BMR_COV[2][2] + 4 * x * BMR_COV[1][2]
    return s, math.sqrt(var)

BMR_SMALL = fit([x for x in BMR_X if x < 1], [y for x, y in zip(BMR_X, BMR_Y) if x < 1])
BMR_LARGE = fit([x for x in BMR_X if x >= 1], [y for x, y in zip(BMR_X, BMR_Y) if x >= 1])
N_SMALL = sum(1 for x in BMR_X if x < 1)
BMR_PK = fit(BMR_X, [y - x for x, y in zip(BMR_X, BMR_Y)])         # the power per kg


def bmr_bins(edges):
    """The mean residual of the linear fit in bins of log10 mass, with its standard uncertainty and the bin centre."""
    out = []
    for lo, hi in zip(edges, edges[1:]):
        rs = [r for x, r in zip(BMR_X, BMR_RES) if lo <= x < hi]
        xs = [x for x in BMR_X if lo <= x < hi]
        if len(rs) >= 3:
            mu = sum(rs) / len(rs)
            sd = math.sqrt(sum((r - mu) ** 2 for r in rs) / (len(rs) - 1))
            out.append((sum(xs) / len(xs), mu, sd / math.sqrt(len(rs)), len(rs)))
    return out


LONG = [(r["species"], r["common_name"], r["order"], float(r["adult_mass_g"]) / 1000, float(r["max_longevity_yr"]))
        for r in csv.DictReader(open(LONG_CSV))]                     # (species, name, order, kg, yr)
BATS_WHALES = ("Chiroptera", "Cetacea")
LG_ALL = fit([lg(m) for *_, m, _ in LONG], [lg(t) for *_, t in LONG])
LG_REST = fit([lg(m) for _, _, o, m, _ in LONG if o not in BATS_WHALES],
              [lg(t) for _, _, o, _, t in LONG if o not in BATS_WHALES])
N_REST = sum(1 for r in LONG if r[2] not in BATS_WHALES)


def _group_res(order):
    """The number, the mean and the standard deviation of the residuals of one order against the fit LG_REST."""
    r = [lg(t) - LG_REST[2] - LG_REST[0] * lg(m) for _, _, o, m, t in LONG if o == order]
    mu = sum(r) / len(r)
    return len(r), mu, math.sqrt(sum((x - mu) ** 2 for x in r) / (len(r) - 1))


RES_BATS, RES_WHALES = _group_res("Chiroptera"), _group_res("Cetacea")

# ------------------------------------------------------------------------------------------ heart rate and heartbeats
BRODY_F, BRODY_B = 217.0, -0.27                                      # per minute, kg: f = 217 m^-0.27 (Brody 1945)


def heart_rate(m: float) -> float:
    """The resting heart rate in beats per minute of a mammal of mass m in kg, by Brody's law."""
    return BRODY_F * m**BRODY_B


def beats(m: float, t_yr: float) -> float:
    return heart_rate(m) * t_yr * YEAR / 60


BEATS = [(s, n, o, m, beats(m, t)) for s, n, o, m, t in LONG]
BT_REST = fit([lg(m) for _, _, o, m, _ in BEATS if o not in BATS_WHALES],
              [lg(b) for _, _, o, _, b in BEATS if o not in BATS_WHALES])


def long_row(species: str):
    return next(r for r in LONG if r[0] == species)


MOUSE, ELEPHANT, HUMAN, WHALE = (long_row(s) for s in ("Mus musculus", "Loxodonta africana", "Homo sapiens",
                                                        "Balaenoptera musculus"))

# ------------------------------------------------------------------------------------------ worked examples
PERSON = 70.0
P_PERSON = KL_C34 * PERSON**0.75
SHREW, ELEPH_M = 0.010, 5000.0                                        # kg
PK_SHREW, PK_ELEPH = KL_C34 * SHREW**-0.25, KL_C34 * ELEPH_M**-0.25    # W/kg
P_WHALE_34 = KL_C34 * WHALE[3] ** 0.75
P_WHALE_FIT = 10 ** (BMR_A + BMR_B * lg(WHALE[3]))
P_WHALE_Q = 10 ** (BMR_Q[0] + BMR_Q[1] * lg(WHALE[3]) + BMR_Q[2] * lg(WHALE[3]) ** 2)
M_MAX_BMR = max(m for *_, m, _ in BMR)

# ------------------------------------------------------------------------------------------ bones
# Alexander et al. (1979): the length of the leg bones grows as M^0.35 and the diameter as M^0.36. Elastic similarity
# (McMahon 1973) gives M^(1/4) and M^(3/8); the same stress of standing with lengths in proportion gives M^(1/3) and
# M^(1/2). The ratio of the diameter to the length then grows as M^0.01, M^(1/8) and M^(1/6).
BONE_MASS_RATIO = 1e6                                                  # a shrew of 3 g to an elephant of 3 t
BONE_RATIO = {"measured": BONE_MASS_RATIO**0.01, "elastic": BONE_MASS_RATIO ** (1 / 8),
              "stress": BONE_MASS_RATIO ** (1 / 6)}
A_KNOB, R_KNOB = 0.35, 0.40                                            # the knobs of a bone, in units of d


def bone_outline(cx, yb, L, d):
    """The outline of a bone: a shaft of width d between the centres yb and yb + L of two pairs of knobs."""
    a, r = A_KNOB * d, R_KNOB * d
    yt = yb + L
    p1 = math.atan2(-math.sqrt(r * r - (d / 2 - a) ** 2), d / 2 - a)
    p2 = math.atan2(math.sqrt(r * r - a * a), -a)
    top = []
    for k in range(25):
        t = p1 + (p2 - p1) * k / 24
        top.append((cx + a + r * math.cos(t), yt + r * math.sin(t)))
    q1, q2 = math.pi - p2, math.pi - p2 + (p2 - p1)
    for k in range(1, 25):
        t = q1 + (q2 - q1) * k / 24
        top.append((cx - a + r * math.cos(t), yt + r * math.sin(t)))
    ym = yb + L / 2
    return top + [(x, 2 * ym - y) for x, y in reversed(top)]


# ------------------------------------------------------------------------------------------ the published exponents
# (study, exponent, lower and upper end of the 95 % interval, number of species)
T11, T420 = 2.201, 1.966                                               # Student's t for 11 and 420 degrees of freedom
EXPONENTS = [
    ("Kleiber 1932", KL_B, KL_B - T11 * KL_UB, KL_B + T11 * KL_UB, 13),
    ("Heusner 1991", 0.710, 0.689, 0.731, 391),                       # Dodds et al. (2001), Table I
    ("Heusner, below 10 kg", 0.668, 0.643, 0.693, 357),
    ("Savage 2004", 0.712, 0.699, 0.724, 626),
    ("Kolokotrones 2010", 0.7181, 0.7181 - 1.96 * 0.0076, 0.7181 + 1.96 * 0.0076, 636),
    ("AnAge 2023", BMR_B, BMR_B - T420 * BMR_UB, BMR_B + T420 * BMR_UB, len(BMR)),
]

# Voit (1901) and the values of 1931, per square metre of the surface (Kleiber 1947, Table 1): kg, kcal/m^2/day
VOIT = [("horse", 441, 948, None), ("steer", 342, None, 1465), ("man", 64, 1042, 926), ("dog", 15, 1039, 776),
        ("hen", 2, 1008, 676)]
MEEH_MAN = 12.3                                                       # dm^2 per kg^(2/3)

# ------------------------------------------------------------------------------------- the numbers printed in the text
def _near(v, want, tol):
    assert abs(v - want) <= tol, (v, want)


_near(KL_B, 0.738, 5e-4); _near(KL_UB, 0.0071, 5e-5); _near(KL_C34, 3.475, 5e-4); _near(P_PERSON, 84.1, 0.05)
_near(BMR_B, 0.709, 5e-4); _near(BMR_UB, 0.0079, 5e-5); _near(BMR_Q[2], 0.0365, 5e-5); _near(BMR_PK[0], -0.291, 5e-4)
_near(local_exponent(100)[0], 0.864, 5e-4); _near(local_exponent(100)[1], 0.024, 5e-4)
_near(local_exponent(0.01)[0], 0.572, 5e-4); _near(local_exponent(0.01)[1], 0.022, 5e-4)
_near(LG_REST[0], 0.196, 5e-4); _near(BT_REST[0], -0.074, 5e-4)
assert RES_BATS[0] == 102 and RES_WHALES[0] == 37 and N_REST == 884
_near(RES_BATS[1], 0.37, 5e-3); _near(RES_WHALES[1], -0.02, 5e-3); _near(RES_WHALES[2], 0.14, 5e-3)
_near(sorted(b for _, _, o, _, b in BEATS if o not in BATS_WHALES)[len([1 for _, _, o, _, _ in BEATS if o not in BATS_WHALES]) // 2] / 1e9, 1.35, 5e-3)
_near(MEEH_MAN * 70 ** (2 / 3) / 100, 2.09, 5e-3)


if __name__ == "__main__":
    print("Huxley 1: k=%.4f +- %.4f b=%.5f; 2: k=%.4f +- %.4f b=%.4f; ends %.4f" % (
        HX1[0], HX1[1], 10 ** HX1[2], HX2[0], HX2[1], 10 ** HX2[2], HX2_ENDS))
    print("cov12 %.3g; local exponents" % BMR_COV[1][2], [(m, local_exponent(m)) for m in (0.003, 0.01, 1, 100, 3000)])
    print("Kleiber 13: b=%.4f +- %.4f, a=%.4f +- %.4f, C(1kg)=%.3f W" % (KL_B, KL_UB, KL_A, KL_UA, 10**KL_A))
    print("  SSR min %.5f, 2/3: %.5f (C=%.3f), 3/4: %.5f (C=%.3f)" % (
        KL_SSR_MIN, KL_SSR[2 / 3][0], 10 ** KL_SSR[2 / 3][1], KL_SSR[3 / 4][0], 10 ** KL_SSR[3 / 4][1]))
    print("  mammals: b=%.4f +- %.4f n=%d" % (KL_MAM_B, KL_MAM_UB, len(KL_MAM)))
    print("  C34 = %.4f W/kg^0.75 = %.2f kcal/day" % (KL_C34, KL_C34 * DAY / KCAL))
    print("  man-woman %.3f, dove-steer %.3f, rat(m)-man %.3f" % (two_point("woman", "man"),
                                                                   two_point("ring dove", "steer"),
                                                                   two_point("male rat", "man")))
    for g, a, c, m, p in KLEIBER:
        print("   ", g, a, m, "%.3f W  res %.4f" % (p, lg(p) - KL_A - KL_B * lg(m)))
    print("AnAge BMR n=%d: b=%.4f +- %.4f, a=%.4f +- %.4f, C=%.3f W, sd=%.4f dex" % (
        len(BMR), BMR_B, BMR_UB, BMR_A, BMR_UA, 10**BMR_A, BMR_SD))
    print("  quad", BMR_Q, BMR_UQ, "b2/u=%.2f" % (BMR_Q[2] / BMR_UQ[2]))
    print("  small (<1 kg) n=%d b=%.4f +- %.4f; large b=%.4f +- %.4f" % (N_SMALL, BMR_SMALL[0], BMR_SMALL[1],
                                                                       BMR_LARGE[0], BMR_LARGE[1]))
    print("  per kg slope %.4f +- %.4f" % BMR_PK[:2])
    print("  mass range %.4g kg .. %.4g kg" % (min(m for *_, m, _ in BMR), M_MAX_BMR))
    print("  bins", [(round(x, 2), round(mu, 4), round(u, 4), n) for x, mu, u, n in bmr_bins([-3, -2, -1, 0, 1, 2, 4])])
    print("Longevity n=%d: b=%.4f +- %.4f a=%.4f; rest n=%d b=%.4f +- %.4f a=%.4f" % (
        len(LONG), LG_ALL[0], LG_ALL[1], LG_ALL[2], N_REST, LG_REST[0], LG_REST[1], LG_REST[2]))
    print("residuals: bats n=%d mean %.4f sd %.4f; whales n=%d mean %.4f sd %.4f" % (RES_BATS + RES_WHALES))
    print("Beats rest: b=%.4f +- %.4f, 10^a=%.3g" % (BT_REST[0], BT_REST[1], 10 ** BT_REST[2]))
    bs = sorted(b for _, _, o, _, b in BEATS if o not in BATS_WHALES)
    print("  median %.3g, 10%% %.3g, 90%% %.3g" % (bs[len(bs) // 2], bs[len(bs) // 10], bs[9 * len(bs) // 10]))
    for r in (MOUSE, ELEPHANT, HUMAN, WHALE):
        print("  ", r, "f=%.1f/min beats=%.3g" % (heart_rate(r[3]), beats(r[3], r[4])))
    print("person %.2f W; shrew %.2f W/kg, eleph %.3f W/kg ratio %.2f" % (P_PERSON, PK_SHREW, PK_ELEPH,
                                                                        PK_SHREW / PK_ELEPH))
    print("whale %.0f kg: 3/4 %.0f W, fit %.0f W, quad %.0f W; max mass in BMR %.0f kg, factor %.1f" % (
        WHALE[3], P_WHALE_34, P_WHALE_FIT, P_WHALE_Q, M_MAX_BMR, WHALE[3] / M_MAX_BMR))
    print("exponents", [(s, round(b, 4), round(lo, 4), round(hi, 4)) for s, b, lo, hi, _ in EXPONENTS])
    print("bones", BONE_RATIO)
    print("Meeh man 70 kg S=%.3f m^2, Rubner %.1f W" % (MEEH_MAN * 70 ** (2 / 3) / 100,
                                                       1000 * MEEH_MAN * 70 ** (2 / 3) / 100 * KCAL / DAY))
