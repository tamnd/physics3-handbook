"""S15, Chapter 11 (Moment of inertia), end matter: the numbers of the summary, the problems and the solutions,
checked, and the data of the two problem figures. Run this file to print the numbers.

g = 9.81 m/s^2; angles of turn in radians; the slope of a board in degrees. Every printed string is asserted, and
each one comes from unrounded values.

- the answers of the five check boxes (chk:moi-ready, chk:moi-mass-and-place, chk:moi-shapes, chk:moi-second-law,
  chk:moi-rolling), computed again here and compared with CHK_* of _s15_11a.py and _s15_11b.py;
- exr:moi-three-masses (fig:moi-exr-three-masses): 0.30 kg at A, 0.60 kg at B, 0.40 m from A, and 0.20 kg at C,
  0.80 m from A, on a light rod, about axes through A and through B (TM_*);
- exr:moi-sliding-weights: two weights of 0.40 kg on a light bar, 0.10 m and then 0.50 m from the axis, with a
  torque of 0.20 N m (SW_*);
- exr:moi-table-bodies: a potter's wheel (solid disc, 8.0 kg, 0.25 m), a football (thin hollow sphere, 0.43 kg,
  0.11 m) and a metre stick (thin rod, 0.15 kg, 1.00 m) (TB_*);
- exr:moi-bicycle-wheel: a rim and tyre of 1.2 kg at about 0.33 m as a ring; 36 spokes of 7.0 g and 0.30 m as rods
  about one end (BW_*);
- exr:moi-roundabout: a roundabout as a solid disc of 200 kg and radius 1.5 m, pushed at its rim with 60 N (RB_*);
- exr:moi-wheel-data (fig:moi-exr-wheel-data): simulated readings of a for three hanging masses on a wheel of
  radius 0.050 m; made from I = 2.5e-3 kg m^2 with small errors added (WD_*);
- exr:moi-bowling-ball: a solid ball of 7.0 kg and radius 0.11 m rolls down 0.60 m of height (BB_*);
- exr:moi-pipe-race: a solid cylinder and a thin-walled pipe on a board 2.0 m long at 8.0 degrees (PR_*).
"""

import math

from _s15_11a import CHK_PLACE, CHK_READY, CHK_SHAPES, RATIO, ROD_END, ROD_MID, i_point, i_sum
from _s15_11b import CHK_RO, CHK_SL, G, rot_share, roll_speed, sind, slope_acc

assert G == 9.81


def s(x, fmt):
    return format(x, fmt)


# ------------------------------------------------------------------------------------------- check boxes
# chk:moi-ready
assert s(12 * 0.25, ".1f") == "3.0" == CHK_READY[1]
assert (s(4.0 * 0.30, ".1f"), s(2.0 * 0.30, ".2f")) == ("1.2", "0.60")
assert (s(0.50 * G * 0.80, ".2f"), s(math.sqrt(2 * G * 0.80), ".2f")) == ("3.92", "3.96")
assert s(6.0 / 2.0, ".1f") == "3.0"
assert (s(math.sqrt(0.36), ".2f"), s(math.sqrt(12 / 3), ".1f")) == ("0.60", "2.0")
# chk:moi-mass-and-place
DBM, DBE = i_sum([(1.0, 0.30), (1.0, 0.30)]), i_sum([(1.0, 0.0), (1.0, 0.60)])
assert s(i_point(0.20, 0.50), ".3f") == "0.050" == CHK_PLACE[1]
assert s(i_point(0.20, 1.0) / i_point(0.20, 0.50), ".0f") == "4" and s(i_point(0.20, 1.0), ".2f") == "0.20"
assert s(2.0 * 0.10**2, ".3f") == "0.020" and s(1.0 * 0.20**2, ".3f") == "0.040"
assert s(i_sum([(2.0, 0.10), (1.0, 0.20), (0.50, 0.0)]), ".3f") == "0.060" == CHK_PLACE[3]
assert (s(DBM, ".2f"), s(DBE, ".2f")) == ("0.18", "0.36")
assert (s(0.090 / DBM, ".2f"), s(0.090 / DBE, ".2f")) == ("0.50", "0.25") == (CHK_PLACE["4mid"], CHK_PLACE["4end"])
# chk:moi-shapes
assert s(0.5 * 4.0 * 0.20**2, ".3f") == "0.080" == CHK_SHAPES[1]
assert s(0.4 * 6.0 * 0.11**2, ".5f") == "0.02904" and s(0.4 * 6.0 * 0.11**2, ".3f") == "0.029"
assert (s(ROD_MID * 0.50 * 1.2**2, ".3f"), s(ROD_END * 0.50 * 1.2**2, ".2f")) == ("0.060", "0.24")
assert s(ROD_END / ROD_MID, ".0f") == "4"
assert sorted(RATIO, key=RATIO.get, reverse=True) == ["ring", "hollow sphere", "disc", "sphere"]
assert s((2 * 1.0)**2 / 1.0**2, ".0f") == "4"
# chk:moi-second-law
assert s(0.60 / 0.040, ".0f") == "15" and s(0.60 / 0.080, ".1f") == "7.5"
assert (s(0.5 * 2.0 * 0.10**2, ".3f"), s(-0.050 / (0.5 * 2.0 * 0.10**2), ".1f")) == ("0.010", "-5.0")
CHK5_A = 0.20 * G / (0.20 + 1.0 * 0.10**2 / 0.10**2)
assert s(CHK5_A, ".2f") == "1.64" and CHK5_A < 0.20 * G / (0.20 + 0.5) and s(0.20 * G / 0.70, ".2f") == "2.80"
assert CHK_SL == {1: "15", 2: "7.5", 3: ("0.010", "5.0"), 5: ("0.010", "1.64")}
# chk:moi-rolling
assert (s(6.0 / 0.30, ".0f"), s(2 * 6.0, ".0f")) == ("20", "12")
assert s(0.5 * 0.020 * 10**2, ".1f") == "1.0"
assert s(roll_speed(0.50, 2 / 3), ".2f") == "2.43" and s(math.sqrt(2 * G * 0.50 / (1 + 2 / 3)), ".2f") == "2.43"
assert slope_acc(10, 0.4) > slope_acc(10, 0.5)
assert s(rot_share(1.0), ".1f") == "0.5"
assert CHK_RO == {1: ("20", "12"), 2: "1.0", 3: "2.43", 5: "0.5"}

# ------------------------------------------------------------------------------------------- 01: three masses
TM_M = (0.30, 0.60, 0.20)            # kg, at A, B and C
TM_X = (0.0, 0.40, 0.80)             # m from A
TM_IA = i_sum([(m, abs(x - TM_X[0])) for m, x in zip(TM_M, TM_X)])
TM_IB = i_sum([(m, abs(x - TM_X[1])) for m, x in zip(TM_M, TM_X)])
TM_PARTS_A = [m * (x - TM_X[0])**2 for m, x in zip(TM_M, TM_X)]
TM_PARTS_B = [m * (x - TM_X[1])**2 for m, x in zip(TM_M, TM_X)]
assert [s(p, ".3f") for p in TM_PARTS_A] == ["0.000", "0.096", "0.128"]
assert [s(p, ".3f") for p in TM_PARTS_B] == ["0.048", "0.000", "0.032"]
assert (s(TM_IA, ".3f"), s(TM_IB, ".3f"), s(TM_IA / TM_IB, ".1f")) == ("0.224", "0.080", "2.8")

# ------------------------------------------------------------------------------------------- 01: sliding weights
SW_M, SW_R1, SW_R2, SW_TAU = 0.40, 0.10, 0.50, 0.20
SW_I1 = i_sum([(SW_M, SW_R1), (SW_M, SW_R1)])
SW_I2 = i_sum([(SW_M, SW_R2), (SW_M, SW_R2)])
SW_A1, SW_A2 = SW_TAU / SW_I1, SW_TAU / SW_I2
assert (s(SW_I1, ".4f"), s(SW_I2, ".2f"), s(SW_I2 / SW_I1, ".0f")) == ("0.0080", "0.20", "25")
assert (s(SW_A1, ".0f"), s(SW_A2, ".1f"), s((SW_R2 / SW_R1)**2, ".0f")) == ("25", "1.0", "25")

# ------------------------------------------------------------------------------------------- 02: table bodies
TB_DISC = RATIO["disc"] * 8.0 * 0.25**2
TB_BALL = RATIO["hollow sphere"] * 0.43 * 0.11**2
TB_STICK = ROD_MID * 0.15 * 1.00**2
assert (s(TB_DISC, ".2f"), s(TB_BALL, ".4f"), s(TB_STICK, ".4f")) == ("0.25", "0.0035", "0.0125")
assert s(TB_BALL, ".5f") == "0.00347"
TB_STICK_END = ROD_END * 0.15 * 1.00**2
assert s(TB_STICK_END, ".3f") == "0.050" and s(TB_STICK_END / TB_STICK, ".0f") == "4"

# ------------------------------------------------------------------------------------------- 02: bicycle wheel
BW_M, BW_R = 1.2, 0.33               # kg, m: the rim and the tyre as one ring
BW_N, BW_MS, BW_LS = 36, 0.0070, 0.30  # the spokes
BW_RING = i_point(BW_M, BW_R)
BW_SPOKES = BW_N * ROD_END * BW_MS * BW_LS**2
assert (s(BW_RING, ".4f"), s(BW_RING, ".2f")) == ("0.1307", "0.13")
assert (s(BW_N * BW_MS, ".3f"), s(BW_SPOKES, ".4f")) == ("0.252", "0.0076")
assert s(100 * BW_SPOKES / BW_RING, ".0f") == "6"
assert s(BW_RING + BW_SPOKES, ".2f") == "0.14" and s(BW_N * BW_MS / BW_M, ".2f") == "0.21"   # about a fifth

# ------------------------------------------------------------------------------------------- 03: roundabout
RB_M, RB_R, RB_F = 200.0, 1.5, 60.0
RB_I = RATIO["disc"] * RB_M * RB_R**2
RB_TAU = RB_F * RB_R
RB_A = RB_TAU / RB_I
RB_T = math.sqrt(2 * (2 * math.pi) / RB_A)        # one turn from rest: 2 pi = alpha t^2 / 2
RB_W = RB_A * RB_T
RB_V = RB_W * RB_R
assert (s(RB_I, ".0f"), s(RB_TAU, ".0f"), s(RB_A, ".2f")) == ("225", "90", "0.40")
assert (s(4 * math.pi, ".1f"), s(RB_T, ".2f"), s(RB_T, ".1f")) == ("12.6", "5.60", "5.6")
assert (s(RB_W, ".2f"), s(RB_V, ".1f")) == ("2.24", "3.4")
assert s(math.sqrt(2 * RB_A * 2 * math.pi), ".2f") == "2.24"        # omega^2 = 2 alpha theta, a check
assert s(2 * RB_A * 2 * math.pi, ".2f") == "5.03" and s(12.6 / 0.40, ".1f") == "31.5"

# ------------------------------------------------------------------------------------------- 03: wheel data
WD_R = 0.050                          # m
WD_I_TRUE = 2.5e-3                    # kg m^2, used to make the simulated readings
WD_M = (0.10, 0.20, 0.30)             # kg
WD_A = (0.88, 1.65, 2.25)             # m/s^2, the readings
WD_MODEL = tuple(m * G / (m + WD_I_TRUE / WD_R**2) for m in WD_M)
assert [s(a, ".3f") for a in WD_MODEL] == ["0.892", "1.635", "2.264"]
assert all(abs(a - b) < 0.02 for a, b in zip(WD_A, WD_MODEL))
WD_GA = tuple(G / a for a in WD_A)
WD_IS = tuple(m * WD_R**2 * (G / a - 1) for m, a in zip(WD_M, WD_A))
WD_IR2 = tuple(m * (G / a - 1) for m, a in zip(WD_M, WD_A))   # I/R^2, kg
assert [s(x, ".2f") for x in WD_GA] == ["11.15", "5.95", "4.36"] and s(WD_GA[0] - 1, ".2f") == "10.15"
assert [s(x, ".2f") for x in WD_IR2] == ["1.01", "0.99", "1.01"]
assert [s(x * 1e3, ".2f") for x in WD_IS] == ["2.54", "2.47", "2.52"]
WD_I = sum(WD_IS) / 3
WD_IR2_MEAN = WD_I / WD_R**2
assert (s(WD_I * 1e3, ".2f"), s(WD_I * 1e3, ".1f"), s(WD_IR2_MEAN, ".2f")) == ("2.51", "2.5", "1.00")
WD_PRED = 0.40 * G / (0.40 + WD_IR2_MEAN)
assert s(WD_PRED, ".2f") == "2.79" and s(WD_PRED, ".1f") == "2.8"
assert s(100 * (max(WD_IS) - min(WD_IS)) / WD_I, ".0f") == "3"                # the spread of the three values
WD_LIGHT = tuple(G for _ in WD_M)                                 # a light wheel: a = g for every m
assert s(WD_A[2] / WD_A[0], ".1f") == "2.6"                       # three times the mass, 2.6 times the a

# ------------------------------------------------------------------------------------------- 04: bowling ball
BB_M, BB_R, BB_H, BB_K = 7.0, 0.11, 0.60, RATIO["sphere"]
BB_V = roll_speed(BB_H, BB_K)
BB_W = BB_V / BB_R
BB_E = BB_M * G * BB_H
BB_KT = 0.5 * BB_M * BB_V**2
BB_KR = 0.5 * (BB_K * BB_M * BB_R**2) * BB_W**2
assert (s(BB_V, ".2f"), s(BB_W, ".1f")) == ("2.90", "26.4")
assert (s(BB_E, ".1f"), s(BB_KT, ".1f"), s(BB_KR, ".1f")) == ("41.2", "29.4", "11.8")
assert abs(BB_KT + BB_KR - BB_E) < 1e-9
assert s(BB_K * BB_M * BB_R**2, ".4f") == "0.0339" and s(0.5 * 7.0 * 2.90**2, ".1f") == "29.4"
assert s(0.5 * 0.0339 * 26.4**2, ".1f") == "11.8"                   # from the rounded values, as printed
assert s(BB_KR / BB_E, ".3f") == "0.286" and s(2 / 7, ".3f") == "0.286"
BB_SHARE = {"ball": rot_share(0.4), "disc": rot_share(0.5), "ring": rot_share(1.0)}
assert [s(x, ".3f") for x in BB_SHARE.values()] == ["0.286", "0.333", "0.500"]
assert s(math.sqrt(2 * G * BB_H), ".2f") == "3.43"                 # a block with no friction, for the check

# ------------------------------------------------------------------------------------------- 04: pipe race
PR_L, PR_TH = 2.0, 8.0
PR_GS = G * sind(PR_TH)
PR_A_CYL, PR_A_PIPE = slope_acc(PR_TH, 0.5), slope_acc(PR_TH, 1.0)
PR_T_CYL, PR_T_PIPE = math.sqrt(2 * PR_L / PR_A_CYL), math.sqrt(2 * PR_L / PR_A_PIPE)
PR_D = 0.5 * PR_A_PIPE * PR_T_CYL**2
assert (s(sind(PR_TH), ".4f"), s(PR_GS, ".3f")) == ("0.1392", "1.365")
assert (s(PR_A_CYL, ".3f"), s(PR_A_PIPE, ".3f")) == ("0.910", "0.683")
assert (s(PR_T_CYL, ".2f"), s(PR_T_PIPE, ".2f"), s(PR_T_PIPE - PR_T_CYL, ".2f")) == ("2.10", "2.42", "0.32")
assert s(PR_A_PIPE / PR_A_CYL, ".2f") == "0.75" and s(PR_L - PR_D, ".2f") == "0.50"
assert s(PR_D, ".2f") == "1.50" and s(PR_L * PR_A_PIPE / PR_A_CYL, ".2f") == "1.50"
assert s(PR_T_PIPE / PR_T_CYL, ".3f") == s(math.sqrt(2 / 1.5), ".3f") == "1.155"
assert all(slope_acc(PR_TH, k) <= PR_GS for k in (0.0, 0.04, 0.4, 0.5, 2 / 3, 1.0))

if __name__ == "__main__":
    print("chk: all five boxes agree with _s15_11a and _s15_11b")
    print("three masses: I_A", s(TM_IA, ".3f"), "I_B", s(TM_IB, ".3f"), "ratio", s(TM_IA / TM_IB, ".1f"))
    print("sliding weights: I", s(SW_I1, ".4f"), s(SW_I2, ".2f"), "alpha", s(SW_A1, ".0f"), s(SW_A2, ".1f"))
    print("table bodies:", s(TB_DISC, ".2f"), s(TB_BALL, ".4f"), s(TB_STICK, ".4f"))
    print("bicycle wheel: ring", s(BW_RING, ".2f"), "spokes", s(BW_SPOKES, ".4f"),
          s(100 * BW_SPOKES / BW_RING, ".0f") + " %")
    print("roundabout: I", s(RB_I, ".0f"), "alpha", s(RB_A, ".2f"), "t", s(RB_T, ".1f"), "omega", s(RB_W, ".2f"),
          "v", s(RB_V, ".1f"))
    print("wheel data: I (1e-3)", [s(x * 1e3, ".2f") for x in WD_IS], "mean", s(WD_I * 1e3, ".2f"),
          "a(0.40)", s(WD_PRED, ".2f"))
    print("bowling ball: v", s(BB_V, ".2f"), "omega", s(BB_W, ".1f"), "K", s(BB_E, ".1f"), s(BB_KT, ".1f"),
          s(BB_KR, ".1f"), "shares", [s(x, ".3f") for x in BB_SHARE.values()])
    print("pipe race: a", s(PR_A_CYL, ".3f"), s(PR_A_PIPE, ".3f"), "t", s(PR_T_CYL, ".2f"), s(PR_T_PIPE, ".2f"),
          "pipe at", s(PR_D, ".2f"), "m")
