"""S15, Chapter 4 (Conservation of energy), part W3: the numbers of the check answers (solutions.md) and of the
problems exr:cen-... (exercises.md, solutions.md), with an assert for each printed value. The numbers need no phb
and no numpy, so `python3 _s15_04c.py` checks and prints them. g is \\const{g}, 9.81 m/s^2. Every body is a made-up
case. The readings of exr:cen-gate, exr:cen-bounces and exr:cen-tracker are simulated.
"""

import math

G = 9.81


def cosd(a):
    return math.cos(math.radians(a))


def sind(a):
    return math.sin(math.radians(a))


def near(x, y, tol=0.5e-3):
    """True when x and y agree to the relative tolerance tol."""
    return abs(x - y) <= tol * max(abs(y), 1e-12)


# ---- check answers -------------------------------------------------------------------------------------------
CHK = {
    "ready": (0.5 * 2.0 * 3.0**2, 4.0 * G * 1.5, 0.5 * 400 * 0.050**2, -6.0 * 3.0),
    "mechanical": (0.5 * 0.50 * 2.0**2 + 0.50 * G * 0.30, math.sqrt(2 * G * 5.0)),
    "roller-coaster": (math.sqrt(2 * G * 30), math.sqrt(2 * G * 10)),
    "pendulum": (math.sqrt(2 * G * 0.20), 2.0 * (1 - cosd(60))),
    "friction": (3.0 * 0.80, 450 / (0.05 * 25 * G)),
    "energy-forms": (0.20 * G * (1.0 - 0.80), 2.0 - 1.2),
    "choosing": (math.sqrt(2 * G * 12), 2 * 2.0 / math.sqrt(2 * G * 1.0)),
    "track-lab": (0.150 * G * 1.000 * (cosd(14.0) - cosd(15.0)),),
}
assert all(near(x, y) for x, y in zip(CHK["ready"], (9.0, 58.86, 0.5, -18.0), strict=True))
assert near(CHK["mechanical"][0], 2.4715) and near(CHK["mechanical"][1], 9.9045, 1e-4)
assert near(CHK["roller-coaster"][0], 24.261, 1e-4) and near(CHK["roller-coaster"][1], 14.007, 1e-4)
assert near(CHK["pendulum"][0], 1.9809, 1e-4) and near(CHK["pendulum"][1], 1.0)
assert near(CHK["friction"][0], 2.4) and near(CHK["friction"][1], 36.697, 1e-4)
assert near(CHK["energy-forms"][0], 0.3924) and near(CHK["energy-forms"][1], 0.8)
assert near(CHK["choosing"][0], 15.344, 1e-4) and near(CHK["choosing"][1], 0.9030, 1e-3)
assert near(CHK["track-lab"][0], 6.431e-3, 1e-3)

# ---- exr:cen-name-system: a ball, a block and a spring ----------------------------------------------------------
NS_M, NS_V, NS_H = 0.40, 5.0, 2.0
NS_K = NS_M * NS_V**2 / 2
NS_UG = NS_M * G * NS_H
NS_E = NS_K + NS_UG
NS_BM, NS_K_SPR, NS_X, NS_HT = 0.50, 250.0, 0.080, 0.90
NS_US = NS_K_SPR * NS_X**2 / 2
NS_BUG = NS_BM * G * NS_HT
NS_BE = NS_US + NS_BUG
assert near(NS_K, 5.0) and near(NS_UG, 7.848) and near(NS_E, 12.848)
assert near(NS_US, 0.80) and near(NS_BUG, 4.4145) and near(NS_BE, 5.2145)

# ---- exr:cen-launcher: a spring launcher and a hump --------------------------------------------------------------
LN_K, LN_X, LN_M, LN_H = 800.0, 0.10, 0.20, 1.5
LN_US = LN_K * LN_X**2 / 2
LN_V0 = math.sqrt(2 * LN_US / LN_M)
LN_UH = LN_M * G * LN_H
LN_VH = math.sqrt(2 * (LN_US - LN_UH) / LN_M)
LN_HMAX = LN_US / (LN_M * G)
LN_M2 = 0.40
LN_UH2 = LN_M2 * G * LN_H
LN_X2 = math.sqrt(2 * LN_UH2 / LN_K)
assert near(LN_US, 4.0) and near(LN_V0, 6.3246, 1e-4) and near(LN_UH, 2.943) and near(LN_VH, 3.2512, 1e-4)
assert near(LN_HMAX, 2.0387, 1e-4) and near(LN_UH2, 5.886) and LN_UH2 > LN_US and near(LN_X2, 0.12131, 1e-4)

# ---- exr:cen-vault: a pole vault, an estimate --------------------------------------------------------------------
PV_V, PV_H0 = 9.5, 1.0
PV_RISE = PV_V**2 / (2 * G)
PV_TOP = PV_H0 + PV_RISE
assert near(PV_RISE, 4.5999, 1e-4) and near(PV_TOP, 5.5999, 1e-4)

# ---- exr:cen-bungee: a bungee jump --------------------------------------------------------------------------------
BJ_M, BJ_L, BJ_K = 70.0, 15.0, 140.0
BJ_V1 = math.sqrt(2 * G * BJ_L)
_a, _b, _c = BJ_K / 2, -BJ_M * G, -BJ_M * G * BJ_L        # (k/2) x^2 - m g x - m g L = 0
BJ_X = (-_b + math.sqrt(_b**2 - 4 * _a * _c)) / (2 * _a)
BJ_DROP = BJ_L + BJ_X
BJ_X0 = BJ_M * G / BJ_K
BJ_VMAX = math.sqrt(2 * G * (BJ_L + BJ_X0) - BJ_K * BJ_X0**2 / BJ_M)
BJ_UG = BJ_M * G * (BJ_L + BJ_X0)
BJ_US0 = BJ_K * BJ_X0**2 / 2
BJ_ETH = BJ_UG - BJ_US0
assert near(BJ_V1, 17.155, 1e-4) and near(BJ_X, 17.991, 1e-4) and near(BJ_DROP, 32.991, 1e-4)
assert near(BJ_M * G * BJ_DROP, BJ_K * BJ_X**2 / 2, 1e-9)
assert near(BJ_X0, 4.905) and near(BJ_VMAX, 18.505, 1e-4) and near(BJ_ETH, 11984.6, 1e-4)

# ---- exr:cen-hills: a coaster that starts with some speed -------------------------------------------------------
HL_M, HL_V, HL_HA, HL_HC, HL_HD = 600.0, 4.0, 35.0, 28.0, 36.0
HL_K = HL_M * HL_V**2 / 2
HL_U = HL_M * G * HL_HA
HL_E = HL_K + HL_U
HL_VB = math.sqrt(HL_V**2 + 2 * G * HL_HA)
HL_VC = math.sqrt(HL_V**2 + 2 * G * (HL_HA - HL_HC))
HL_HMAX = HL_E / (HL_M * G)
HL_VMIN = math.sqrt(2 * G * (HL_HD - HL_HA))
assert near(HL_K, 4800) and near(HL_U, 206010) and near(HL_E, 210810)
assert near(HL_VB, 26.508, 1e-4) and near(HL_VC, 12.383, 1e-4)
assert near(HL_HMAX, 35.8155, 1e-5) and HL_HMAX < HL_HD and near(HL_VMIN, 4.4294, 1e-4)

# ---- exr:cen-foucault: a long pendulum ----------------------------------------------------------------------------
FC_L, FC_M, FC_TH = 20.0, 28.0, 3.0
FC_H = FC_L * (1 - cosd(FC_TH))
FC_U = FC_M * G * FC_H
FC_V = math.sqrt(2 * G * FC_H)
assert near(FC_H, 0.027409, 1e-4) and near(FC_U, 7.5288, 1e-4) and near(FC_V, 0.73333, 1e-4)

# ---- exr:cen-peg: Galileo's nail ----------------------------------------------------------------------------------
PG_L, PG_M, PG_TH, PG_D = 1.20, 0.50, 40.0, 0.90
PG_H = PG_L * (1 - cosd(PG_TH))
PG_V = math.sqrt(2 * G * PG_H)
PG_R = PG_L - PG_D
PG_PHI = math.degrees(math.acos(1 - PG_H / PG_R))
PG_U = PG_M * G * PG_H
assert near(PG_H, 0.28075, 1e-4) and near(PG_V, 2.3470, 1e-4) and near(PG_R, 0.30)
assert near(PG_PHI, 86.32, 1e-3) and PG_H < PG_R and near(PG_U, 1.3771, 1e-4)

# ---- exr:cen-gate: speeds at the bottom from a light gate (simulated) -------------------------------------------
GT_L = 0.500
GT_TH = (10.0, 20.0, 30.0, 45.0, 60.0)
GT_V = (0.38, 0.76, 1.13, 1.68, 2.19)                    # simulated, +-0.01 m/s
GT_H = tuple(GT_L * (1 - cosd(t)) for t in GT_TH)
GT_VP = tuple(math.sqrt(2 * G * h) for h in GT_H)
GT_RATIO = tuple(v * v / h for v, h in zip(GT_V, GT_H, strict=True))
GT_MEAN = sum(GT_RATIO) / len(GT_RATIO)
GT_KEPT = GT_MEAN / (2 * G)
assert [round(1000 * h, 1) for h in GT_H] == [7.6, 30.2, 67.0, 146.4, 250.0]
assert [round(v, 3) for v in GT_VP] == [0.386, 0.769, 1.146, 1.695, 2.215]
assert [round(r, 1) for r in GT_RATIO] == [19.0, 19.2, 19.1, 19.3, 19.2]
assert near(GT_MEAN, 19.137, 1e-4) and round(100 * (1 - GT_KEPT), 1) == 2.5

# ---- exr:cen-brakes: down a long hill at a steady speed ---------------------------------------------------------
BR_M, BR_D, BR_H, BR_V, BR_F = 90.0, 400.0, 32.0, 8.0, 12.0
BR_U = BR_M * G * BR_H
BR_AIR = BR_F * BR_D
BR_BRAKE = BR_U - BR_AIR
BR_VFREE = math.sqrt(BR_V**2 + 2 * G * BR_H)
assert near(BR_U, 28252.8) and near(BR_AIR, 4800) and near(BR_BRAKE, 23452.8) and near(BR_VFREE, 26.302, 1e-4)

# ---- exr:cen-runout: a skier, a rough slope and a run-out -------------------------------------------------------
RO_M, RO_LS, RO_TH, RO_MU = 65.0, 40.0, 18.0, 0.060
RO_H = RO_LS * sind(RO_TH)
RO_X = RO_LS * cosd(RO_TH)
RO_U = RO_M * G * RO_H
RO_FN = RO_M * G * cosd(RO_TH)
RO_F = RO_MU * RO_FN
RO_ETH1 = RO_F * RO_LS
RO_K = RO_U - RO_ETH1
RO_V = math.sqrt(2 * RO_K / RO_M)
RO_F2 = RO_MU * RO_M * G
RO_D = RO_K / RO_F2
RO_TOTAL = RO_X + RO_D
RO_X30 = RO_H / math.tan(math.radians(30.0))
assert near(RO_H, 12.361, 1e-4) and near(RO_X, 38.042, 1e-4) and near(RO_U, 7882.0, 1e-4)
assert near(RO_FN, 606.44, 1e-4) and near(RO_F, 36.386, 1e-4) and near(RO_ETH1, 1455.5, 1e-4)
assert near(RO_K, 6426.5, 1e-4) and near(RO_V, 14.062, 1e-4) and near(RO_F2, 38.259, 1e-4)
assert near(RO_D, 167.97, 1e-4) and near(RO_TOTAL, RO_H / RO_MU, 1e-12) and near(RO_TOTAL, 206.02, 1e-4)
assert near(RO_X30, 21.410, 1e-4) and RO_MU < math.tan(math.radians(RO_TH))
RO_E = RO_TOTAL - RO_X30  # (e): from the foot of the 30 degree slope
assert near(RO_E, 184.60, 1e-4) and round(RO_E) == 185

# ---- exr:cen-playground: up the ladder, down the slide ---------------------------------------------------------
PL_M, PL_H, PL_V, PL_CHEM = 25.0, 2.5, 4.0, 2500.0
PL_U = PL_M * G * PL_H
PL_K = PL_M * PL_V**2 / 2
PL_ETH = PL_U - PL_K
PL_BODY = PL_CHEM - PL_U
assert near(PL_U, 613.125) and near(PL_K, 200) and near(PL_ETH, 413.125) and near(PL_BODY, 1886.875)

# ---- exr:cen-catapult: a Sankey diagram from numbers ------------------------------------------------------------
CT_US, CT_M, CT_V, CT_H = 6.0, 0.050, 14.0, 8.0
CT_K = CT_M * CT_V**2 / 2
CT_LOST1 = CT_US - CT_K
CT_U = CT_M * G * CT_H
CT_AIR = CT_K - CT_U
CT_HFREE = CT_V**2 / (2 * G)
assert near(CT_K, 4.9) and near(CT_LOST1, 1.1) and near(CT_U, 3.924) and near(CT_AIR, 0.976)
assert near(CT_HFREE, 9.9898, 1e-4)
CT_WIDTHS = [round(e, 1) for e in (CT_US, CT_K, CT_LOST1, CT_U, CT_AIR)]  # (c): 1 cm for each joule
assert CT_WIDTHS == [6.0, 4.9, 1.1, 3.9, 1.0]

# ---- exr:cen-bounces: bounce after bounce (simulated) -----------------------------------------------------------
BN_M = 0.058
BN_H = (2.00, 1.48, 1.10, 0.81, 0.60)                    # simulated, +-0.01 m
BN_FR = tuple(b / a for a, b in zip(BN_H, BN_H[1:]))
BN_MEAN = sum(BN_FR) / len(BN_FR)
BN_ETH = tuple(BN_M * G * (a - b) for a, b in zip(BN_H, BN_H[1:]))
BN_H5 = BN_H[-1] * 0.74
BN_H6 = BN_H5 * 0.74
BN_ALL = BN_M * G * BN_H[0]
BN_FOUR = BN_M * G * (BN_H[0] - BN_H[-1])
assert [round(f, 3) for f in BN_FR] == [0.74, 0.743, 0.736, 0.741] and round(BN_MEAN, 2) == 0.74
assert [round(1000 * e) for e in BN_ETH] == [296, 216, 165, 119]
assert near(BN_H5, 0.444) and near(BN_H6, 0.32856) and near(BN_ALL, 1.13796) and near(BN_FOUR, 0.79657, 1e-4)

# ---- exr:cen-routes: energy or forces? --------------------------------------------------------------------------
RT_VS = 3.0
RT_HS = RT_VS**2 / (2 * G)
RT_V0 = 12.0
RT_H = RT_V0**2 / (2 * G)
RT_T = RT_V0 / G
assert near(RT_HS, 0.45872, 1e-4) and near(RT_H, 7.3394, 1e-4) and near(RT_T, 1.2232, 1e-4)

# ---- exr:cen-tracker: the loss in each swing from a video (simulated) ------------------------------------------
TR_M, TR_L, TR_DH = 0.200, 0.800, 0.6e-3
TR_N = (0, 2, 4, 6, 8, 10)
TR_H = (52.4e-3, 50.2e-3, 48.3e-3, 46.0e-3, 44.1e-3, 42.0e-3)   # simulated, +-0.6 mm
TR_E = tuple(TR_M * G * h for h in TR_H)
TR_DE = TR_M * G * TR_DH
TR_LOSS = (TR_E[0] - TR_E[-1]) / 10
TR_DLOSS = 2 * TR_DE / 10
_nm = sum(TR_N) / len(TR_N)
_em = sum(TR_E) / len(TR_E)
TR_SLOPE = sum((n - _nm) * (e - _em) for n, e in zip(TR_N, TR_E, strict=True)) / sum((n - _nm) ** 2 for n in TR_N)
TR_TH0 = math.degrees(math.acos(1 - TR_H[0] / TR_L))
TR_TH1 = math.degrees(math.acos(1 - TR_H[-1] / TR_L))
TR_THM = (TR_TH0 + TR_TH1) / 2
TR_PATH = 4 * (TR_THM / 360) * 2 * math.pi * TR_L
TR_F = TR_LOSS / TR_PATH
TR_W = TR_M * G
TR_FRAC = TR_F / TR_W
TR_PART = TR_LOSS / TR_E[0]
assert [round(1000 * e, 1) for e in TR_E] == [102.8, 98.5, 94.8, 90.3, 86.5, 82.4]
assert near(TR_DE, 1.1772e-3) and near(TR_LOSS, 2.0405e-3, 1e-4) and near(TR_DLOSS, 0.23544e-3, 1e-4)
assert round(-1000 * TR_SLOPE, 2) == 2.03
assert round(TR_TH0, 1) == 20.9 and round(TR_TH1, 1) == 18.6 and round(TR_THM, 1) == 19.8
assert round(TR_PATH, 3) == 1.103 and round(1000 * TR_F, 2) == 1.85 and near(TR_W, 1.962)
assert round(TR_FRAC, 5) == 0.00094 and round(100 * TR_PART, 1) == 2.0

if __name__ == "__main__":
    for k, v in CHK.items():
        print("chk", k, [round(x, 4) for x in v])
    print("name-system", NS_K, round(NS_UG, 4), round(NS_E, 4), round(NS_US, 4), round(NS_BUG, 4), round(NS_BE, 4))
    print("launcher", LN_US, round(LN_V0, 4), round(LN_UH, 4), round(LN_VH, 4), round(LN_HMAX, 4), round(LN_UH2, 4),
          round(LN_X2, 5))
    print("vault", round(PV_RISE, 4), round(PV_TOP, 4))
    print("bungee", round(BJ_V1, 4), round(BJ_X, 4), round(BJ_DROP, 4), BJ_X0, round(BJ_VMAX, 4), round(BJ_UG, 2),
          round(BJ_US0, 2), round(BJ_ETH, 2))
    print("hills", HL_K, round(HL_U, 2), round(HL_E, 2), round(HL_VB, 4), round(HL_VC, 4), round(HL_HMAX, 4),
          round(HL_VMIN, 4))
    print("foucault", round(FC_H, 6), round(FC_U, 4), round(FC_V, 5))
    print("peg", round(PG_H, 5), round(PG_V, 4), round(PG_R, 3), round(PG_PHI, 3), round(PG_U, 4))
    print("gate", [round(h, 5) for h in GT_H], [round(v, 4) for v in GT_VP], [round(r, 3) for r in GT_RATIO],
          round(GT_MEAN, 4), round(GT_KEPT, 4))
    print("brakes", round(BR_U, 2), BR_AIR, round(BR_BRAKE, 2), round(BR_VFREE, 4))
    print("runout", round(RO_H, 4), round(RO_X, 4), round(RO_U, 2), round(RO_FN, 3), round(RO_F, 4),
          round(RO_ETH1, 2), round(RO_K, 2), round(RO_V, 4), round(RO_F2, 4), round(RO_D, 3), round(RO_TOTAL, 3),
          round(RO_X30, 3))
    print("playground", PL_U, PL_K, PL_ETH, PL_BODY)
    print("catapult", round(CT_K, 4), round(CT_LOST1, 4), round(CT_U, 4), round(CT_AIR, 4), round(CT_HFREE, 4))
    print("bounces", [round(f, 4) for f in BN_FR], round(BN_MEAN, 4), [round(e, 4) for e in BN_ETH],
          round(BN_H5, 4), round(BN_H6, 4), round(BN_ALL, 4), round(BN_FOUR, 4))
    print("routes", round(RT_HS, 4), round(RT_H, 4), round(RT_T, 4))
    print("tracker", [round(1000 * e, 2) for e in TR_E], round(1000 * TR_DE, 4), round(1000 * TR_LOSS, 4),
          round(1000 * TR_DLOSS, 4), round(1000 * TR_SLOPE, 4), round(TR_TH0, 3), round(TR_TH1, 3), round(TR_THM, 3),
          round(TR_PATH, 4), round(1000 * TR_F, 4), round(TR_FRAC, 6), round(TR_PART, 4))
