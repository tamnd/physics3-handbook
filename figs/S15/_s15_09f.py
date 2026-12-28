"""S15, Chapter 9 (Torque and equilibrium), the end matter of sections 05 to 08: the numbers of the problems and of
the answers, checked, and the numbers that the exercise figure shares. Run this file to print the numbers. g is
\\const{g} = 9.81 m/s^2. Each torque is about a named axis, counterclockwise positive seen from the stated side. A
ladder leans on a smooth wall unless a case says otherwise, and theta is its angle to the floor (eq:trq-ladder).

The cases:

- exr:trq-ladder-angle: a floor with mu_s = 0.30: the least angle; the least mu_s at 65 degrees; a wet floor with
  mu_s = 0.15;
- exr:trq-ladder-painter (fig:trq-exr-ladder-painter): a uniform ladder 5.0 m long of 20 kg at 70 degrees, a painter
  of 60 kg 3.5 m up it (along it from the foot); how far up the painter can climb when mu_s = 0.25;
- exr:trq-ladder-rough-wall: friction at the wall too, mu_w, so that at the slip tan(theta) = (1 - mu_s mu_w)/(2
  mu_s); mu_s = 0.40, mu_w = 0.30;
- exr:trq-stance: a standing person as a rigid body, the centre of gravity 1.0 m up, the base 0.12 m or 0.30 m to
  each side of its line, and 0.80 m up with bent knees;
- exr:trq-cabinet-drawer: a filing cabinet 0.50 m deep, 30 kg without its top drawer, the full drawer of 15 kg
  pulled out with its centre of gravity 0.30 m in front of the front face, a press 0.45 m in front;
- exr:trq-tip-or-slide: a uniform crate 0.60 m wide, 0.90 m high, of 50 kg, mu_s = 0.50 (and 0.20), pushed level at
  a height h;
- exr:trq-coach-tilt: a coach with its wheels 2.1 m apart, the centre of gravity 1.25 m up (1.55 m with a load on
  the roof), the 35 degree test of ukpsv1981 for a single-deck vehicle;
- exr:trq-ruler-data: simulated readings of a bare ruler 32.0 cm long on a sheet of card (the text says that they
  are simulated): d and h at the slip, five runs; then coins that put the centre of gravity at f = 0.650;
- exr:trq-mis-shallow: a floor with mu_s = 0.25, ladders at 62 and 78 degrees;
- exr:trq-mis-spanner: a wheel nut that needs 90 N m, a brace 0.30 m long, a push of 250 N, a pipe to 0.50 m;
- the answers of the check blocks chk:trq-ladder, chk:trq-stability and chk:trq-ladder-lab, again.
"""

import math

G = 9.81                                                                       # \const{g}


def tand(a):
    return math.tan(math.radians(a))


def sind(a):
    return math.sin(math.radians(a))


def cosd(a):
    return math.cos(math.radians(a))


def atand(x):
    return math.degrees(math.atan(x))


def s(x, d):
    """x printed with d decimals."""
    return f"{x:.{d}f}"


def mu_least(theta):
    """eq:trq-ladder: the least mu_s for a uniform ladder at theta to the floor."""
    return 1 / (2 * tand(theta))


def theta_least(mu):
    """The least angle for a uniform ladder on a floor with mu_s = mu."""
    return atand(1 / (2 * mu))


# ------------------------------------------------------------------------------------------- exr:trq-ladder-angle
LA_MU, LA_TH, LA_MU_WET = 0.30, 65.0, 0.15
assert s(1 / (2 * LA_MU), 3) == "1.667" and s(theta_least(LA_MU), 1) == "59.0"
assert s(tand(LA_TH), 3) == "2.145" and s(mu_least(LA_TH), 3) == "0.233" and mu_least(LA_TH) < LA_MU
assert s(1 / (2 * LA_MU_WET), 3) == "3.333" and s(theta_least(LA_MU_WET), 1) == "73.3"

# ------------------------------------------------------------------------------------------- exr:trq-ladder-painter
LP_L, LP_M, LP_TH = 5.0, 20.0, 70.0         # the ladder: m, kg, degrees to the floor
LP_P, LP_D = 60.0, 3.5                      # the painter: kg, m along the ladder from the foot
LP_MU = 0.25                                # the floor of (c)
# torques about the foot, seen with the wall on the right: F_W L sin(theta) (ccw) = (m L/2 + M d) g cos(theta) (cw)
LP_SUM = LP_M * LP_L / 2 + LP_P * LP_D                                         # kg m
LP_FW = LP_SUM * G * cosd(LP_TH) / (LP_L * sind(LP_TH))
LP_FN = (LP_M + LP_P) * G
LP_MUMIN = LP_FW / LP_FN
assert abs(LP_MUMIN - LP_SUM / ((LP_M + LP_P) * LP_L * tand(LP_TH))) < 1e-12
assert s(LP_SUM, 0) == "260" and s(LP_FN, 1) == "784.8" and s(LP_FW, 1) == "185.7"
assert s(LP_MUMIN, 3) == "0.237" and f"{LP_MUMIN:.2f}" == "0.24"
assert s(LP_SUM * G, 0) == "2551" and s(LP_L * tand(LP_TH), 2) == "13.74" and s(2551 / 13.74, 1) == "185.7"
assert s(185.7 / 784.8, 3) == "0.237"                                         # from the printed, rounded numbers
LP_DMAX = (LP_MU * (LP_M + LP_P) * LP_L * tand(LP_TH) - LP_M * LP_L / 2) / LP_P
assert s(LP_MU * (LP_M + LP_P) * LP_L * tand(LP_TH), 1) == "274.7" and s(LP_DMAX, 2) == "3.75"
assert s(LP_DMAX, 1) == "3.7" and LP_DMAX < LP_L
assert s((274.7 - 50) / 60, 1) == "3.7"
# the painter at the top would need
assert s((LP_M * LP_L / 2 + LP_P * LP_L) / ((LP_M + LP_P) * LP_L * tand(LP_TH)), 3) == "0.318"

# ------------------------------------------------------------------------------------------- exr:trq-ladder-rough-wall
# at the slip both ends slide: F_{f,s} = mu_s F_N at the foot (toward the wall), mu_w F_W up at the top.
# across: F_W = mu_s F_N; up: F_N + mu_w F_W = F_g; about the foot: F_W L sin + mu_w F_W L cos = F_g (L/2) cos.
RW_MUS, RW_MUW = 0.40, 0.30


def tan_rough(mus, muw):
    return (1 - mus * muw) / (2 * mus)


RW_TAN = tan_rough(RW_MUS, RW_MUW)
RW_TH = atand(RW_TAN)
RW_TH0 = theta_least(RW_MUS)
for mus, muw in ((RW_MUS, RW_MUW), (0.25, 0.5), (0.6, 0.1)):                    # the balance at that angle holds
    th = atand(tan_rough(mus, muw))
    fn = 1.0 / (1 + mus * muw)                                                 # F_g = 1, L = 1
    fw = mus * fn
    assert abs(fw * sind(th) + muw * fw * cosd(th) - 0.5 * cosd(th)) < 1e-12
    assert abs(fn + muw * fw - 1.0) < 1e-12
assert abs(tan_rough(RW_MUS, 0.0) - 1 / (2 * RW_MUS)) < 1e-15                  # a smooth wall: eq:trq-ladder
assert s(RW_TAN, 2) == "1.10" and s(RW_TH, 1) == "47.7" and s(RW_TH0, 1) == "51.3"
assert s(RW_MUS * RW_MUW, 2) == "0.12" and s(RW_TH0 - RW_TH, 1) == "3.6"

# ------------------------------------------------------------------------------------------- exr:trq-stance
ST_H, ST_H_BENT = 1.0, 0.80                 # the centre of gravity above the floor, m
ST_TOG, ST_APART = 0.12, 0.30               # the edge of the base from the line of the weight, m
ST_A = (atand(ST_TOG / ST_H), atand(ST_APART / ST_H), atand(ST_APART / ST_H_BENT))
assert [s(a, 1) for a in ST_A] == ["6.8", "16.7", "20.6"]
assert [s(a, 0) for a in ST_A] == ["7", "17", "21"]
assert s(ST_APART / ST_H_BENT, 3) == "0.375"

# ------------------------------------------------------------------------------------------- exr:trq-cabinet-drawer
CD_M, CD_X = 30.0, 0.25                     # the cabinet without its top drawer, its cg behind the front edge, m
CD_D, CD_XD = 15.0, 0.30                    # the full drawer, its cg in front of the front face, m
CD_XP = 0.45                                # the press of the child, in front of the front face, m
# seen from the side with the front on the right, the axis on the front bottom edge: behind = ccw (+)
CD_T1 = CD_M * G * CD_X
CD_T2 = -CD_D * G * CD_XD
CD_NET = CD_T1 + CD_T2
CD_XCG = (CD_M * CD_X - CD_D * CD_XD) / (CD_M + CD_D)                         # behind the front edge
CD_PRESS = CD_NET / CD_XP
assert s(CD_T1, 1) == "73.6" and s(CD_T2, 1) == "-44.1" and s(CD_NET, 1) == "29.4" and CD_NET > 0
assert s(CD_XCG, 3) == "0.067" and s(CD_XCG * 100, 1) == "6.7" and CD_XCG > 0
assert s(CD_PRESS, 1) == "65.4" and s(CD_PRESS, 0) == "65" and s(CD_PRESS / G, 1) == "6.7"
assert s(29.4 / 0.45, 1) == "65.3"                                            # from the printed torque
assert s((CD_M * CD_X - CD_D * CD_XD), 2) == "3.00"
# a second full drawer of 15 kg out as well, with its cg 0.30 m in front, and the cabinet 15 kg lighter
assert CD_M * CD_X - 15 * CD_X - 2 * CD_D * CD_XD < 0                          # it would tip

# ------------------------------------------------------------------------------------------- exr:trq-tip-or-slide
TS_W, TS_H, TS_M = 0.60, 0.90, 50.0
TS_MU, TS_MU2 = 0.50, 0.20
TS_FG = TS_M * G
TS_SLIDE = TS_MU * TS_FG
TS_TIP_TOP = TS_FG * (TS_W / 2) / TS_H
TS_HSTAR = TS_W / (2 * TS_MU)               # tip above, slide below
TS_HSTAR2 = TS_W / (2 * TS_MU2)
assert s(TS_FG, 1) == "490.5" and s(TS_SLIDE, 0) == "245" and s(TS_TIP_TOP, 0) == "164"
assert s(TS_TIP_TOP, 1) == "163.5" and TS_TIP_TOP < TS_SLIDE
assert s(TS_FG * TS_W / 2, 1) == "147.2" and s(TS_HSTAR, 2) == "0.60"
assert abs(TS_FG * (TS_W / 2) / TS_HSTAR - TS_SLIDE) < 1e-9
assert s(TS_MU2 * TS_FG, 1) == "98.1" and s(TS_HSTAR2, 1) == "1.5" and TS_HSTAR2 > TS_H

# ------------------------------------------------------------------------------------------- exr:trq-coach-tilt
CT_TRACK, CT_H, CT_H_ROOF, CT_TEST = 2.1, 1.25, 1.55, 35.0
CT_A = atand(CT_TRACK / 2 / CT_H)
CT_HMAX = CT_TRACK / 2 / tand(CT_TEST)
CT_A_ROOF = atand(CT_TRACK / 2 / CT_H_ROOF)
assert s(CT_TRACK / 2 / CT_H, 2) == "0.84" and s(CT_A, 1) == "40.0" and CT_A > CT_TEST
assert s(tand(CT_TEST), 3) == "0.700" and s(CT_HMAX, 2) == "1.50"
assert s(CT_TRACK / 2 / CT_H_ROOF, 3) == "0.677" and s(CT_A_ROOF, 1) == "34.1" and CT_A_ROOF < CT_TEST

# ------------------------------------------------------------------------------------------- exr:trq-ruler-data
# simulated: a bare ruler 0.320 m long on a sheet of card, mu_s about 0.30 with a spread of about 0.01; the foot moved
# out in steps of 2 mm; d and h read to 1 mm at the last place where the ruler stood
RD_L, RD_F, RD_F2 = 0.320, 0.500, 0.650
RD = ((16.2, 27.6), (16.6, 27.4), (16.4, 27.5), (16.0, 27.7), (16.8, 27.2))   # d, h in cm
for d, h in RD:
    assert abs(math.hypot(d, h) - 100 * RD_L) < 0.1                            # h^2 + d^2 close to L^2
    assert abs(h - math.sqrt((100 * RD_L) ** 2 - d * d)) < 0.05
RD_MU = tuple(float(s(RD_F * d / h, 3)) for d, h in RD)
assert RD_MU == (0.293, 0.303, 0.298, 0.289, 0.309)
RD_MEAN = sum(RD_MU) / 5
RD_HALF = (max(RD_MU) - min(RD_MU)) / 2
assert s(sum(RD_MU), 3) == "1.492" and s(RD_MEAN, 4) == "0.2984" and s(RD_HALF, 3) == "0.010"
assert s(RD_MEAN, 2) == "0.30" and s(RD_HALF, 2) == "0.01"
assert s(atand(27.7 / 16.0), 1) == "60.0" and s(atand(27.2 / 16.8), 1) == "58.3"
RD_TH2 = atand(RD_F2 / RD_MEAN)
RD_D2 = 100 * RD_L * cosd(RD_TH2)
RD_H2 = 100 * RD_L * sind(RD_TH2)
assert s(RD_F2 / RD_MEAN, 2) == "2.18" and s(RD_TH2, 1) == "65.3" and s(RD_D2, 1) == "13.4" and s(RD_H2, 1) == "29.1"
assert s(atand(RD_F2 / 0.30), 1) == "65.2"                                    # with the rounded 0.30
assert s(atand(RD_F / RD_MEAN), 1) == "59.2"                                  # the bare ruler, for comparison

# ------------------------------------------------------------------------------------------- exr:trq-mis-shallow
MS_MU = 0.25
MS_A = (62.0, 78.0)
assert s(mu_least(MS_A[0]), 3) == "0.266" and s(mu_least(MS_A[1]), 3) == "0.106"
assert mu_least(MS_A[0]) > MS_MU > mu_least(MS_A[1])
assert s(theta_least(MS_MU), 1) == "63.4" and s(tand(62), 3) == "1.881" and s(tand(78), 3) == "4.705"

# ------------------------------------------------------------------------------------------- exr:trq-mis-spanner
SN_NEED, SN_R, SN_F, SN_R2 = 90.0, 0.30, 250.0, 0.50
assert s(SN_F * SN_R, 0) == "75" and SN_F * SN_R < SN_NEED
assert s(SN_NEED / SN_R, 0) == "300" and s(SN_NEED / SN_R2, 0) == "180" and s(SN_F * SN_R2, 0) == "125"

# ------------------------------------------------------------------------------------------- check answers (W4, W5)
CHK = {
    "ladder 1": mu_least(60),                                                 # 0.29
    "ladder 3": theta_least(0.40),                                            # 51 degrees
    "stability 1": atand(0.30 / 0.60),                                        # 27 degrees
    "stability 3": 30 * G * 0.25 / 1.5,                                       # 49 N
    "lab 1": 0.180 / (2 * 0.250),                                             # 0.36
    "lab 3": atand(0.62 / 0.40),                                              # 57 degrees
    "lab 5": (sum((0.41, 0.37, 0.43, 0.40, 0.39)) / 5, (0.43 - 0.37) / 2),     # 0.40 +- 0.03
}
assert s(CHK["ladder 1"], 3) == "0.289" and s(CHK["ladder 3"], 1) == "51.3" and s(1 / (2 * 0.40), 2) == "1.25"
assert s(CHK["stability 1"], 1) == "26.6" and s(CHK["stability 3"], 2) == "49.05"
assert s(CHK["lab 1"], 2) == "0.36" and s(CHK["lab 3"], 1) == "57.2" and s(0.62 / 0.40, 2) == "1.55"
assert s(CHK["lab 5"][0], 2) == "0.40" and s(CHK["lab 5"][1], 2) == "0.03"
# the climber of ex:trq-ladder-climber, again (the answer to chk:trq-ladder 5)
_c = [(15 * 2.0 + 75 * d) / (90 * 4.0 * tand(75)) for d in (1.0, 3.0, 4.0)]
assert [s(x, 3) for x in _c] == ["0.078", "0.190", "0.246"]

if __name__ == "__main__":
    print(f"ladder angle: least {theta_least(LA_MU):.2f} deg; at 65 deg {mu_least(LA_TH):.4f}; wet {theta_least(LA_MU_WET):.2f} deg")
    print(f"painter: F_N {LP_FN:.2f} N, F_W = F_fs {LP_FW:.2f} N, mu {LP_MUMIN:.4f}; with 0.25 up to {LP_DMAX:.3f} m")
    print(f"rough wall: tan {RW_TAN:.3f}, {RW_TH:.2f} deg (smooth {RW_TH0:.2f})")
    print(f"stance: {[round(a, 2) for a in ST_A]} deg")
    print(f"cabinet: {CD_T1:.2f} {CD_T2:.2f} net {CD_NET:.2f} N m; cg {CD_XCG:.4f} m behind; press {CD_PRESS:.2f} N")
    print(f"crate: slide {TS_SLIDE:.2f} N, tip at top {TS_TIP_TOP:.2f} N, h* {TS_HSTAR:.2f} m ({TS_HSTAR2:.2f} on 0.20)")
    print(f"coach: {CT_A:.2f} deg, H max {CT_HMAX:.3f} m, roof {CT_A_ROOF:.2f} deg")
    print(f"ruler: mu {RD_MU} mean {RD_MEAN:.4f} half {RD_HALF:.4f}; f 0.65: {RD_TH2:.2f} deg, d {RD_D2:.2f} cm, h {RD_H2:.2f} cm")
    print(f"shallow: 62 {mu_least(62):.4f}, 78 {mu_least(78):.4f}, least {theta_least(MS_MU):.2f} deg")
    print("checks:", {k: (round(v, 4) if isinstance(v, float) else tuple(round(x, 3) for x in v)) for k, v in CHK.items()})
