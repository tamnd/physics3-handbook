"""S14, Chapter 13, problems (part W3): the numbers of exercises.md and solutions.md, shared by the figures
s14-13-exr-... . Run this file to print every number that the problems and solutions give; the asserts check the
numbers as printed in the text. g is \\const{g}, 9.81 m/s^2. Values marked MADE UP are made up for a problem. In all
problems the strings and ropes are light and do not stretch, and the pulleys are light and smooth, unless a problem
says otherwise.

MISTAKE (exr:nla-mistake, fig:nla-exr-mistake): a sledge of 12 kg on level snow, a level rope pull of 30 N, mu_k =
0.10 (MADE UP). Friction 11.772 N. The wrong work adds it: a = 41.772 / 12 = 3.481 m/s^2. Right: a = 18.228 / 12 =
1.519 m/s^2. From rest, 5.0 m takes 2.566 s. With no pull the wrong formula gives 0.981 m/s^2 forward.

TWO HANG (exr:nla-three-formulas, fig:nla-exr-two-hang): a block m = 2.0 kg on a smooth level table, a pulley at each
edge, m1 = 0.50 kg hangs on the left and m2 = 1.5 kg on the right. a = (m2 - m1) g / (m + m1 + m2) = 2.4525 m/s^2,
F_T1 = m1 (g + a) = 6.131 N (left string), F_T2 = m2 (g - a) = 11.036 N (right string), F_T2 - F_T1 = 4.905 N = m a.

TRACTOR (exr:nla-tractor, fig:nla-exr-tractor): a tractor tows two trailers on bars, the front one 1200 kg, the rear
one 800 kg. a = 0.60 m/s^2: F_T2 = 480 N, F_T1 = 1200 N. With a rolling resistance of 0.020 of each weight (MADE UP),
235.44 N and 156.96 N: F_T2 = 636.96 N, F_T1 = 1592.4 N. Braking at 1.5 m/s^2 with the same resistance: F_T2 =
-1043.04 N, F_T1 = -2607.6 N (the bars push back on the trailers).

BOXES (exr:nla-boxes): crates of 30 kg (pushed) and 20 kg in contact on a level floor, mu_k = 0.25, a level push of
180 N. Friction 73.575 N and 49.05 N, a = 1.1475 m/s^2, contact push 72.0 N = F m2 / (m1 + m2), and the same on a
smooth floor. If only the floor under the 20 kg crate is smooth: a = 2.1285 m/s^2, contact push 42.57 N.

TOW (exr:nla-tow, fig:nla-exr-tow): a car of 1200 kg tows a car of 1000 kg; the rope breaks above 2500 N; resistance
300 N on the towed car and 350 N on the front car (MADE UP). Largest a = 2.2 m/s^2, push of the road on the drive
wheels 5490 N, 0 to 15 m/s in 6.82 s. Slowing at 1.0 m/s^2: the towed car by itself slows at 0.30 m/s^2; its own
brakes must give 700 N.

ATWOOD DESIGN (exr:nla-atwood-design): m1 = 0.200 kg, a = g/10: m2 = 0.2444 kg, F_T = m1 (g + a) = 2.158 N, a fall
of 0.80 m in 1.277 s. With m2 = 20 kg: a = 9.616 m/s^2, F_T = 3.885 N, near 2 m1 g = 3.924 N.

LIFT (exr:nla-lift, fig:nla-exr-lift): a lift car with its people 1120 kg, a counterweight 1000 kg on one cable over
the top wheel, motor off, no friction (a model). a = 0.5553 m/s^2 (car down), F_T = 10 365 N. The motor holds the car
at rest with 1177.2 N. The empty car of 800 kg: a = 1.090 m/s^2 (car up). A passenger of 80 kg in the first case:
F_N = 740.4 N against a weight of 784.8 N.

BENCH (exr:nla-bench, fig:nla-exr-bench): a block of 0.75 kg, mu_s = 0.45, mu_k = 0.30 (MADE UP), slotted masses of
50 g on a hanger of 50 g. The limit is mu_s m1 = 0.3375 kg: 0.30 kg (6 pieces) stays, 0.35 kg (7 pieces) starts. At
rest with 0.30 kg: static friction 2.943 N. With 0.35 kg: a = 1.1148 m/s^2, F_T = 3.043 N, weight 3.4335 N, 0.50 m in
0.947 s. On a smooth track: a = 3.121 m/s^2.

CREVASSE (exr:nla-crevasse, fig:nla-exr-crevasse): climber A of 65 kg on level snow, B of 75 kg falls over the edge,
the edge acts as a smooth pulley (a model). Smooth snow: a = 5.255 m/s^2, F_T = 341.6 N. mu_s = 0.30 (MADE UP): the
largest friction 191.3 N against 735.75 N, holding needs mu_s > 1.154. mu_k = 0.20 (MADE UP): a = 4.344 m/s^2, F_T =
409.9 N, B falls 2.17 m in the first 1.0 s. To hold B at rest, an ice axe must give 544.5 N.

RAMP (exr:nla-ramp, fig:nla-exr-ramp): a ramp of rise 0.50 m, base 1.20 m, length 1.30 m; a crate of 4.0 kg, a bucket
of 1.5 kg on a rope over a pulley at the top; mu_s = 0.25, mu_k = 0.20 (MADE UP). F_par = 15.092 N, F_perp = 36.222
N, largest static friction 9.055 N, sliding friction 7.244 N. At rest: static friction 0.377 N up the slope. Shoved up
the slope at 0.80 m/s: a = -1.386 m/s^2, it stops after 0.231 m. Shoved down at 0.80 m/s: it slows at 1.249 m/s^2 and
stops after 0.256 m. It stays at rest for buckets of 0.615 kg to 2.462 kg.

TWO SLOPES (exr:nla-two-slopes, fig:nla-exr-two-slopes): a double ramp of height h = 0.60 m, sides L1 = 1.00 m and L2
= 0.75 m, two blocks of 2.0 kg, smooth. a = (m2 h/L2 - m1 h/L1) g / (m1 + m2) = 0.981 m/s^2, F_T = 13.734 N. They
balance when m1 / m2 = L1 / L2.

MILESTONE TRACK (exr:nla-ms-track): a cart of 0.500 kg pulled by a hanging mass of 0.060 kg, each sure to 1 g (MADE
UP). a0 = 1.0511 m/s^2; the 1 g of the hanging mass adds 0.0175, the 1 g of the cart 0.0019: +- 0.019. Measured 1.00
+- 0.02 (MADE UP): it fails. A friction run of 3.0 g +- 0.5 g: F_f = 0.0294 N, a = 0.9985 m/s^2, the 0.5 g adds
0.0088: +- 0.028. It passes.

LAB READINGS (exr:nla-lab-readings, fig:nla-exr-lab-y): bottles of 0.920 kg and 1.080 kg, M = 2.000 kg, a0 = 0.7848
m/s^2. The computer took a friction of 0.20 N, so a = 0.6848 m/s^2, and a scatter of 2 mm, rounded to the millimetre
(SIMULATED). Release at t = 0 from rest, readings every 0.2 s to 1.4 s: y = 0.014, 0.055, 0.122, 0.220,
0.343, 0.491, 0.669 m. The line of y against t^2 has the slope 0.3412 m/s^2, so a = 0.682 m/s^2, and F_f = M (a0 - a)
= 0.205 N +- 0.060 N (with da = 0.020 and da0 = 0.0098).

LAB PLAN (exr:nla-lab-plan): M = 1.000 kg with the same friction 0.20 N: gap 0.196 m/s^2. Friction from one pair:
M (da0 + da): 2.000 kg x (0.0098 + 0.020) = 0.060 N, 1.000 kg x (0.0196 + 0.020) = 0.040 N.

CLAIMS (exr:nla-claims): (a) a hoist speeds a bag of 40 kg up at 0.50 m/s^2: F_T = 412.4 N, not the weight 392.4 N.
(b) Buckets of 10 kg and 9.0 kg over a pulley: a = 0.5163 m/s^2, F_T = 92.94 N. (c) One tension at both ends. (d) A
toy truck of 0.80 kg on a table held by a cup of coins of 0.15 kg, all at rest: static friction 1.4715 N.
"""

import math

import numpy as np

from phb.figlib import style
from phb.figlib import physics as ph

G = 9.81                 # m/s^2, \const{g}


def near(x, y, tol=5e-4):
    return abs(x - y) < tol


# ---------------------------------------------------------------- mistake
MK_M, MK_F, MK_MUK = 12.0, 30.0, 0.10
MK_FF = MK_MUK * MK_M * G
MK_FN = MK_M * G
MK_AW = (MK_F + MK_FF) / MK_M
MK_A = (MK_F - MK_FF) / MK_M
MK_X = 5.0
MK_T = math.sqrt(2 * MK_X / MK_A)
MK_A0W = MK_FF / MK_M
assert near(MK_FF, 11.772) and round(MK_AW, 3) == 3.481 and round(MK_A, 3) == 1.519
assert round(MK_T, 3) == 2.566 and near(MK_A0W, 0.981)

# ---------------------------------------------------------------- two hang
TH_M, TH_M1, TH_M2 = 2.0, 0.50, 1.5
TH_A = (TH_M2 - TH_M1) * G / (TH_M + TH_M1 + TH_M2)
TH_T1 = TH_M1 * (G + TH_A)
TH_T2 = TH_M2 * (G - TH_A)
assert near(TH_A, 2.4525, 1e-12) and round(TH_T1, 3) == 6.131 and round(TH_T2, 3) == 11.036
assert near(TH_T2 - TH_T1, TH_M * TH_A, 1e-12) and near(TH_M * TH_A, 4.905, 1e-12)

# ---------------------------------------------------------------- tractor
TR_M1, TR_M2 = 1200.0, 800.0        # front, rear trailer
TR_A = 0.60
TR_T2 = TR_M2 * TR_A
TR_T1 = (TR_M1 + TR_M2) * TR_A
TR_C = 0.020
TR_R1, TR_R2 = TR_C * TR_M1 * G, TR_C * TR_M2 * G
TR_T2R = TR_M2 * TR_A + TR_R2
TR_T1R = (TR_M1 + TR_M2) * TR_A + TR_R1 + TR_R2
TR_AB = -1.5
TR_T2B = TR_M2 * TR_AB + TR_R2
TR_T1B = (TR_M1 + TR_M2) * TR_AB + TR_R1 + TR_R2
assert near(TR_T2, 480) and near(TR_T1, 1200)
assert near(TR_R1, 235.44) and near(TR_R2, 156.96) and near(TR_T2R, 636.96) and near(TR_T1R, 1592.4)
assert near(TR_T2B, -1043.04) and near(TR_T1B, -2607.6)
assert near(TR_T1R - TR_T2R - TR_R1, TR_M1 * TR_A)

# ---------------------------------------------------------------- boxes
BX_M1, BX_M2, BX_MUK, BX_F = 30.0, 20.0, 0.25, 180.0
BX_F1, BX_F2 = BX_MUK * BX_M1 * G, BX_MUK * BX_M2 * G
BX_A = (BX_F - BX_F1 - BX_F2) / (BX_M1 + BX_M2)
BX_P = BX_M2 * BX_A + BX_F2
BX_P0 = BX_F * BX_M2 / (BX_M1 + BX_M2)
BX_AS = (BX_F - BX_F1) / (BX_M1 + BX_M2)
BX_PS = BX_M2 * BX_AS
assert near(BX_F1, 73.575) and near(BX_F2, 49.05) and near(BX_A, 1.1475) and near(BX_P, 72.0) and near(BX_P0, 72.0)
assert near(BX_F - BX_P - BX_F1, BX_M1 * BX_A)
assert near(BX_AS, 2.1285) and near(BX_PS, 42.57)

# ---------------------------------------------------------------- tow
TW_M1, TW_M2 = 1200.0, 1000.0       # front car, towed car
TW_TMAX, TW_R2, TW_R1 = 2500.0, 300.0, 350.0
TW_A = (TW_TMAX - TW_R2) / TW_M2
TW_F = TW_M1 * TW_A + TW_R1 + TW_TMAX
TW_V = 15.0
TW_T = TW_V / TW_A
TW_AS = 1.0
TW_A2 = TW_R2 / TW_M2
TW_BR = TW_M2 * TW_AS - TW_R2
assert near(TW_A, 2.2) and near(TW_F, 5490) and round(TW_T, 2) == 6.82
assert near(TW_F - TW_R1 - TW_R2, (TW_M1 + TW_M2) * TW_A)
assert near(TW_A2, 0.30) and near(TW_BR, 700)

# ---------------------------------------------------------------- atwood design
AD_M1 = 0.200
AD_A = G / 10
AD_M2 = AD_M1 * (G + AD_A) / (G - AD_A)
AD_T = AD_M1 * (G + AD_A)
AD_Y = 0.80
AD_TF = math.sqrt(2 * AD_Y / AD_A)
AD_BIG = 20.0
AD_ABIG = (AD_BIG - AD_M1) * G / (AD_BIG + AD_M1)
AD_TBIG = 2 * AD_M1 * AD_BIG * G / (AD_BIG + AD_M1)
assert round(AD_M2, 4) == 0.2444 and round(AD_T, 3) == 2.158 and near(AD_M2 * (G - AD_A), AD_T, 1e-12)
assert round(AD_TF, 3) == 1.277 and round(AD_ABIG, 3) == 9.616 and round(AD_TBIG, 3) == 3.885
assert near(2 * AD_M1 * G, 3.924)

# ---------------------------------------------------------------- lift
LF_MC, LF_MW = 1120.0, 1000.0
LF_A = (LF_MC - LF_MW) * G / (LF_MC + LF_MW)
LF_T = 2 * LF_MC * LF_MW * G / (LF_MC + LF_MW)
LF_HOLD = (LF_MC - LF_MW) * G
LF_ME = 800.0
LF_AE = (LF_MW - LF_ME) * G / (LF_MW + LF_ME)
LF_MP = 80.0
LF_FN = LF_MP * (G - LF_A)
LF_WP = LF_MP * G
assert round(LF_A, 4) == 0.5553 and round(LF_T) == 10365 and near(LF_HOLD, 1177.2)
assert round(LF_AE, 3) == 1.090 and round(LF_FN, 1) == 740.4 and near(LF_WP, 784.8)

# ---------------------------------------------------------------- bench
BN_M1, BN_MUS, BN_MUK, BN_SLOT = 0.75, 0.45, 0.30, 0.050
BN_LIM = BN_MUS * BN_M1
BN_N = [n for n in range(1, 12) if n * BN_SLOT > BN_LIM][0]
BN_REST = (BN_N - 1) * BN_SLOT
BN_GO = BN_N * BN_SLOT
BN_FS = BN_REST * G
BN_A = (BN_GO - BN_MUK * BN_M1) * G / (BN_M1 + BN_GO)
BN_T = BN_GO * (G - BN_A)
BN_W = BN_GO * G
BN_X = 0.50
BN_TX = math.sqrt(2 * BN_X / BN_A)
BN_A0 = BN_GO * G / (BN_M1 + BN_GO)
assert near(BN_LIM, 0.3375) and BN_N == 7 and near(BN_REST, 0.30) and near(BN_GO, 0.35)
assert near(BN_FS, 2.943) and round(BN_A, 4) == 1.1148 and round(BN_T, 3) == 3.043 and near(BN_W, 3.4335)
assert round(BN_TX, 3) == 0.947 and round(BN_A0, 3) == 3.121
assert BN_FS < BN_MUS * BN_M1 * G

# ---------------------------------------------------------------- crevasse
CV_MA, CV_MB = 65.0, 75.0
CV_A0 = CV_MB * G / (CV_MA + CV_MB)
CV_T0 = CV_MA * CV_A0
CV_MUS, CV_MUK = 0.30, 0.20
CV_FS = CV_MUS * CV_MA * G
CV_WB = CV_MB * G
CV_NEED = CV_MB / CV_MA
CV_A = (CV_MB - CV_MUK * CV_MA) * G / (CV_MA + CV_MB)
CV_T = CV_MB * (G - CV_A)
CV_Y = 0.5 * CV_A * 1.0 ** 2
CV_AXE = CV_WB - CV_FS
assert round(CV_A0, 3) == 5.255 and round(CV_T0, 1) == 341.6
assert round(CV_FS, 1) == 191.3 and near(CV_WB, 735.75) and round(CV_NEED, 3) == 1.154
assert round(CV_A, 3) == 4.344 and round(CV_T, 1) == 409.9 and round(CV_Y, 2) == 2.17 and round(CV_AXE, 1) == 544.5
assert near(CV_T - CV_MUK * CV_MA * G, CV_MA * CV_A)

# ---------------------------------------------------------------- ramp
RP_H, RP_D, RP_L = 0.50, 1.20, 1.30
RP_M1, RP_M2, RP_MUS, RP_MUK = 4.0, 1.5, 0.25, 0.20
RP_V = 0.80
assert near(RP_H ** 2 + RP_D ** 2, RP_L ** 2, 1e-12)
RP_W1 = RP_M1 * G
RP_FPAR = RP_W1 * RP_H / RP_L
RP_FPERP = RP_W1 * RP_D / RP_L
RP_FSMAX = RP_MUS * RP_FPERP
RP_FK = RP_MUK * RP_FPERP
RP_W2 = RP_M2 * G
RP_FSTAT = RP_FPAR - RP_W2          # needed static friction, up the slope if > 0
RP_AUP = (RP_W2 - RP_FPAR - RP_FK) / (RP_M1 + RP_M2)
RP_SUP = RP_V ** 2 / (2 * -RP_AUP)
RP_ADN = (RP_FPAR - RP_W2 - RP_FK) / (RP_M1 + RP_M2)   # along down the slope
RP_SDN = RP_V ** 2 / (2 * -RP_ADN)
RP_LO = (RP_FPAR - RP_FSMAX) / G
RP_HI = (RP_FPAR + RP_FSMAX) / G
assert round(RP_FPAR, 3) == 15.092 and round(RP_FPERP, 3) == 36.222
assert round(RP_FSMAX, 3) == 9.055 and round(RP_FK, 3) == 7.244 and near(RP_W2, 14.715)
assert round(RP_FSTAT, 3) == 0.377 and RP_FSTAT < RP_FSMAX
assert round(RP_AUP, 3) == -1.386 and round(RP_SUP, 3) == 0.231
assert round(RP_ADN, 3) == -1.249 and round(RP_SDN, 3) == 0.256
assert round(RP_LO, 3) == 0.615 and round(RP_HI, 3) == 2.462

# ---------------------------------------------------------------- two slopes
TS_H, TS_L1, TS_L2 = 0.60, 1.00, 0.75
TS_D1 = math.sqrt(TS_L1 ** 2 - TS_H ** 2)
TS_D2 = math.sqrt(TS_L2 ** 2 - TS_H ** 2)
TS_M1 = TS_M2 = 2.0
TS_P1 = TS_M1 * G * TS_H / TS_L1
TS_P2 = TS_M2 * G * TS_H / TS_L2
TS_A = (TS_P2 - TS_P1) / (TS_M1 + TS_M2)
TS_T = TS_P1 + TS_M1 * TS_A
assert near(TS_D1, 0.80, 1e-12) and near(TS_D2, 0.45, 1e-12)
assert near(TS_P1, 11.772) and near(TS_P2, 15.696) and near(TS_A, 0.981) and near(TS_T, 13.734)
assert near(TS_P2 - TS_T, TS_M2 * TS_A)
TS_RATIO = TS_L1 / TS_L2

# ---------------------------------------------------------------- milestone track
MT_M1, MT_M2, MT_DM = 0.500, 0.060, 0.001
MT_A0 = MT_M2 * G / (MT_M1 + MT_M2)
MT_D2 = MT_DM * G / (MT_M1 + MT_M2)
MT_D1 = MT_A0 * MT_DM / (MT_M1 + MT_M2)
MT_DA0 = MT_D2 + MT_D1
MT_AM, MT_DAM = 1.00, 0.02
MT_F0, MT_DF0 = 0.0030, 0.0005
MT_FF = MT_F0 * G
MT_A = (MT_M2 * G - MT_FF) / (MT_M1 + MT_M2)
MT_DF = MT_DF0 * G / (MT_M1 + MT_M2)
MT_DA = MT_DA0 + MT_DF
assert round(MT_A0, 4) == 1.0511 and round(MT_D2, 4) == 0.0175 and round(MT_D1, 4) == 0.0019
assert round(MT_DA0, 3) == 0.019
assert abs(MT_A0 - MT_AM) > MT_DA0 + MT_DAM
assert round(MT_FF, 4) == 0.0294 and round(MT_A, 4) == 0.9985 and round(MT_DF, 4) == 0.0088
assert round(MT_DA, 3) == 0.028 and abs(MT_A - MT_AM) < MT_DA + MT_DAM

# ---------------------------------------------------------------- lab readings (SIMULATED)
LR_M1, LR_M2 = 0.920, 1.080
LR_M = LR_M1 + LR_M2
LR_A0 = (LR_M2 - LR_M1) * G / LR_M
LR_FF = 0.20
LR_ATRUE = LR_A0 - LR_FF / LR_M
LR_T = np.round(np.arange(1, 8) * 0.2, 1)
_rng = np.random.default_rng(1313)
LR_Y = np.round(0.5 * LR_ATRUE * LR_T ** 2 + _rng.normal(0.0, 0.002, LR_T.size), 3)
LR_T2 = LR_T ** 2
LR_SLOPE, LR_ICPT = np.polyfit(LR_T2, LR_Y, 1)
LR_A = 2 * LR_SLOPE
LR_DA = 0.020
LR_DA0 = 0.002 * G / LR_M
LR_FFM = LR_M * (LR_A0 - LR_A)
LR_DFF = LR_M * (LR_DA0 + LR_DA)
LR_FRUN, LR_DFRUN = 0.196, 0.049
assert near(LR_A0, 0.7848, 1e-12) and near(LR_ATRUE, 0.6848, 1e-12) and near(LR_DA0, 0.0098, 1e-4)
assert abs(LR_A - LR_ATRUE) < 0.02
assert abs(LR_FFM - LR_FRUN) < LR_DFF + LR_DFRUN
assert LR_Y.tolist() == [0.014, 0.055, 0.122, 0.220, 0.343, 0.491, 0.669]
assert round(LR_SLOPE, 4) == 0.3412 and round(LR_A, 3) == 0.682 and round(LR_FFM, 3) == 0.205 and round(LR_DFF, 2) == 0.06

# ---------------------------------------------------------------- lab plan
LP_M = 1.000
LP_GAP = 0.196 / LP_M
LP_DA0 = 0.002 * G / LP_M
LP_DF1 = LR_M * (LR_DA0 + LR_DA)
LP_DF2 = LP_M * (LP_DA0 + LR_DA)
assert near(LP_GAP, 0.196) and near(LP_DA0, 0.0196) and round(LP_DF1, 3) == 0.060 and round(LP_DF2, 3) == 0.040

# ---------------------------------------------------------------- claims
CL_M, CL_A = 40.0, 0.50
CL_T = CL_M * (G + CL_A)
CL_W = CL_M * G
CL_M1, CL_M2 = 9.0, 10.0
CL_AA = (CL_M2 - CL_M1) * G / (CL_M1 + CL_M2)
CL_TA = 2 * CL_M1 * CL_M2 * G / (CL_M1 + CL_M2)
CL_CUP = 0.15
CL_FS = CL_CUP * G
assert near(CL_T, 412.4) and near(CL_W, 392.4) and round(CL_AA, 4) == 0.5163 and round(CL_TA, 2) == 92.94
assert near(CL_FS, 1.4715)


# ---------------------------------------------------------------- drawing helpers
def car(c, x, w=1.1, label=None, facing=1):
    """A car seen from the side on the road y = 0, its middle at x, w long, facing right (facing=1) or left: a body,
    a cabin with a window, and two wheels. Gives back the points of its front and rear bumpers."""
    h0, h1, h2, r = 0.1, 0.32, 0.52, 0.09
    x0, x1 = x - w / 2, x + w / 2
    c.path([(x0, h0), (x1, h0), (x1, h1), (x0, h1)], color="ink", width=style.VECTOR, closed=True, fill="muted!25")
    f = facing
    cab = [(x - 0.32 * f * w, h1), (x - 0.22 * f * w, h2), (x + 0.12 * f * w, h2), (x + 0.26 * f * w, h1)]
    c.path(cab, color="ink", width=style.VECTOR, closed=True, fill="muted!10")
    for s in (-0.3, 0.3):
        c.circle((x + s * w, r), r, color="ink", width=ph.PART, fill="white")
        c.point((x + s * w, r), r=1.2)
    if label:
        c.label((x, (h0 + h1) / 2), label, pos="center")
    yb = (h0 + h1) / 2
    return np.array([x + f * w / 2, yb]), np.array([x - f * w / 2, yb])


def table_legs(c, x0, x1, top, slab=0.05, inset=0.12, floor=(0.1, 0.5)):
    """A table top from x0 to x1 at the height `top` with two legs, and the floor from floor[0] before x0 to floor[1]
    past x1 (the table of _s14_13b.py with a floor of any length)."""
    c.path([(x0, top), (x1, top), (x1, top - slab), (x0, top - slab)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!25")
    for x in (x0 + inset, x1 - inset):
        c.path([(x - 0.025, top - slab), (x + 0.025, top - slab), (x + 0.025, 0.0), (x - 0.025, 0.0)],
               color="ink", width=style.CTRL, closed=True, fill="muted!15")
    ph.ground(c, x0 - floor[0], x1 + floor[1], 0.0)


if __name__ == "__main__":
    print(f"MISTAKE   Ff={MK_FF:.3f} wrong a={MK_AW:.3f} a={MK_A:.3f} t(5 m)={MK_T:.3f} no pull wrong={MK_A0W:.3f}")
    print(f"TWO HANG  a={TH_A:.4f} FT1={TH_T1:.3f} FT2={TH_T2:.3f} diff={TH_T2 - TH_T1:.3f} ma={TH_M * TH_A:.3f}")
    print(f"TRACTOR   FT2={TR_T2:.0f} FT1={TR_T1:.0f} R1={TR_R1:.2f} R2={TR_R2:.2f} FT2={TR_T2R:.2f} FT1={TR_T1R:.1f}"
          f" brake FT2={TR_T2B:.2f} FT1={TR_T1B:.1f}")
    print(f"BOXES     f1={BX_F1:.3f} f2={BX_F2:.2f} a={BX_A:.4f} P={BX_P:.2f} Fm2/M={BX_P0:.2f}"
          f" half smooth a={BX_AS:.4f} P={BX_PS:.2f}")
    print(f"TOW       a={TW_A:.2f} F={TW_F:.0f} t={TW_T:.3f} towed alone={TW_A2:.2f} brake={TW_BR:.0f}")
    print(f"ATWOOD    m2={AD_M2:.5f} FT={AD_T:.4f} t={AD_TF:.4f} big a={AD_ABIG:.4f} FT={AD_TBIG:.4f} 2m1g={2 * AD_M1 * G:.3f}")
    print(f"LIFT      a={LF_A:.4f} FT={LF_T:.1f} hold={LF_HOLD:.1f} empty a={LF_AE:.4f} FN={LF_FN:.2f} W={LF_WP:.1f}")
    print(f"BENCH     lim={BN_LIM:.4f} pieces={BN_N} rest={BN_REST:.2f} go={BN_GO:.2f} fs={BN_FS:.3f} a={BN_A:.4f}"
          f" FT={BN_T:.4f} W={BN_W:.4f} t={BN_TX:.4f} smooth a={BN_A0:.4f}")
    print(f"CREVASSE  a0={CV_A0:.4f} FT0={CV_T0:.2f} fsmax={CV_FS:.2f} WB={CV_WB:.2f} need={CV_NEED:.4f}"
          f" a={CV_A:.4f} FT={CV_T:.2f} y={CV_Y:.3f} axe={CV_AXE:.2f}")
    print(f"RAMP      Fpar={RP_FPAR:.3f} Fperp={RP_FPERP:.3f} fsmax={RP_FSMAX:.3f} fk={RP_FK:.3f} W2={RP_W2:.3f}"
          f" fs={RP_FSTAT:.3f} up a={RP_AUP:.4f} s={RP_SUP:.4f} down a={RP_ADN:.4f} s={RP_SDN:.4f}"
          f" band {RP_LO:.4f}..{RP_HI:.4f}")
    print(f"TWO SLOPE d1={TS_D1:.2f} d2={TS_D2:.2f} P1={TS_P1:.3f} P2={TS_P2:.3f} a={TS_A:.4f} FT={TS_T:.3f} L1/L2={TS_RATIO:.4f}")
    print(f"MS TRACK  a0={MT_A0:.4f} d2={MT_D2:.4f} d1={MT_D1:.4f} da0={MT_DA0:.4f} Ff={MT_FF:.5f} a={MT_A:.4f}"
          f" dF={MT_DF:.4f} da={MT_DA:.4f}")
    print(f"LAB Y     a0={LR_A0:.4f} true={LR_ATRUE:.4f} t={LR_T.tolist()} y={LR_Y.tolist()}")
    print(f"          t2={np.round(LR_T2, 2).tolist()} slope={LR_SLOPE:.4f} icpt={LR_ICPT * 1000:.2f} mm a={LR_A:.4f}"
          f" Ff={LR_FFM:.4f} dFf={LR_DFF:.4f}")
    print(f"LAB PLAN  gap={LP_GAP:.3f} da0={LP_DA0:.4f} dF(2 kg)={LP_DF1:.4f} dF(1 kg)={LP_DF2:.4f}")
    print(f"CLAIMS    FT={CL_T:.1f} W={CL_W:.1f} a={CL_AA:.4f} FT={CL_TA:.3f} fs={CL_FS:.4f}")
