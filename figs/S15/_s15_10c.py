"""S15, Chapter 10 (Rotational motion), end matter: the numbers of the summary, the problems and the solutions,
checked, and the shapes of the two problem figures. Run this file to print the numbers.

A counterclockwise turn is positive, seen from the side that each case names; angles are in radians.

- the answers of the four check boxes (chk:rot-ready, chk:rot-angle, chk:rot-angular-velocity,
  chk:rot-angular-acceleration), computed again;
- exr:rot-both-ways: degrees and radians both ways, and a string as long as the radius (BTH_*);
- exr:rot-measuring-wheel (fig:rot-exr-measuring-wheel): a measuring wheel of radius 0.159 m, and the same
  wheel with a worn tyre of radius 0.155 m (MW_*);
- exr:rot-drum: the drum of a washing machine at 1400 rpm and at 50 rpm (DRM_*);
- exr:rot-earth-orbit: the Earth on its orbit, one turn in 365.25 d on a circle of 1.50e11 m (ORB_*);
- exr:rot-potter: a potter's wheel from rest to 90 rpm in 4.0 s (POT_*);
- exr:rot-centrifuge: a centrifuge that slows steadily to rest in 10.0 s, in 500 turns (CEN_*);
- exr:rot-spin-data (fig:rot-exr-spin-data): simulated readings of a bicycle wheel that runs down (SPN_*);
- exr:rot-half-stop: the two halves and the last quarter of a steady stop, checked with ex:rot-fan (HLF_*).
"""

import math

TAU = 2 * math.pi
OMEGA_E = 7.292115e-5         # rad/s, the spin of the Earth [petit2010, Table 1.1]
R_E = 6.3781e6                # \const{R_E}, m
SIDEREAL_DAY = 86164.0        # s, as in ex:rot-equator


def rpm_to_rad_s(n):
    return n / 60 * TAU


def s(x, fmt):
    return format(x, fmt)


# ------------------------------------------------------------------------------------------- check boxes
# chk:rot-ready
assert s(TAU * 0.30, ".2f") == "1.88"
assert s(1200 / 240, ".1f") == "5.0"
assert s((0 - 12) / -3.0, ".1f") == "4.0"
assert s(math.cos(math.radians(60)), ".1f") == "0.5"
# chk:rot-angle
assert s(math.pi / 3, ".2f") == "1.05"
assert s(math.degrees(3.0), ".1f") == "171.9" and s(math.degrees(3.0), ".0f") == "172"
assert s(4 * TAU, ".1f") == "25.1"
assert s(0.20 * 2.0, ".2f") == "0.40" and s(0.40 * 2.0, ".2f") == "0.80"
assert s(-math.pi / 2, ".2f") == "-1.57"
# chk:rot-angular-velocity
assert s(6.0 / 2.0, ".1f") == "3.0"
assert s(3000 / 60, ".1f") == "50.0" and s(rpm_to_rad_s(3000), ".0f") == "314"
assert s(TAU / 60, ".3f") == "0.105"
assert s(4.0 * 0.30, ".1f") == "1.2"
# chk:rot-angular-acceleration
assert s((8.0 - 2.0) / 3.0, ".1f") == "2.0"
assert s(2.0 * 0.25, ".2f") == "0.50"
assert s(4.0 * 5.0, ".0f") == "20" and s(0.5 * 4.0 * 5.0**2, ".0f") == "50"
assert s((0 - 30**2) / (2 * 60), ".1f") == "-7.5"

# ------------------------------------------------------------------------------------------- section 01
# exr:rot-both-ways
BTH_30 = math.radians(30)
BTH_270 = math.radians(270)
assert abs(BTH_30 - math.pi / 6) < 1e-12 and abs(BTH_270 - 3 * math.pi / 2) < 1e-12
assert s(BTH_30, ".3f") == "0.524" and s(BTH_270, ".2f") == "4.71"
assert s(math.degrees(0.25), ".1f") == "14.3" and s(math.degrees(5.0), ".0f") == "286"
BTH_LEFT = TAU - 6            # rad: six pieces of string fit, and this angle is left over
assert s(TAU, ".2f") == "6.28" and s(BTH_LEFT, ".3f") == "0.283" and s(math.degrees(BTH_LEFT), ".1f") == "16.2"

# exr:rot-measuring-wheel; pushed to the right, seen from the figure side, so the wheel turns clockwise
MW_R = 0.159                  # m
MW_R_WORN = 0.155             # m
MW_HALL = 12.0                # m
MW_TRUE = 50.0                # m
MW_TURN = TAU * MW_R          # m per turn, the step of the counter
MW_THETA = -MW_HALL / MW_R    # rad, clockwise
MW_TURNS = MW_HALL / MW_TURN
MW_TURNS_WORN = MW_TRUE / (TAU * MW_R_WORN)
MW_READ = MW_TURNS_WORN * MW_TURN
assert s(MW_TURN, ".3f") == "0.999"
assert s(MW_THETA, ".1f") == "-75.5" and s(MW_TURNS, ".1f") == "12.0"
assert s(TAU * MW_R_WORN, ".3f") == "0.974"
assert s(MW_TURNS_WORN, ".2f") == "51.34" and s(MW_READ, ".1f") == "51.3" and s(MW_READ - MW_TRUE, ".1f") == "1.3"
assert abs(MW_READ - MW_TRUE * MW_R / MW_R_WORN) < 1e-9
assert s(100 * (MW_R / MW_R_WORN - 1), ".1f") == "2.6"

# ------------------------------------------------------------------------------------------- section 02
# exr:rot-drum; clockwise seen from the front
DRM_R = 0.250                 # m
DRM_RPM = 1400
DRM_F = DRM_RPM / 60
DRM_T = 1 / DRM_F
DRM_W = -rpm_to_rad_s(DRM_RPM)
DRM_V = abs(DRM_W) * DRM_R
DRM_V_SLOW = rpm_to_rad_s(50) * DRM_R
assert s(DRM_F, ".1f") == "23.3" and s(DRM_T, ".4f") == "0.0429" and s(DRM_W, ".0f") == "-147"
assert s(DRM_V, ".1f") == "36.7" and s(DRM_V * 3.6, ".0f") == "132"
assert s(rpm_to_rad_s(50), ".2f") == "5.24" and s(DRM_V_SLOW, ".2f") == "1.31" and s(DRM_V / DRM_V_SLOW, ".0f") == "28"

# exr:rot-earth-orbit; counterclockwise seen from the north
ORB_T = 365.25 * 86400        # s
ORB_R = 1.50e11               # m
ORB_W = TAU / ORB_T
ORB_V = ORB_W * ORB_R
ORB_V_EQ = OMEGA_E * R_E      # the speed of the equator, as in ex:rot-equator
ORB_DAY = TAU / 365.25        # rad, the turn of the line from the Sun in one day
ORB_EXTRA = ORB_DAY / OMEGA_E
assert s(ORB_T, ".3e") == "3.156e+07" and s(ORB_W, ".3e") == "1.991e-07"
assert s(ORB_V, ".2e") == "2.99e+04" and s(ORB_V_EQ, ".0f") == "465" and s(ORB_V / ORB_V_EQ, ".0f") == "64"
assert s(ORB_DAY, ".4f") == "0.0172" and s(math.degrees(ORB_DAY), ".2f") == "0.99"
assert s(ORB_EXTRA, ".0f") == "236" and s(ORB_EXTRA / 60, ".1f") == "3.9"
assert s(86400 - SIDEREAL_DAY, ".0f") == "236"

# ------------------------------------------------------------------------------------------- section 03
# exr:rot-potter; counterclockwise seen from above
POT_W = rpm_to_rad_s(90)
POT_T = 4.0
POT_R = 0.15
POT_A = POT_W / POT_T
POT_TH = 0.5 * (0 + POT_W) * POT_T
assert s(POT_W, ".2f") == "9.42" and s(POT_A, ".2f") == "2.36"
assert s(POT_TH, ".1f") == "18.8" and s(POT_TH / TAU, ".2f") == "3.00"
assert abs(POT_TH - 0.5 * POT_A * POT_T**2) < 1e-9
assert s(POT_W * POT_R, ".2f") == "1.41" and s(POT_A * POT_R, ".3f") == "0.353"
assert s(POT_W * POT_R / POT_T, ".3f") == "0.353"

# exr:rot-centrifuge; counterclockwise seen from above
CEN_T = 10.0
CEN_TURNS = 500
CEN_R = 0.080
CEN_TH = CEN_TURNS * TAU
CEN_W0 = 2 * CEN_TH / CEN_T
CEN_A = (0 - CEN_W0) / CEN_T
assert s(CEN_TH, ".0f") == "3142" and s(CEN_W0, ".0f") == "628" and s(CEN_W0 / TAU * 60, ".0f") == "6000"
assert s(CEN_A, ".1f") == "-62.8"
assert s(CEN_W0 * CEN_R, ".1f") == "50.3" and s(CEN_A * CEN_R, ".2f") == "-5.03"
CEN_W1 = rpm_to_rad_s(600)
CEN_TH1 = (0 - CEN_W1**2) / (2 * CEN_A)
assert s(CEN_TH1 / TAU, ".2f") == "5.00" and s((0 - CEN_W1) / CEN_A, ".2f") == "1.00"
assert abs(CEN_TH1 / CEN_TH - (CEN_W1 / CEN_W0) ** 2) < 1e-12

# exr:rot-spin-data; simulated readings, counterclockwise seen from the right of the wheel
SPN_T = (0.0, 2.0, 4.0, 6.0, 8.0, 10.0)
SPN_W = (12.1, 11.0, 10.2, 9.3, 8.3, 7.5)


def fit(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return b, my - b * mx


SPN_A, SPN_W0 = fit(SPN_T, SPN_W)
SPN_A_ENDS = (SPN_W[-1] - SPN_W[0]) / (SPN_T[-1] - SPN_T[0])
SPN_STOP = -SPN_W0 / SPN_A
SPN_TH = 0.5 * SPN_W0 * SPN_STOP
SPN_RES = max(abs(w - (SPN_W0 + SPN_A * t)) for t, w in zip(SPN_T, SPN_W))
assert s(SPN_A, ".2f") == "-0.46" and s(SPN_A_ENDS, ".2f") == "-0.46" and s(SPN_W0, ".1f") == "12.0"
assert s(SPN_STOP, ".0f") == "26" and s(SPN_TH, ".0f") == "158" and s(SPN_TH / TAU, ".0f") == "25"
assert SPN_RES < 0.11          # every reading lies within 0.11 rad/s of the line

# exr:rot-half-stop; a steady stop from w0 to rest in the time t; ex:rot-fan as the check
FAN_W0 = rpm_to_rad_s(1200)
FAN_T = 8.0
FAN_A = -FAN_W0 / FAN_T


def fan_turns(t0, t1):
    w = lambda t: FAN_W0 + FAN_A * t
    return 0.5 * (w(t0) + w(t1)) * (t1 - t0) / TAU


assert s(fan_turns(0, 8), ".1f") == "80.0" and s(fan_turns(0, 4), ".1f") == "60.0" and s(fan_turns(4, 8), ".1f") == "20.0"
assert s(fan_turns(6, 8), ".1f") == "5.0" and abs(fan_turns(6, 8) / fan_turns(0, 8) - 1 / 16) < 1e-12
HLF_FIRST = (1 + 0.5) / 2     # the mean angular velocity of the first half, in units of w0
HLF_SECOND = (0.5 + 0) / 2
HLF_LAST = (0.25 + 0) / 2 * 0.25 / (0.5 * 1.0)   # the last quarter of the time, as a part of the whole angle
assert HLF_FIRST / HLF_SECOND == 3 and HLF_LAST == 1 / 16


# ------------------------------------------------------------------------------------------- printed in the solutions
# the steps that the solutions print, with the rounded numbers they show
assert s(0.283 * 57.30, ".1f") == "16.2" and s(6 * 57.30, ".1f") == "343.8" and s(180 / math.pi, ".2f") == "57.30"
assert s(MW_TRUE * MW_R / MW_R_WORN, ".1f") == "51.3" and s(MW_R / MW_R_WORN, ".3f") == "1.026"
assert s(75.5 / TAU, ".1f") == "12.0"
assert s(abs(DRM_W), ".2f") == "146.61" and s(146.61 * DRM_R, ".1f") == "36.7" and s(5.24 * DRM_R, ".2f") == "1.31"
assert s(OMEGA_E / ORB_W, ".0f") == "366" and s(1.991e-7 * 1.50e11, ".2e") == "2.99e+04" and s(2.99e4 / 465, ".0f") == "64"
assert s(0.0172 / 7.292e-5, ".0f") == "236" and s(TAU * 1.5e11, ".0e") == "9e+11"
# exr:rot-potter, to the two figures of the data, and its printed steps
assert s(POT_W, ".3f") == "9.425" and s(POT_A, ".3f") == "2.356" and s(POT_TH, ".2f") == "18.85"
assert s(POT_W, ".1f") == "9.4" and s(POT_A, ".1f") == "2.4" and s(POT_TH, ".0f") == "19" and s(POT_TH / TAU, ".1f") == "3.0"
assert s(POT_W * POT_R, ".3f") == "1.414" and s(POT_W * POT_R, ".1f") == "1.4" and s(POT_A * POT_R, ".2f") == "0.35"
assert s(1.414 / 4.0, ".2f") == "0.35" and s(2.356 * 0.15, ".2f") == "0.35" and s(0.75 * 4.0, ".1f") == "3.0"
# exr:rot-centrifuge
assert s(CEN_W0, ".1f") == "628.3" and s(CEN_A, ".2f") == "-62.83" and s(CEN_W0 / TAU, ".0f") == "100"
assert s(628.3 * 0.080, ".1f") == "50.3" and s(-62.83 * 0.080, ".2f") == "-5.03" and s(2 * 3141.6 / 10.0, ".1f") == "628.3" and s(CEN_TH, ".1f") == "3141.6"
# exr:rot-spin-data: the printed fit
assert s(SPN_W0, ".2f") == "12.02" and s(SPN_A, ".3f") == "-0.457" and s(SPN_STOP, ".1f") == "26.3"
assert s(12.02 / 0.457, ".1f") == "26.3" and s(0.5 * 12.02 * 26.3, ".0f") == "158"
assert [s(SPN_W[i] - SPN_W[i + 1], ".1f") for i in range(5)] == ["1.1", "0.8", "0.9", "1.0", "0.8"]
# exr:rot-half-stop: the fan at 6.0 s
assert s(FAN_W0 + FAN_A * 6.0, ".1f") == "31.4" and s(0.5 * 31.4 * 2.0 / TAU, ".1f") == "5.0"


if __name__ == "__main__":
    print(f"both-ways  0.524 4.71 rad, 14.3 286 deg, left {BTH_LEFT:.4f} rad = {math.degrees(BTH_LEFT):.2f} deg")
    print(f"meas-wheel turn {MW_TURN:.5f} m, hall {MW_THETA:.2f} rad = {MW_TURNS:.3f} turns, worn {MW_TURNS_WORN:.3f} turns reads {MW_READ:.3f} m")
    print(f"drum       f {DRM_F:.3f} Hz T {DRM_T:.5f} s w {DRM_W:.2f} rad/s v {DRM_V:.2f} m/s = {DRM_V*3.6:.1f} km/h, slow {DRM_V_SLOW:.3f} m/s")
    print(f"orbit      w {ORB_W:.4e} rad/s v {ORB_V:.4e} m/s ratio {ORB_V/ORB_V_EQ:.1f}, day {ORB_DAY:.5f} rad extra {ORB_EXTRA:.1f} s")
    print(f"potter     w {POT_W:.3f} a {POT_A:.4f} th {POT_TH:.3f} rad v {POT_W*POT_R:.4f} at {POT_A*POT_R:.4f}")
    print(f"centrifuge th {CEN_TH:.1f} w0 {CEN_W0:.2f} a {CEN_A:.3f} v0 {CEN_W0*CEN_R:.3f} at {CEN_A*CEN_R:.4f} last {CEN_TH1/TAU:.3f} turns")
    print(f"spin-data  fit a {SPN_A:.4f} w0 {SPN_W0:.3f}, ends {SPN_A_ENDS:.3f}, stop {SPN_STOP:.2f} s, {SPN_TH:.1f} rad = {SPN_TH/TAU:.2f} turns, max res {SPN_RES:.3f}")
