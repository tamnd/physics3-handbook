"""S15, Chapter 9 (Torque and equilibrium), the end matter of the opening and sections 01 to 04: the numbers of the
problems and of the answers, checked, and the numbers that the exercise figures share. Run this file to print the
numbers. g is \\const{g} = 9.81 m/s^2. Each torque is about a named axis, counterclockwise positive seen from the
stated side.

The cases:

- exr:trq-door-push: two pushes at right angles on a door seen from above, 12 N at 0.70 m (opens it) and 30 N at
  0.25 m (closes it), the axis at the hinge;
- exr:trq-pedal: a crank 0.17 m long pushed straight down with 300 N, the crank 30 degrees above the level, seen
  from the right side of the bicycle;
- exr:trq-metre-stick (fig:trq-exr-metre-stick): a uniform metre stick of 120 g on a knife edge at the 50.0 cm
  mark, 200 g at the 30.0 cm mark, 100 g at the 60.0 cm mark, a second 100 g slid until the stick balances (three
  simulated readings);
- exr:trq-tools: the kinds of three tools, and a wheelbarrow, load 700 N 0.45 m behind the axle, handles 1.35 m;
- exr:trq-footbridge: a uniform footbridge 6.0 m long of 150 kg on supports at its ends, people of 80 kg at 1.5 m
  and 60 kg at 4.0 m from the left end;
- exr:trq-diving-board (fig:trq-exr-diving-board): a uniform board 3.0 m long of 30 kg, bolted at its back end A
  and resting on a support B 1.0 m from A, a diver of 60 kg at the front end;
- exr:trq-triceps: the forearm level, the hand pressing on a bathroom scale that reads 5.0 kg, 0.32 m from the
  elbow, the forearm and hand 1.5 kg at 0.15 m, the triceps pulling straight up 0.025 m behind the elbow;
- exr:trq-back (fig:trq-exr-back): the back level, the upper body 40 kg at 0.30 m and a box of 15 kg at 0.60 m from
  the base of the spine, the back muscles pulling 0.45 m from it along a line at 12 degrees to the back;
- the answers of the check blocks (chk:trq-ready, -turning-effect, -angle, -balance, -beams), again.
"""

import math

G = 9.81                                                                       # \const{g}


def sind(a):
    return math.sin(math.radians(a))


def cosd(a):
    return math.cos(math.radians(a))


def s(x, d):
    """x printed with d decimals."""
    return f"{x:.{d}f}"


# ------------------------------------------------------------------------------------------- exr:trq-door-push
DP_FA, DP_RA = 12.0, 0.70          # Ana, opens the door: counterclockwise seen from above, +
DP_FB, DP_RB = 30.0, 0.25          # Ben, closes it: clockwise, -
DP_TA, DP_TB = DP_FA * DP_RA, -DP_FB * DP_RB
DP_NET = DP_TA + DP_TB
DP_FB_HOLD = DP_TA / DP_RB         # Ben's least push at 0.25 m that holds the door
assert s(DP_TA, 1) == "8.4" and s(DP_TB, 1) == "-7.5" and s(DP_NET, 1) == "0.9"
assert s(DP_FB_HOLD, 1) == "33.6" and f"{DP_FB_HOLD:.2g}" == "34"
assert s(8.4 / 0.25, 1) == "33.6"
assert DP_FB > DP_FA and DP_NET > 0                                            # the weaker push wins

# ------------------------------------------------------------------------------------------- exr:trq-pedal
PD_R, PD_F, PD_A = 0.17, 300.0, 30.0       # crank m, push N, the crank above the level (forward), degrees
PD_THETA = 90.0 + PD_A                     # the angle between the crank (from the axis) and the push (down)
PD_ARM = PD_R * cosd(PD_A)                 # the level distance from the axis to the line of the push
PD_ACROSS = PD_F * sind(PD_THETA)
PD_TAU = PD_R * PD_F * sind(PD_THETA)      # size; seen from the right side with the front on the right: clockwise
PD_MAX = PD_R * PD_F
assert abs(sind(PD_THETA) - cosd(PD_A)) < 1e-12
assert s(PD_ARM, 3) == "0.147" and s(PD_ACROSS, 0) == "260" and s(PD_TAU, 1) == "44.2"
assert s(PD_F * PD_ARM, 1) == "44.2" and s(PD_ACROSS * PD_R, 1) == "44.2"
assert s(PD_MAX, 0) == "51" and s(PD_MAX / 2, 1) == "25.5"
assert s(PD_THETA, 0) == "120" and s(sind(PD_THETA), 3) == "0.866"
assert s(300 * 0.147, 1) == "44.1" and s(260 * 0.17, 1) == "44.2"              # from the printed, rounded numbers
PD_HALF = [a for a in range(-90, 91) if abs(cosd(a) - 0.5) < 1e-9]             # the crank above (+) or below (-)
assert PD_HALF == [-60, 60]
assert s(PD_TAU / PD_MAX * 100, 0) == "87"

# ------------------------------------------------------------------------------------------- exr:trq-metre-stick
MS_M = 0.120                                # the stick, kg, its centre at the 50.0 cm mark
MS_PIV = 50.0                               # the knife edge, cm mark
MS_A, MS_XA = 0.200, 30.0                   # kg, cm mark
MS_B, MS_XB = 0.100, 60.0
MS_C = 0.100                                # the mass that is slid
MS_READ = (79.6, 80.3, 80.1)                # simulated readings of the C mark, cm
MS_XC = MS_PIV + (MS_A * (MS_PIV - MS_XA) - MS_B * (MS_XB - MS_PIV)) / MS_C
MS_MEAN = sum(MS_READ) / len(MS_READ)
MS_HALF = (max(MS_READ) - min(MS_READ)) / 2
MS_FP = (MS_M + MS_A + MS_B + MS_C) * G     # the push of the knife edge, up
MS_TAU_A = MS_A * G * (MS_PIV - MS_XA) / 100                                   # counterclockwise
MS_TAU_B = -MS_B * G * (MS_XB - MS_PIV) / 100
MS_TAU_C = -MS_C * G * (MS_XC - MS_PIV) / 100
assert s(MS_XC, 1) == "80.0" and s(MS_MEAN, 1) == "80.0" and s(MS_HALF, 2) == "0.35"
assert abs(MS_MEAN - MS_XC) <= MS_HALF
assert s(MS_TAU_A, 3) == "0.392" and s(MS_TAU_B, 4) == "-0.0981" and s(MS_TAU_C, 3) == "-0.294"
assert abs(MS_TAU_A + MS_TAU_B + MS_TAU_C) < 1e-12
assert s(MS_FP, 2) == "5.10" and s(MS_M + MS_A + MS_B + MS_C, 3) == "0.520"
# about the 0 cm end: the push of the knife edge counterclockwise, the four weights clockwise
MS_END_CW = G * (MS_A * MS_XA + MS_B * MS_XB + MS_C * MS_XC + MS_M * 50.0) / 100
MS_END_CCW = MS_FP * MS_PIV / 100
assert abs(MS_END_CW - MS_END_CCW) < 1e-12
assert s(MS_END_CW, 2) == "2.55" and s(MS_END_CCW, 2) == "2.55"
assert s((MS_A * MS_XA + MS_B * MS_XB + MS_C * MS_XC + MS_M * 50.0) / 100, 3) == "0.260"
assert s(5.10 * 0.500, 2) == "2.55" and s(0.260 * G, 2) == "2.55"

# ------------------------------------------------------------------------------------------- exr:trq-tools
WB_W, WB_RL, WB_RE = 700.0, 0.45, 1.35      # the load, its distance behind the axle, the handles
WB_LIFT = WB_W * WB_RL / WB_RE
WB_WHEEL = WB_W - WB_LIFT
assert s(WB_W * WB_RL, 0) == "315" and s(WB_LIFT, 0) == "233" and s(WB_WHEEL, 0) == "467"
assert s(WB_RE / WB_RL, 1) == "3.0"

# ------------------------------------------------------------------------------------------- exr:trq-footbridge
FB_L, FB_M = 6.0, 150.0
FB_P, FB_XP = 80.0, 1.5
FB_Q, FB_XQ = 60.0, 4.0
FB_SUM = FB_M * FB_L / 2 + FB_P * FB_XP + FB_Q * FB_XQ                         # kg m about the left end
FB_FR = FB_SUM * G / FB_L
FB_TOT = (FB_M + FB_P + FB_Q) * G
FB_FL = FB_TOT - FB_FR
FB_FL_CHECK = (FB_M * FB_L / 2 + FB_P * (FB_L - FB_XP) + FB_Q * (FB_L - FB_XQ)) * G / FB_L
assert s(FB_SUM, 0) == "810" and s(FB_FR, 0) == "1324" and s(FB_TOT, 0) == "2845" and s(FB_FL, 0) == "1521"
assert abs(FB_FL - FB_FL_CHECK) < 1e-9
assert s(FB_M * G, 0) == "1472" and s(FB_P * G, 0) == "785" and s(FB_Q * G, 0) == "589"
assert s(FB_SUM * G, 0) == "7946" and s(7946 / 6.0, 0) == "1324" and s(2845 - 1324, 0) == "1521"
assert f"{FB_FR:.3g}" == "1.32e+03" and f"{FB_FL:.3g}" == "1.52e+03"
assert s((FB_M * 3.0 + FB_P * 4.5 + FB_Q * 2.0) * G, 0) == "9123" and s(9123 / 6.0, 0) == "1520"
# Q moves so that the two supports push equally: the centre of gravity of all the loads at the middle
FB_XQ_EQ = FB_L / 2 + FB_P * (FB_L / 2 - FB_XP) / FB_Q
FB_FR_EQ = (FB_M * FB_L / 2 + FB_P * FB_XP + FB_Q * FB_XQ_EQ) * G / FB_L
assert s(FB_XQ_EQ, 1) == "5.0" and abs(FB_FR_EQ - FB_TOT / 2) < 1e-9 and FB_XQ_EQ <= FB_L
assert s(FB_TOT / 2, 0) == "1422"

# ------------------------------------------------------------------------------------------- exr:trq-diving-board
DB_L, DB_M, DB_AB, DB_MD = 3.0, 30.0, 1.0, 60.0     # the board m, kg; A to B, m; the diver at the front end, kg
DB_FB = (DB_MD * DB_L + DB_M * DB_L / 2) * G / DB_AB                           # up, axis at A
DB_FA = (DB_M + DB_MD) * G - DB_FB                                            # up is +; negative: the bolt pulls down
DB_FA_CHECK = (DB_MD * (DB_L - DB_AB) + DB_M * (DB_L / 2 - DB_AB)) * G / DB_AB  # down, axis at B
assert s(DB_FB, 0) == "2207" and s(DB_FA, 0) == "-1324" and abs(-DB_FA - DB_FA_CHECK) < 1e-9
assert s(DB_MD * G, 0) == "589" and s(DB_M * G, 0) == "294"
assert s(DB_MD * G * DB_L, 0) == "1766" and s(DB_M * G * DB_L / 2, 0) == "441"
assert s(1766 + 441, 0) == "2207" and s(589 + 294 - 2207, 0) == "-1324"
assert s(589 * 2.0 + 294 * 0.5, 0) == "1325"                                  # from the printed weights (rounded)
assert f"{DB_FB:.3g}" == "2.21e+03" and f"{-DB_FA:.3g}" == "1.32e+03"
assert s(DB_FB / (DB_MD * G), 2) == "3.75"
# where the diver stands when the bolt carries no force: no net torque about B from the board and the diver
DB_X0 = DB_AB - DB_M * (DB_L / 2 - DB_AB) / DB_MD                              # from A
assert s(DB_X0, 2) == "0.75" and 0 < DB_X0 < DB_AB
assert s(DB_M * (DB_L / 2 - DB_AB), 0) == "15" and s(15 / 60, 2) == "0.25"
DB_FB0 = (DB_M + DB_MD) * G
assert s(DB_FB0, 0) == "883"

# ------------------------------------------------------------------------------------------- exr:trq-triceps
TR_SCALE, TR_R = 5.0, 0.32                  # the scale reading, kg; the hand from the elbow, m
TR_MA, TR_RA, TR_RT = 1.5, 0.15, 0.025
TR_FS = TR_SCALE * G                        # the push of the scale up on the hand
TR_FT = (TR_FS * TR_R - TR_MA * G * TR_RA) / TR_RT
TR_FE = TR_FT + TR_FS - TR_MA * G           # the elbow pushes down on the forearm
assert s(TR_FS, 1) == "49.1" and s(TR_FS * TR_R, 1) == "15.7" and s(TR_MA * G * TR_RA, 2) == "2.21"
assert s(TR_MA * G, 1) == "14.7"
assert s(TR_FT, 0) == "540" and s(TR_FE, 0) == "574"
assert f"{TR_FE:.2g}" == "5.7e+02"
assert s((15.7 - 2.21) / 0.025, 0) == "540"
assert s(540 + 49.1 - 14.7, 0) == "574"
assert s(TR_FT / TR_FS, 0) == "11"

# ------------------------------------------------------------------------------------------- exr:trq-back
BK_MU, BK_RU = 40.0, 0.30                   # the upper body, kg, its centre of gravity from the axis, m
BK_MB, BK_RB = 15.0, 0.60                   # the box
BK_RM, BK_ANG = 0.45, 12.0                  # the muscles: where they pull, and the angle of their line to the back
BK_ARM = BK_RM * sind(BK_ANG)
BK_TAU = (BK_MU * BK_RU + BK_MB * BK_RB) * G
BK_FM = BK_TAU / BK_ARM
BK_W = (BK_MU + BK_MB) * G
BK_JX = BK_FM * cosd(BK_ANG)                # the push of the axis on the back, along the back, away from the hips
BK_JY = BK_W - BK_FM * sind(BK_ANG)         # and up
BK_J = math.hypot(BK_JX, BK_JY)
assert s(BK_ARM, 4) == "0.0936" and s(BK_TAU, 0) == "206" and s(BK_MU * BK_RU + BK_MB * BK_RB, 0) == "21"
assert s(BK_FM, 0) == "2202" and f"{BK_FM:.2g}" == "2.2e+03"
assert s(BK_W, 0) == "540" and s(BK_FM / BK_W, 1) == "4.1"
assert s(BK_FM * sind(BK_ANG), 0) == "458" and s(BK_JX, 0) == "2154" and s(BK_JY, 0) == "82"
assert s(BK_J, 0) == "2155" and f"{BK_J:.2g}" == "2.2e+03"
assert s(206 / 0.0936, 0) == "2201"
assert s(BK_ANG + 180 - 2 * BK_ANG + BK_ANG, 0) == "180" and s(sind(168), 4) == s(sind(12), 4)
assert s(BK_J / (70 * G), 1) == "3.1"
# the box held closer, 0.30 m from the axis
BK_FM_CLOSE = (BK_MU * BK_RU + BK_MB * 0.30) * G / BK_ARM
assert s(BK_FM_CLOSE, 0) == "1730" and f"{BK_FM_CLOSE:.2g}" == "1.7e+03"
assert s(BK_MU * BK_RU + BK_MB * 0.30, 1) == "16.5"

# ------------------------------------------------------------------------------------------- check answers (W1, W2)
CHK = {}
CHK["ready 1"] = 70 * G                                                        # 687 N
CHK["ready 4"] = 0.50 * sind(30)                                               # 0.25 m
CHK["turning 1"] = 30 * 0.20                                                   # 6.0 N m
CHK["turning 3"] = 12 / 0.30                                                   # 40 N
CHK["turning 4"] = -8.0 * 0.50                                                 # -4.0 N m
CHK["angle 1"] = 0.40 * 50 * sind(30)                                          # 10 N m
CHK["angle 2"] = 0.40 * sind(30)                                               # 0.20 m
CHK["angle 4"] = (sind(30), sind(150))
CHK["angle 5"] = 0.75 * 20 * sind(60)                                          # 13 N m
CHK["balance 1"] = 3.0 * 0.20
CHK["balance 2"] = 30 * 2.0 / 40
CHK["balance 5"] = 600 * 0.10 / 1.5
CHK["beams 1"] = 600 / 2
CHK["beams 2"] = (600 * 1.0 / 3.0, 600 - 600 * 1.0 / 3.0)
CHK["beams 3"] = 40 * 0.15 / 0.20
CHK["beams 4"] = 0.35 / 0.040
CHK["beams 5"] = 2.0 * G * 0.30 / 0.040
assert s(CHK["ready 1"], 1) == "686.7" and s(CHK["ready 4"], 2) == "0.25"
assert s(CHK["turning 1"], 1) == "6.0" and s(CHK["turning 3"], 0) == "40" and s(CHK["turning 4"], 1) == "-4.0"
assert s(CHK["angle 1"], 1) == "10.0" and s(CHK["angle 2"], 2) == "0.20"
assert abs(CHK["angle 4"][0] - CHK["angle 4"][1]) < 1e-12 and s(CHK["angle 5"], 2) == "12.99"
assert s(CHK["balance 1"], 2) == "0.60" and s(CHK["balance 2"], 1) == "1.5" and s(CHK["balance 5"], 0) == "40"
assert s(CHK["beams 1"], 0) == "300" and s(CHK["beams 2"][0], 0) == "200" and s(CHK["beams 2"][1], 0) == "400"
assert s(CHK["beams 3"], 0) == "30" and s(CHK["beams 4"], 2) == "8.75" and s(CHK["beams 5"], 0) == "147"
assert s(2.0 * G, 2) == "19.62" and s(19.62 * 0.30, 3) == "5.886" and s(5.886 / 0.040, 0) == "147"

if __name__ == "__main__":
    print(f"door: {DP_TA:+.2f} {DP_TB:+.2f} net {DP_NET:+.2f} N m; hold {DP_FB_HOLD:.2f} N")
    print(f"pedal: arm {PD_ARM:.4f} m, across {PD_ACROSS:.2f} N, tau {PD_TAU:.3f} N m (max {PD_MAX:.1f}), "
          f"half at {PD_HALF} deg")
    print(f"metre stick: C at {MS_XC:.2f} cm, readings {MS_MEAN:.2f} +- {MS_HALF:.2f} cm, knife {MS_FP:.4f} N, "
          f"about the end {MS_END_CW:.4f} = {MS_END_CCW:.4f} N m")
    print(f"wheelbarrow: lift {WB_LIFT:.2f} N, wheel {WB_WHEEL:.2f} N")
    print(f"footbridge: F_R {FB_FR:.2f} N, F_L {FB_FL:.2f} N (check {FB_FL_CHECK:.2f}), total {FB_TOT:.2f}; "
          f"Q for equal pushes at {FB_XQ_EQ:.2f} m")
    print(f"diving board: F_B {DB_FB:.2f} N up, F_A {DB_FA:.2f} N (check {DB_FA_CHECK:.2f} down); "
          f"no bolt force with the diver {DB_X0:.3f} m from A")
    print(f"triceps: scale {TR_FS:.3f} N, F_T {TR_FT:.2f} N, elbow {TR_FE:.2f} N down")
    print(f"back: arm {BK_ARM:.5f} m, torque {BK_TAU:.2f} N m, F_M {BK_FM:.1f} N ({BK_FM / BK_W:.2f} x {BK_W:.1f} N), "
          f"joint {BK_JX:.1f}, {BK_JY:.1f} -> {BK_J:.1f} N; box close {BK_FM_CLOSE:.1f} N")
    print("checks:", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in CHK.items()})
