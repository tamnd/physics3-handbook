"""S15, Chapter 10 (Rotational motion), the lab (sec:rot-gyroscope-lab), the misconceptions
(sec:rot-misconceptions) and their end matter: every number, checked. Run this file to print the numbers.

A counterclockwise turn is positive, seen from above the screen of the phone, so a phone that lies face up reads
omega_z > 0 for a counterclockwise turn seen from above [android-motion-sensors]. Angles are in radians.

- the range of a phone gyroscope, and the rates of a push by hand and of a record player (RNG_*, REC_*);
- the grip of a phone that is not taped, at 45 rpm and 0.10 m from the axis (GRP_*);
- the stopwatch check at 33 1/3 rpm, 20 turns in 36.0 s (SW_*);
- the simulated lazy Susan (fig:rot-lab-plot, tbl:rot-lab-readings): a straight line plus a scatter with a fixed
  seed, its least-squares fit, the stop and the turns from the area, and the simulated count (LAB_*);
- the simulated record-player check, 20 turns in 36.2 s with the phone on (RCK_*);
- chk:rot-gyroscope-lab, computed again (CHK_*);
- the quick tests of the four misconceptions (MIS_*);
- the problems exr:rot-chair-data (CHR_*), exr:rot-phone-grip (PGR_*), exr:rot-slow-record (SLR_*),
  exr:rot-offset (OFS_*), exr:rot-mis-speeds (MSP_*) and exr:rot-mis-radian (MRD_*).
"""

import math
import random

TAU = 2 * math.pi
G = 9.81                      # \const{g}, m/s^2


def rpm_to_rad_s(n):
    return n / 60 * TAU


def s(x, fmt):
    return format(x, fmt)


def fit(xs, ys):
    """The least-squares straight line through the points: (slope, intercept)."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return a, my - a * mx


def simulate(seed, w0, alpha, dt, n, sigma):
    """Readings of a steady slow-down, w0 + alpha t plus a Gaussian scatter, rounded to 0.01 rad/s."""
    rng = random.Random(seed)
    ts = tuple(round(dt * i, 1) for i in range(n))
    return ts, tuple(round(w0 + alpha * t + rng.gauss(0, sigma), 2) for t in ts)


# ------------------------------------------------------------------------------------------- the phone
RNG_HI = math.radians(2000)   # a typical range, 2000 degrees per second
RNG_LO = math.radians(1000)   # some phones read only to 1000 degrees per second
assert s(RNG_HI, ".1f") == "34.9" and s(RNG_LO, ".1f") == "17.5"
assert s(RNG_HI, ".0f") == "35" and s(RNG_LO, ".0f") == "17"
REC_33 = rpm_to_rad_s(100 / 3)
REC_45 = rpm_to_rad_s(45)
assert s(REC_33, ".2f") == "3.49" and s(REC_45, ".2f") == "4.71"
assert 6.0 < RNG_LO / 2       # a push by hand, 1 to 6 rad/s, stays far inside even the small range

# the grip: a phone not taped, 0.10 m from the axis at 45 rpm, needs omega^2 d toward the centre (S17)
GRP_D = 0.10
GRP_NEED = REC_45**2 * GRP_D
GRP_LO, GRP_HI = 0.3 * G, 0.4 * G
assert s(GRP_NEED, ".1f") == "2.2" and s(GRP_LO, ".1f") == "2.9" and s(GRP_HI, ".1f") == "3.9"

# the stopwatch check at 33 1/3 rpm: 20 turns take 60/(100/3) x 20 = 36.0 s
SW_T = 20 * 60 / (100 / 3)
assert s(SW_T, ".1f") == "36.0"
assert s(TAU * 20 / 36.0, ".2f") == "3.49"

# ------------------------------------------------------------------------------------------- the simulated lab
# A lazy Susan pushed counterclockwise (seen from above) and let go at t = 0. The model: omega_z = 4.20 rad/s
# - 0.200 rad/s^2 x t, with a Gaussian scatter of 0.03 rad/s, seed 10154, one reading every 2.0 s. The model
# phone reads 0.012 rad/s at rest; the table gives the readings with this offset taken away.
LAB_SEED, LAB_W0, LAB_ALPHA, LAB_SIGMA = 10154, 4.20, -0.200, 0.03
LAB_OFFSET = 0.012
LAB_T = (0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0)
LAB_W = (4.17, 3.85, 3.39, 2.95, 2.61, 2.21, 1.82, 1.42, 1.01, 0.57)
assert simulate(LAB_SEED, LAB_W0, LAB_ALPHA, 2.0, 10, LAB_SIGMA) == (LAB_T, LAB_W)
LAB_A, LAB_B = fit(LAB_T, LAB_W)
LAB_STOP = -LAB_B / LAB_A
LAB_TH = 0.5 * LAB_B * LAB_STOP
LAB_RES = max(abs(w - (LAB_B + LAB_A * t)) for t, w in zip(LAB_T, LAB_W))
assert s(LAB_A, ".3f") == "-0.200" and s(LAB_B, ".2f") == "4.20" and s(LAB_STOP, ".1f") == "21.0"
assert s(LAB_TH, ".0f") == "44" and s(LAB_TH / TAU, ".2f") == "7.02" and s(LAB_TH / TAU, ".1f") == "7.0"
assert LAB_RES < 0.06         # every reading lies within 0.06 rad/s of the line
# the printed values give the same: 4.20/0.200 = 21.0 s, and 1/2 x 4.20 x 21.0 = 44.1 rad = 7.02 turns
assert s(4.20 / 0.200, ".1f") == "21.0" and s(0.5 * 4.20 * 21.0, ".1f") == "44.1"
assert s(44.1 / TAU, ".2f") == "7.02"
# from the two ends: (0.57 - 4.17)/18.0 = -0.200
assert s((LAB_W[-1] - LAB_W[0]) / (LAB_T[-1] - LAB_T[0]), ".3f") == "-0.200"
LAB_COUNT = 7                 # the simulated student counts 7 turns of the tape mark from the let-go to the stop
assert round(LAB_TH / TAU) == LAB_COUNT
# the sampling: at 100 to 500 readings a second, a run of 21 s holds about 2100 to 10500 readings
assert 100 * 21 == 2100 and 500 * 21 == 10500

# the simulated record-player check: 33 1/3 rpm, clockwise from above, the phone on, 20 turns in 36.2 s
RCK_T = 36.2
RCK_W = TAU * 20 / RCK_T
RCK_PHONE = -3.47             # the mean reading of the model phone
assert s(RCK_W, ".2f") == "3.47" and s(-RCK_W, ".2f") == s(RCK_PHONE, ".2f")
assert s((REC_33 - RCK_W) / REC_33 * 100, ".1f") == "0.6"
assert s(0.2 / 36.2 * 100, ".1f") == "0.6"     # a late start and an early stop of about 0.1 s each
assert s(100 * 60 / (100 / 3), ".0f") == "180" and s(0.2 / 180 * 100, ".1f") == "0.1"   # 100 turns, 3 minutes
# the record-player check: the spindle keeps the middle of the phone 5 to 6 cm out; at 33 1/3 rpm it needs
assert s(REC_33**2 * 0.055, ".1f") == "0.7" and s(REC_33**2 * 0.06, ".1f") == "0.7" and REC_33**2 * 0.06 < GRP_LO

# ------------------------------------------------------------------------------------------- chk:rot-gyroscope-lab
CHK_1 = -REC_45
assert s(CHK_1, ".2f") == "-4.71"
CHK_2 = TAU * 20 / 27.0
assert s(CHK_2, ".2f") == "4.65"
CHK_4A = (0 - 3.6) / 18
CHK_4TH = 0.5 * 3.6 * 18
assert s(CHK_4A, ".2f") == "-0.20" and s(CHK_4TH, ".1f") == "32.4" and s(CHK_4TH / TAU, ".1f") == "5.2"

# ------------------------------------------------------------------------------------------- misconceptions
# mis 1: a roundabout turns once in 6.0 s; children 1.0 m and 2.0 m from the axis
MIS_W = TAU / 6.0
assert s(MIS_W, ".2f") == "1.05" and s(MIS_W * 1.0, ".2f") == "1.05" and s(MIS_W * 2.0, ".2f") == "2.09"
# mis 2: a quarter turn is pi/2 rad for a watch hand of 1 cm and for a tower-clock hand of 2 m
assert s(math.pi / 2, ".2f") == "1.57"
assert s(0.01 * math.pi / 2, ".4f") == "0.0157" and s(2.0 * math.pi / 2, ".2f") == "3.14"
# mis 3: a fan at 10 rad/s; points 0.10 m and 0.50 m from the axis
assert s(10 * 0.10, ".1f") == "1.0" and s(10 * 0.50, ".1f") == "5.0"
# mis 4: the edge of the record of ex:rot-record, 0.419 m/s; half a turn at 33 1/3 rpm takes 0.90 s
assert s(REC_33 * 0.12, ".3f") == "0.419" and s(60 / (100 / 3) / 2, ".2f") == "0.90"

# ------------------------------------------------------------------------------------------- problems
# exr:rot-chair-data: an empty office chair pushed by hand on its seat, counterclockwise from above; the model
# 3.00 rad/s - 0.50 rad/s^2 x t, scatter 0.03 rad/s, seed 10159, one reading every 1.0 s
CHR_SEED = 10159
CHR_T = (0.0, 1.0, 2.0, 3.0, 4.0, 5.0)
CHR_W = (3.01, 2.46, 2.05, 1.51, 1.03, 0.51)
assert simulate(CHR_SEED, 3.00, -0.50, 1.0, 6, 0.03) == (CHR_T, CHR_W)
CHR_A_ENDS = (CHR_W[-1] - CHR_W[0]) / (CHR_T[-1] - CHR_T[0])
assert s(CHR_A_ENDS, ".3f") == "-0.500"
CHR_STOP = CHR_W[0] / -CHR_A_ENDS
CHR_TH = 0.5 * CHR_W[0] * CHR_STOP
assert s(CHR_STOP, ".2f") == "6.02" and s(CHR_TH, ".2f") == "9.06" and s(CHR_TH / TAU, ".2f") == "1.44"
CHR_A, CHR_B = fit(CHR_T, CHR_W)
CHR_FSTOP = -CHR_B / CHR_A
CHR_FTH = 0.5 * CHR_B * CHR_FSTOP
assert s(CHR_A, ".3f") == "-0.495" and s(CHR_B, ".2f") == "3.00" and s(CHR_FSTOP, ".2f") == "6.06"
assert s(CHR_FTH / TAU, ".2f") == "1.45"
assert [s(CHR_W[i] - CHR_W[i + 1], ".2f") for i in range(5)] == ["0.55", "0.41", "0.54", "0.48", "0.52"]
assert s(CHR_W[0] / -CHR_A_ENDS, ".1f") == "6.0"

# exr:rot-phone-grip: a phone not taped on a record player, mu_s = 0.30, record radius 0.15 m
PGR_MU = 0.30
PGR_HOLD = PGR_MU * G
assert s(PGR_HOLD, ".2f") == "2.94"
assert s(REC_45**2, ".1f") == "22.2" and s(REC_45**2 * 0.15, ".2f") == "3.33"
PGR_D45 = PGR_HOLD / REC_45**2
PGR_D33 = PGR_HOLD / REC_33**2
assert s(PGR_D45, ".2f") == "0.13"
assert s(REC_33**2, ".1f") == "12.2" and s(PGR_D33, ".2f") == "0.24"
assert s(2.94 / 22.2, ".2f") == "0.13" and s(2.94 / 12.2, ".2f") == "0.24"
assert s(22.2 * 0.06, ".2f") == "1.33" and s(REC_45**2 * 0.06, ".2f") == "1.33"   # beside the spindle

# exr:rot-slow-record: a player set at 45 rpm reads -4.60 rad/s, clockwise from above
SLR_W = 4.60
SLR_RPM = SLR_W * 60 / TAU
assert s(SLR_RPM, ".1f") == "43.9"
assert s((45 - SLR_RPM) / 45 * 100, ".1f") == "2.4"
assert s(TAU * 20 / SLR_W, ".1f") == "27.3" and s(20 * 60 / 45, ".1f") == "26.7"
assert s(27.3 - 26.7, ".1f") == "0.6" and s(TAU * 20 / SLR_W - 20 * 60 / 45, ".2f") == "0.65"

# exr:rot-offset: the lab, with an offset of 0.05 rad/s not taken away
OFS = 0.05
assert s(4.20 + OFS, ".2f") == "4.25" and s((4.20 + OFS) / 0.200, ".2f") == "21.25"
assert s(OFS / 0.200, ".2f") == "0.25"
assert s(0.5 * 4.25 * 21.25, ".1f") == "45.2" and s(0.5 * 4.25 * 21.25 / TAU, ".2f") == "7.19"
assert s((45.2 - 44.1) / 44.1 * 100, ".1f") == "2.5"
assert s(LAB_OFFSET / 0.200, ".2f") == "0.06"    # the 0.012 rad/s offset of the lab moves the stop by 0.06 s

# exr:rot-mis-speeds: a lazy Susan at 3.0 rad/s, cups 0.10 m and 0.20 m from the axis
assert s(3.0 * 0.10, ".2f") == "0.30" and s(3.0 * 0.20, ".2f") == "0.60" and s(TAU / 3.0, ".2f") == "2.09"
assert s(3.0 * 0.10 * TAU / 3.0, ".3f") == "0.628" and s(3.0 * 0.20 * TAU / 3.0, ".2f") == "1.26"

# exr:rot-mis-radian: arcs of 1.5 m on r = 1 m and of 1.5 km on r = 1 km; a wheel of 0.35 m turns 10 rad
assert s(1.5 / 1.0, ".1f") == "1.5" and s(1500 / 1000, ".1f") == "1.5" and s(0.0015 / 0.001, ".1f") == "1.5"
assert s(math.degrees(1.5), ".1f") == "85.9"
assert s(0.35 * 10, ".1f") == "3.5" and s(35 * 10, ".0f") == "350"


if __name__ == "__main__":
    print(f"range {RNG_HI:.2f} and {RNG_LO:.2f} rad/s; records {REC_33:.4f} and {REC_45:.4f} rad/s")
    print(f"grip need {GRP_NEED:.3f}, hold {GRP_LO:.3f} to {GRP_HI:.3f} m/s^2; stopwatch {SW_T:.2f} s")
    print(f"lab seed {LAB_SEED}: W {LAB_W}")
    print(f"lab fit a {LAB_A:.4f} w0 {LAB_B:.4f}, stop {LAB_STOP:.3f} s, {LAB_TH:.2f} rad = {LAB_TH/TAU:.3f} "
          f"turns, max res {LAB_RES:.3f}")
    print(f"record check {RCK_W:.4f} rad/s, {(REC_33 - RCK_W) / REC_33 * 100:.2f} % slow")
    print(f"chk {CHK_1:.3f}, {CHK_2:.3f}, {CHK_4A:.3f}, {CHK_4TH:.2f} rad = {CHK_4TH/TAU:.3f} turns")
    print(f"chair seed {CHR_SEED}: W {CHR_W}; ends a {CHR_A_ENDS:.4f}, stop {CHR_STOP:.3f}, {CHR_TH/TAU:.3f} "
          f"turns; fit a {CHR_A:.4f} w0 {CHR_B:.4f} stop {CHR_FSTOP:.3f} {CHR_FTH/TAU:.3f} turns")
    print(f"grip d45 {PGR_D45:.4f} m, d33 {PGR_D33:.4f} m; slow record {SLR_RPM:.2f} rpm")
