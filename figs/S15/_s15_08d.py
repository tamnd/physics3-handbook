"""S15, Chapter 8 (Centre of mass), the end matter: the numbers of the new problems and of the answers, checked, and
the shapes that the exercise figures share. Run this file to print the numbers.

The cases (an origin and a positive direction are chosen in each):

- exr:cmo-roundabout (fig:cmo-exr-roundabout): a uniform round platform of 80 kg and radius 1.5 m with three
  children on its rim, seen from above, the origin at the middle;
- exr:cmo-rope-pull: skaters of 60 kg and 40 kg, 10.0 m apart on smooth ice, pull themselves together on a light
  rope; then a steady push of 10 N from the wind on the pair for the 8.0 s that they take;
- exr:cmo-arms: a jumper of 60 kg swings her arms (each a round 5 percent of her mass, its centre 0.30 m from the
  shoulder) between straight up and straight down;
- exr:cmo-cut-corner (fig:cmo-exr-corner): a uniform card 30 cm by 20 cm with a square of side s cut from one
  corner, the origin at the opposite corner;
- exr:cmo-plumb-data: simulated crossing points of the plumb lines on the card T of exr:cmo-t-shape;
- exr:cmo-hammer (fig:cmo-exr-hammer): a hammer, a uniform handle of 0.25 kg and 30 cm and a head of 0.45 kg at its
  end, the origin at the free end of the handle;
- exr:cmo-diver: a diver who leaves a 10 m platform, without air;
- the problems that were there before (dumbbell, Sun and Jupiter, card T, boat, shell, bookcase, high jump), again.
"""

import math

G = 9.81


def cm(masses, positions):
    """The weighted mean of the positions, with the masses as weights (eq:cmo-line)."""
    return sum(m * x for m, x in zip(masses, positions)) / sum(masses)


def f1(x):
    return f"{x:.1f}"


def f2(x):
    return f"{x:.2f}"


# ------------------------------------------------------------------------------- exr:cmo-roundabout (01)
RB_M0, RB_R = 80.0, 1.5                            # the platform: mass in kg, radius in m, its centre at O
RB_KIDS = ((30.0, (1.5, 0.0)), (40.0, (0.0, 1.5)), (50.0, (-1.5, 0.0)))   # A, B, C on the rim
_ms = [RB_M0] + [k[0] for k in RB_KIDS]
_xs = [0.0] + [k[1][0] for k in RB_KIDS]
_ys = [0.0] + [k[1][1] for k in RB_KIDS]
RB_M = sum(_ms)
RB_X, RB_Y = cm(_ms, _xs), cm(_ms, _ys)
RB_D = math.hypot(RB_X, RB_Y)
assert RB_M == 200.0
assert f2(sum(m * x for m, x in zip(_ms, _xs))) == "-30.00" and f2(sum(m * y for m, y in zip(_ms, _ys))) == "60.00"
assert f2(RB_X) == "-0.15" and f2(RB_Y) == "0.30" and f2(RB_D) == "0.34"
# (c) a fourth child of 45 kg on the rim brings the centre back to O: 45 kg times her position = (30, -60) kg m
RB_M4 = 45.0
RB_X4, RB_Y4 = -RB_M * RB_X / RB_M4, -RB_M * RB_Y / RB_M4
RB_R4 = math.hypot(RB_X4, RB_Y4)
RB_ANG4 = math.degrees(math.atan2(-RB_Y4, RB_X4))  # the angle below the +x axis
assert f2(RB_X4) == "0.67" and f2(RB_Y4) == "-1.33" and f2(RB_R4) == "1.49" and f"{RB_ANG4:.0f}" == "63"
assert abs(RB_R4 - RB_R) < 0.01                    # 1 cm inside the rim: she can sit there
assert abs(cm(_ms + [RB_M4], _xs + [RB_X4])) < 1e-12 and abs(cm(_ms + [RB_M4], _ys + [RB_Y4])) < 1e-12

# ------------------------------------------------------------------------------- exr:cmo-rope-pull (02)
RP_M1, RP_M2, RP_D = 60.0, 40.0, 10.0              # P at x = 0, Q at x = 10.0 m, positive from P toward Q
RP_X = cm((RP_M1, RP_M2), (0.0, RP_D))
assert f1(RP_X) == "4.0" and f1(RP_D - RP_X) == "6.0"
assert abs(RP_M1 * RP_X - RP_M2 * (RP_D - RP_X)) < 1e-12   # the inverse ratio: 240 kg m each
RP_F, RP_T = 10.0, 8.0                              # the push of the wind on the pair, toward Q; the time to meet
RP_A = RP_F / (RP_M1 + RP_M2)                      # eq:cmo-motion
RP_S = 0.5 * RP_A * RP_T ** 2                      # from rest
assert f2(RP_A) == "0.10" and f1(RP_S) == "3.2" and f1(RP_X + RP_S) == "7.2"

# ------------------------------------------------------------------------------- exr:cmo-arms (03)
AR_M, AR_SHARE, AR_L = 60.0, 0.05, 0.30            # the jumper, each arm a share of her mass, its centre from the shoulder
AR_MA = 2 * AR_SHARE * AR_M                        # both arms
AR_MOVE = 2 * AR_L                                 # down to up: the centre of each arm rises 0.60 m
assert f1(AR_MA) == "6.0" and f2(AR_MOVE) == "0.60"
AR_UP = AR_MA * AR_MOVE / AR_M                     # (a) feet fixed: the rise of the centre of mass
assert f"{AR_UP:.3f}" == "0.060" and f1(AR_MA * AR_MOVE) == "3.6"
# (b) in the air the centre of mass is fixed; the rest moves by d, the arms by d - 0.60 m
AR_D = AR_MA * AR_MOVE / AR_M
assert abs((AR_M - AR_MA) * AR_D + AR_MA * (AR_D - AR_MOVE)) < 1e-12 and f"{AR_D:.3f}" == "0.060"
assert f1(AR_M - AR_MA) == "54.0"

# ------------------------------------------------------------------------------- exr:cmo-cut-corner (04)
CC_A, CC_B = 30.0, 20.0                            # the card, cm; origin at the lower left corner, the cut at the upper right


def cut_corner(s):
    """The centre of mass of the card with a square of side s cut from the upper right corner (a missing area)."""
    a0, x0, y0 = CC_A * CC_B, CC_A / 2, CC_B / 2
    a1, x1, y1 = s * s, CC_A - s / 2, CC_B - s / 2
    return (a0 * x0 - a1 * x1) / (a0 - a1), (a0 * y0 - a1 * y1) / (a0 - a1)


def cut_shift(s):
    """The shift of the centre from the middle of the whole card, by the formula of part (a)."""
    k = s * s / (CC_A * CC_B - s * s)
    return -k * (CC_A / 2 - s / 2), -k * (CC_B / 2 - s / 2)


CC_S = 10.0
CC_X, CC_Y = cut_corner(CC_S)
assert f1(CC_X) == "13.0" and f1(CC_Y) == "9.0"
assert CC_A * CC_B == 600.0 and CC_A * CC_B - CC_S ** 2 == 500.0
assert 600.0 * 15.0 - 100.0 * 25.0 == 6500.0 and 600.0 * 10.0 - 100.0 * 15.0 == 4500.0
# the check with two rectangles: a strip 30 cm by 10 cm at (15, 5) and a block 20 cm by 10 cm at (10, 15)
assert cm((300.0, 200.0), (15.0, 10.0)) == CC_X and cm((300.0, 200.0), (5.0, 15.0)) == CC_Y
for _s in (2.0, 5.0, 10.0, 15.0, 20.0):           # the formula of (a) agrees with the direct sum
    _dx, _dy = cut_shift(_s)
    _x, _y = cut_corner(_s)
    assert abs(_x - (15.0 + _dx)) < 1e-12 and abs(_y - (10.0 + _dy)) < 1e-12
CC_DX, CC_DY = cut_shift(CC_S)
CC_K = CC_S ** 2 / (CC_A * CC_B - CC_S ** 2)
CC_SHIFT = math.hypot(CC_DX, CC_DY)
assert f2(CC_K) == "0.20" and (f1(CC_DX), f1(CC_DY)) == ("-2.0", "-1.0") and f2(CC_SHIFT) == "2.24"
assert f2(math.hypot(10.0, 5.0)) == "11.18"
# (c) the shift points from the centre of the square (25, 15) through the middle (15, 10): along (-10, -5)
assert abs(CC_DX * (-5.0) - CC_DY * (-10.0)) < 1e-12 and CC_DX < 0
# (d) s = 20 cm takes the whole right end: a strip 10 cm by 20 cm with its middle at (5, 10)
assert cut_corner(20.0) == (5.0, 10.0) and cut_shift(20.0) == (-10.0, -0.0)
# the plumb line from the lower left corner: its angle to the bottom edge, cut and whole
CC_PHI = math.degrees(math.atan2(CC_Y, CC_X))
CC_PHI0 = math.degrees(math.atan2(10.0, 15.0))
assert f"{CC_PHI:.1f}" == "34.7" and f"{CC_PHI0:.1f}" == "33.7"

# ------------------------------------------------------------------------------- exr:cmo-hammer (05)
HM_MH, HM_LH, HM_MK, HM_HALF = 0.25, 30.0, 0.45, 1.5   # handle kg and cm, head kg, head half-thickness cm
HM_X = cm((HM_MH, HM_MK), (HM_LH / 2, HM_LH))
assert f"{HM_MH * HM_LH / 2:.2f}" == "3.75" and f"{HM_MK * HM_LH:.1f}" == "13.5" and f2(HM_MH + HM_MK) == "0.70"
assert f1(HM_X) == "24.6" and f"{HM_X:.2f}" == "24.64"
HM_EDGE = HM_LH - HM_HALF
assert f1(HM_EDGE) == "28.5" and f1(HM_EDGE - HM_X) == "3.9"
assert f"{100 * HM_MK / (HM_MH + HM_MK):.0f}" == "64"            # the head holds 64 percent of the mass
# (c) the head mass m that puts the centre at the edge of the head: 3.75 + 30 m = 28.5 (0.25 + m)
HM_MNEED = (HM_EDGE * HM_MH - HM_MH * HM_LH / 2) / (HM_LH - HM_EDGE)
assert f2(HM_MNEED) == "2.25" and f1(HM_MNEED / HM_MH) == "9.0"
assert abs(cm((HM_MH, HM_MNEED), (HM_LH / 2, HM_LH)) - HM_EDGE) < 1e-12

# ------------------------------------------------------------------------------- exr:cmo-diver (05)
DV_H0, DV_VX, DV_VY = 11.0, 1.2, 3.0               # the centre of mass above the water at takeoff; m/s along, up
DV_RISE = DV_VY ** 2 / (2 * G)                     # eq:ffa-max-height
DV_TOP = DV_H0 + DV_RISE
DV_TUP = DV_VY / G
DV_TFALL = math.sqrt(2 * DV_TOP / G)
DV_T = DV_TUP + DV_TFALL
DV_X = DV_VX * DV_T
assert f"{DV_RISE:.3f}" == "0.459" and f2(DV_TOP) == "11.46"
assert f"{DV_TUP:.3f}" == "0.306" and f"{DV_TFALL:.3f}" == "1.528" and f2(DV_T) == "1.83" and f"{DV_T:.3f}" == "1.834"
assert f2(DV_X) == "2.20"
_tq = (DV_VY + math.sqrt(DV_VY ** 2 + 2 * G * DV_H0)) / G                # the same time from y(t) = 0
assert abs(_tq - DV_T) < 1e-12

# ------------------------------------------------------------------------------- the problems that were there
assert f2(cm((5.0, 3.0), (0.0, 0.40))) == "0.15" and f2(cm((5.0, 5.0), (0.0, 0.40))) == "0.20"   # dumbbell
_sj = 1.898e27 * 7.785e11 / (1.989e30 + 1.898e27)                         # Sun and Jupiter
assert f"{_sj:.2e}" == "7.42e+08" and f"{_sj - 6.957e8:.1e}" == "4.6e+07" and f"{100 * (_sj - 6.957e8) / 6.957e8:.0f}" == "7"
assert f"{1.989e30 + 1.898e27:.3e}" == "1.991e+30"
_ty = cm((27.0, 36.0), (4.5, 10.5))                                       # card T
assert f1(_ty) == "7.9" and f1(9.0 - _ty) == "1.1" and 27.0 * 4.5 + 36.0 * 10.5 == 499.5
_db = -60.0 * 4.0 / 200.0                                                 # boat
assert f1(_db) == "-1.2" and f1(4.0 + _db) == "2.8" and f"{60 * 2.8:.0f}" == f"{140 * 1.2:.0f}" == "168"
assert 60.0 + 2 * 60.0 / 2 == 120.0                                       # shell into unequal parts
assert f1(math.degrees(math.atan(0.15 / 0.90))) == "9.5" and f"{math.degrees(math.atan(0.25)):.0f}" == "14"
_hj = 4.4 ** 2 / (2 * G)                                                  # high jump
assert f"{_hj:.3f}" == "0.987" and f2(1.25 + _hj) == "2.24" and f2(1.25 + _hj + 0.03) == "2.27"
assert f2(1.25 + _hj - 0.04) == "2.20"


if __name__ == "__main__":
    print(f"roundabout: M = {RB_M}, x_cm = {RB_X:.4f}, y_cm = {RB_Y:.4f}, d = {RB_D:.4f} m; "
          f"45 kg at ({RB_X4:.4f}, {RB_Y4:.4f}) m, r = {RB_R4:.4f} m, {RB_ANG4:.2f} deg below +x")
    print(f"rope: x_cm = {RP_X:.3f} m; a_cm = {RP_A:.3f} m/s^2, shift {RP_S:.3f} m, meet at {RP_X + RP_S:.3f} m")
    print(f"arms: arms {AR_MA} kg, rise (a) {AR_UP:.4f} m, rest moves (b) {AR_D:.4f} m")
    print(f"cut corner: s = {CC_S}: ({CC_X:.4f}, {CC_Y:.4f}) cm, shift ({CC_DX:.3f}, {CC_DY:.3f}), "
          f"|shift| = {CC_SHIFT:.4f} cm, k = {CC_K:.3f}; plumb from O {CC_PHI:.2f} deg (whole card {CC_PHI0:.2f})")
    print(f"hammer: x_cm = {HM_X:.4f} cm, {HM_EDGE - HM_X:.3f} cm short of the head; head mass needed {HM_MNEED:.4f} kg")
    print(f"diver: rise {DV_RISE:.4f} m, top {DV_TOP:.4f} m, t_up {DV_TUP:.4f} s, t_fall {DV_TFALL:.4f} s, "
          f"t = {DV_T:.4f} s, x = {DV_X:.4f} m")


# exr:cmo-plumb-data: the card T of exr:cmo-t-shape (origin at the middle of the foot of the stem) hung from four
# holes; the crossing points are simulated readings, read to 1 mm. Hole 4 lies 2.0 cm from hole 1.
PD_CM = (0.0, (27 * 4.5 + 36 * 10.5) / 63)
PD_HOLES = {1: (-5.5, 11.5), 2: (5.5, 11.5), 3: (1.0, 0.5), 4: (-3.5, 11.5)}
PD_READ = {(1, 2): (0.0, 7.9), (1, 3): (-0.1, 8.0), (2, 3): (0.1, 7.9), (1, 4): (-0.4, 8.2)}


def _line_angle(h):
    hx, hy = PD_HOLES[h]
    return math.degrees(math.atan2(PD_CM[1] - hy, PD_CM[0] - hx))


def _cross_angle(a, b):
    d = abs(_line_angle(a) - _line_angle(b)) % 180.0
    return min(d, 180.0 - d)


PD_ANG = {k: _cross_angle(*k) for k in PD_READ}
assert f"{PD_CM[1]:.2f}" == "7.93"
_good = [PD_READ[k] for k in [(1, 2), (1, 3), (2, 3)]]
PD_MX = sum(p[0] for p in _good) / 3
PD_MY = sum(p[1] for p in _good) / 3
PD_HX = (max(p[0] for p in _good) - min(p[0] for p in _good)) / 2
PD_HY = (max(p[1] for p in _good) - min(p[1] for p in _good)) / 2
assert f"{PD_MX:.2f} {PD_HX:.2f} {PD_MY:.2f} {PD_HY:.2f}" == "0.00 0.10 7.93 0.05"
assert abs(PD_MY - PD_CM[1]) <= PD_HY
_all = list(PD_READ.values())
PD_AX = sum(p[0] for p in _all) / 4
PD_AY = sum(p[1] for p in _all) / 4
PD_AHX = (max(p[0] for p in _all) - min(p[0] for p in _all)) / 2
PD_AHY = (max(p[1] for p in _all) - min(p[1] for p in _all)) / 2
assert f"{PD_AX:.3f} {PD_AHX:.2f} {PD_AY:.2f} {PD_AHY:.2f}" == "-0.100 0.25 8.00 0.15"
# a line 0.5 mm off moves a crossing by 0.5 mm / sin(angle)
PD_SHIFT = {k: 0.5 / math.sin(math.radians(PD_ANG[k])) for k in PD_READ}
# where (1, 4) lies: it slides back along line 1 from the true point
_d14 = math.hypot(PD_READ[(1, 4)][0] - PD_CM[0], PD_READ[(1, 4)][1] - PD_CM[1])

if __name__ == "__main__":
    print("plumb data: cm y = %.4f; angles" % PD_CM[1], {k: round(v, 1) for k, v in PD_ANG.items()})
    print("  three: x %.3f +- %.2f, y %.4f +- %.3f; four: x %.3f +- %.2f, y %.3f +- %.2f" %
          (PD_MX, PD_HX, PD_MY, PD_HY, PD_AX, PD_AHX, PD_AY, PD_AHY))
    print("  shift of a crossing for 0.5 mm:", {k: round(v, 2) for k, v in PD_SHIFT.items()}, "(1,4) off by %.2f cm" % _d14)
assert [round(PD_ANG[k]) for k in [(1, 2), (1, 3), (2, 3), (1, 4)]] == [66, 49, 65, 13]
assert abs(_d14 - 0.48) < 0.01

# the reading of lines 1 and 4 lies on line 1, 0.4 cm left of the true point
_s1 = (PD_CM[1] - PD_HOLES[1][1]) / (PD_CM[0] - PD_HOLES[1][0])
assert f"{PD_CM[1] - 0.4 * _s1:.1f}" == "8.2"

# chk:cmo-plumb-lab (W3 lab 04): the card L, arms 20 cm by 4 cm, origin at the outer corner
_L = (80 * 2 + 64 * 12) / 144
assert f"{_L:.3f}" == "6.444"
_lx, _ly = [6.4, 6.4, 6.5], [6.5, 6.4, 6.5]
assert f"{sum(_lx) / 3:.2f} {sum(_ly) / 3:.2f}" == "6.43 6.47"
# 1) holes 2 cm apart at the top of the upright, (1, 19) and (3, 19): crossing angle and the slide for 0.5 mm
_a = lambda h: math.degrees(math.atan2(_L - h[1], _L - h[0]))
CK_ANG = abs(_a((1.0, 19.0)) - _a((3.0, 19.0)))
assert round(CK_ANG) == 8 and abs(0.5 / math.sin(math.radians(CK_ANG)) - 3.5) < 0.1
# 3) the paper square: 0.39 g with its centre 5 cm from the centre of mass of the 3.6 g card
CK_SQ = 0.39 * 5 / (3.6 + 0.39)
assert f"{CK_SQ:.2f}" == "0.49"
# 4) three simulated crossings
_cx, _cy = [6.6, 6.4, 6.5], [6.3, 6.5, 6.4]
CK_MX, CK_MY = sum(_cx) / 3, sum(_cy) / 3
CK_HX, CK_HY = (max(_cx) - min(_cx)) / 2, (max(_cy) - min(_cy)) / 2
assert f"{CK_MX:.2f} {CK_HX:.2f} {CK_MY:.2f} {CK_HY:.2f}" == "6.50 0.10 6.40 0.10"
assert abs(CK_MX - _L) <= CK_HX and abs(CK_MY - _L) <= CK_HY
# 5) a 4 cm square cut off the end of the upright: upright 64 cm2 at (2, 8), foot 80 cm2 at (10, 2)
_x5 = (64 * 2 + 64 * 12) / 128
_y5 = (64 * 8 + 64 * 2) / 128
assert (_x5, _y5) == (7.0, 5.0)

if __name__ == "__main__":
    print("plumb data: holes", PD_HOLES, "angles", {k: round(v, 1) for k, v in PD_ANG.items()})
    print("chk:cmo-plumb-lab: L at %.3f; 1) %.1f deg, %.2f mm; 3) %.3f cm; 4) (%.2f +- %.2f, %.2f +- %.2f); 5) (%.1f, %.1f)" %
          (_L, CK_ANG, 0.5 / math.sin(math.radians(CK_ANG)), CK_SQ, CK_MX, CK_HX, CK_MY, CK_HY, _x5, _y5))
