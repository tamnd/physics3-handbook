"""S14, Chapter 10, the problems and the solutions (part W3): the numbers of exercises.md and solutions.md, shared by
the figures s14-10-exr-... Every body, slope and reading is made up for the problems, except the coefficients of the
table of sec:frc-friction (Table 6.1 of OpenStax University Physics 1, ling2016). Run this file to print
every number that the problems and the solutions give; each assert holds the printed digits.
g is \\const{g}, 9.81 m/s^2.

ICE (exr:frc-ice): a boy of 50 kg in ordinary shoes, pushed in the back with a level push; shoes on wood mu_s = 0.9,
shoes on ice mu_s = 0.1 and mu_k = 0.05 (the table). Pushes of 30 N and 60 N on the ice.
PROBE (exr:frc-probe): a wooden block with loads, 0.50 to 2.00 kg, pushed along a level wooden table with a force
probe; the push at the start and the steady push for each load; then 1.00 kg on the narrow side of the block.
BROOM (exr:frc-broom, fig:frc-exr-broom): a box of 15 kg on a level floor, mu_s = 0.40, mu_k = 0.30. (a) A broom
pushes on it with 50 N along the floor and 30 N down. (b) A hand pulls a handle with 50 N forward and 30 N up.
CHAIR (exr:frc-wheelchair, fig:frc-exr-ramp): a ramp that rises 0.50 m over a base of 6.0 m; a wheelchair with its
rider, 100 kg; an old ramp at the same door rises 0.50 m over 3.0 m.
PARK (exr:frc-parked-car): a car of 1200 kg parked on a street that rises 1.0 m for each 5.0 m along the level; ice
with mu_s = 0.15.
SLIDE (exr:frc-slide, fig:frc-exr-slide): a straight slide L = 3.4 m, h = 1.6 m, d = 3.0 m; a child from rest
reaches the bottom in 1.70 s; on a waxed sack mu_k = 0.10.
VAN (exr:frc-van, fig:frc-exr-van): a plank L = 2.0 m up to the floor of a van 0.80 m high; a wooden box of 50 kg,
mu_s = 0.5 and mu_k = 0.3 (wood on wood, the table); the box moves up at 0.50 m/s when the worker lets go.
BIKE (exr:frc-bike): a bicycle at 9.0 m/s stops in 7.5 m on a dry level road; a wet road with a coefficient of 0.30.
SKID (exr:frc-skid, fig:frc-exr-skid): skid marks of 32 m on a level dry concrete road, mu_k = 0.7 (0.6 to 0.8),
mu_s = 1.0 with ABS; a speed limit of 50 km/h.
HILL (exr:frc-downhill, fig:frc-exr-downhill): a road that drops 1.0 m for each 10 m along the level, mu_s = 0.70, a
car at 20 m/s; ice with mu_s = 0.10.
DRIVE (exr:frc-drive): a car of 1500 kg, rear-wheel drive, the rear wheels carry 55 % of the weight while it speeds
up, mu_s = 1.0 (dry) and 0.5 (wet), 100 km/h.
PHONE (exr:frc-lab-phone): five slips of a phone on a shelf of L = 0.800 m; each h is read 16 mm too large.
"""

import math

G = 9.81                 # m/s^2, \const{g}


def f(x, d):
    return f"{x:.{d}f}"


# ------------------------------------------------------------------------------------------------ level floor
ICE_M = 50.0
ICE_FG = ICE_M * G
ICE_WOOD = 0.9 * ICE_FG
ICE_LIM = 0.1 * ICE_FG
ICE_KIN = 0.05 * ICE_FG
ICE_A = (60.0 - ICE_KIN) / ICE_M
assert (f(ICE_FG, 1), f(ICE_WOOD, 2), f(ICE_LIM, 2), f(ICE_KIN, 3), f(60 - ICE_KIN, 3), f(ICE_A, 4)) == \
    ("490.5", "441.45", "49.05", "24.525", "35.475", "0.7095")

PR_M = (0.50, 1.00, 1.50, 2.00)
PR_START = (2.6, 4.8, 7.5, 9.9)
PR_STEADY = (1.4, 3.0, 4.4, 5.8)
PR_FN = [m * G for m in PR_M]
PR_MUS = [F / N for F, N in zip(PR_START, PR_FN)]
PR_MUK = [F / N for F, N in zip(PR_STEADY, PR_FN)]
PR_SIDE = (4.9 / G, 2.9 / G)          # the block on its narrow side, 1.00 kg
assert [f(x, 3) for x in PR_FN] == ["4.905", "9.810", "14.715", "19.620"]
assert [f(x, 3) for x in PR_MUS] == ["0.530", "0.489", "0.510", "0.505"]
assert [f(x, 3) for x in PR_MUK] == ["0.285", "0.306", "0.299", "0.296"]
assert (f(sum(PR_MUS) / 4, 4), f((max(PR_MUS) - min(PR_MUS)) / 2, 4)) == ("0.5084", "0.0204")
assert (f(sum(PR_MUK) / 4, 4), f((max(PR_MUK) - min(PR_MUK)) / 2, 4)) == ("0.2965", "0.0102")
assert (f(2.034 / 4, 4), f((0.530 - 0.489) / 2, 4), f(1.186 / 4, 4), f((0.306 - 0.285) / 2, 4)) == \
    ("0.5085", "0.0205", "0.2965", "0.0105")
assert (f(PR_SIDE[0], 3), f(PR_SIDE[1], 3)) == ("0.499", "0.296")

BR_M, BR_MUS, BR_MUK, BR_ALONG, BR_UPDOWN = 15.0, 0.40, 0.30, 50.0, 30.0
BR_FG = BR_M * G
BR_FN_A = BR_FG + BR_UPDOWN
BR_LIM_A = BR_MUS * BR_FN_A
BR_FN_B = BR_FG - BR_UPDOWN
BR_LIM_B = BR_MUS * BR_FN_B
BR_KIN_B = BR_MUK * BR_FN_B
BR_A_B = (BR_ALONG - BR_KIN_B) / BR_M
assert BR_LIM_A > BR_ALONG > BR_LIM_B
assert (f(BR_FG, 2), f(BR_FN_A, 2), f(BR_LIM_A, 2), f(BR_FN_B, 2), f(BR_LIM_B, 2), f(BR_KIN_B, 3),
        f(BR_ALONG - BR_KIN_B, 3), f(BR_A_B, 4)) == \
    ("147.15", "177.15", "70.86", "117.15", "46.86", "35.145", "14.855", "0.9903")

# ------------------------------------------------------------------------------------------------ the weight on a slope
CH_H, CH_D, CH_M, CH_D2 = 0.50, 6.0, 100.0, 3.0
CH_L = math.hypot(CH_H, CH_D)
CH_FG = CH_M * G
CH_PAR = CH_FG * CH_H / CH_L
CH_PERP = CH_FG * CH_D / CH_L
CH_L2 = math.hypot(CH_H, CH_D2)
CH_PAR2 = CH_FG * CH_H / CH_L2
assert (f(CH_L, 4), f(CH_PAR, 2), f(CH_PERP, 1), f(math.hypot(CH_PAR, CH_PERP), 3)) == \
    ("6.0208", "81.47", "977.6", "981.000")
assert (f(math.hypot(81.5, 978), 1), f(CH_L2, 4), f(CH_PAR2, 2), f(CH_PAR2 / CH_PAR, 3)) == \
    ("981.4", "3.0414", "161.28", "1.980")
assert f(81.47 / 981, 4) == "0.0830" and f(CH_H / CH_L, 4) == "0.0830"

# ------------------------------------------------------------------------------------------------ a body on a slope
PK_M, PK_H, PK_D, PK_ICE = 1200.0, 1.0, 5.0, 0.15
PK_L = math.hypot(PK_H, PK_D)
PK_FG = PK_M * G
PK_PAR = PK_FG * PK_H / PK_L
PK_PERP = PK_FG * PK_D / PK_L
PK_ICE_LIM = PK_ICE * PK_PERP
assert (f(PK_L, 4), f(PK_FG, 0), f(PK_PAR, 1), f(PK_PERP, 1), f(PK_H / PK_D, 2), f(PK_ICE_LIM, 1)) == \
    ("5.0990", "11772", "2308.7", "11543.4", "0.20", "1731.5")

SL_L, SL_H, SL_D, SL_T, SL_WAX = 3.4, 1.6, 3.0, 1.70, 0.10
assert abs(SL_H ** 2 + SL_D ** 2 - SL_L ** 2) < 1e-12
SL_A = 2 * SL_L / SL_T ** 2
SL_V = SL_A * SL_T
SL_MUK = (SL_H - SL_A * SL_L / G) / SL_D
SL_A2 = G * (SL_H - SL_WAX * SL_D) / SL_L
SL_T2 = math.sqrt(2 * SL_L / SL_A2)
SL_V2 = SL_A2 * SL_T2
assert (f(SL_A, 5), f(SL_V, 2), f(SL_A * SL_L / G, 5), f(SL_MUK, 4), f(SL_A2, 5), f(SL_T2, 4), f(SL_V2, 3)) == \
    ("2.35294", "4.00", "0.81549", "0.2615", "3.75088", "1.3464", "5.050")
assert f(G * SL_H / SL_L, 3) == "4.616"

VAN_L, VAN_H, VAN_M, VAN_MUS, VAN_MUK, VAN_V = 2.0, 0.80, 50.0, 0.5, 0.3, 0.50
VAN_D = math.sqrt(VAN_L ** 2 - VAN_H ** 2)
VAN_FG = VAN_M * G
VAN_PAR = VAN_FG * VAN_H / VAN_L
VAN_PERP = VAN_FG * VAN_D / VAN_L
VAN_FK = VAN_MUK * VAN_PERP
VAN_LIM = VAN_MUS * VAN_PERP
VAN_UP = VAN_PAR + VAN_FK
VAN_DEC = VAN_UP / VAN_M
VAN_X = VAN_V ** 2 / (2 * VAN_DEC)
VAN_DOWN = VAN_PAR - VAN_FK
assert VAN_PAR < VAN_LIM and VAN_H / VAN_D < VAN_MUS and VAN_H / VAN_D > VAN_MUK
assert (f(VAN_D, 4), f(VAN_FG, 1), f(VAN_PAR, 1), f(VAN_PERP, 2), f(VAN_FK, 1), f(VAN_LIM, 1), f(VAN_UP, 1),
        f(VAN_DEC, 2), f(VAN_X * 100, 1), f(VAN_DOWN, 1), f(VAN_H / VAN_D, 3)) == \
    ("1.8330", "490.5", "196.2", "449.55", "134.9", "224.8", "331.1", "6.62", "1.9", "61.3", "0.436")

# ------------------------------------------------------------------------------------------------ the road
BK_V, BK_X, BK_WET = 9.0, 7.5, 0.30
BK_A = BK_V ** 2 / (2 * BK_X)
BK_MU = BK_A / G
BK_X2 = BK_V ** 2 / (2 * BK_WET * G)
BK_T, BK_T2 = BK_V / BK_A, BK_V / (BK_WET * G)
assert (f(BK_A, 2), f(BK_MU, 3), f(BK_WET * G, 3), f(BK_X2, 2), f(BK_T, 3), f(BK_T2, 3)) == \
    ("5.40", "0.550", "2.943", "13.76", "1.667", "3.058")

SK_X, SK_MUK, SK_MUS, SK_LIMIT = 32.0, 0.7, 1.0, 50.0
SK_A = SK_MUK * G
SK_V = math.sqrt(2 * SK_A * SK_X)
SK_RANGE = [math.sqrt(2 * mu * G * SK_X) for mu in (0.6, 0.8)]
SK_ABS = SK_V ** 2 / (2 * SK_MUS * G)
assert (f(SK_A, 3), f(SK_V, 2), f(SK_V * 3.6, 1), f(SK_LIMIT / 3.6, 1), f(SK_RANGE[0], 2), f(SK_RANGE[0] * 3.6, 1),
        f(SK_RANGE[1], 2), f(SK_RANGE[1] * 3.6, 1), f(SK_ABS, 1), f(SK_X - SK_ABS, 1)) == \
    ("6.867", "20.96", "75.5", "13.9", "19.41", "69.9", "22.41", "80.7", "22.4", "9.6")

HL_H, HL_D, HL_MU, HL_V, HL_ICE = 1.0, 10.0, 0.70, 20.0, 0.10
HL_L = math.hypot(HL_H, HL_D)
HL_A = G * (HL_MU * HL_D - HL_H) / HL_L
HL_X = HL_V ** 2 / (2 * HL_A)
HL_A0 = HL_MU * G
HL_X0 = HL_V ** 2 / (2 * HL_A0)
assert (f(HL_L, 4), f(HL_A, 3), f(HL_X, 1), f(HL_A0, 3), f(HL_X0, 1), f(HL_X / HL_X0, 3)) == \
    ("10.0499", "5.857", "34.1", "6.867", "29.1", "1.172")
assert abs(G * (HL_ICE * HL_D - HL_H) / HL_L) < 1e-12

DR_M, DR_SHARE, DR_MU, DR_WET, DR_V = 1500.0, 0.55, 1.0, 0.5, 100 / 3.6
DR_F = DR_SHARE * DR_M * G * DR_MU
DR_A2 = DR_F / DR_M
DR_T2 = DR_V / DR_A2
DR_A4 = DR_MU * G
DR_T4 = DR_V / DR_A4
assert (f(DR_V, 2), f(DR_M * G, 0), f(DR_F, 0), f(DR_A2, 3), f(DR_T2, 2), f(DR_A4, 2), f(DR_T4, 2),
        f(DR_T2 / DR_WET, 1), f(DR_T4 / DR_WET, 2)) == \
    ("27.78", "14715", "8093", "5.396", "5.15", "9.81", "2.83", "10.3", "5.66")

# ------------------------------------------------------------------------------------------------ the lab
PH_L, PH_OFF = 0.800, 0.016
PH_H = (0.374, 0.381, 0.366, 0.386, 0.377)


def lab(hs, L=PH_L):
    """d, h/d for each slip, the mean, half the range."""
    ds = [math.sqrt(L * L - h * h) for h in hs]
    r = [h / d for h, d in zip(hs, ds)]
    return ds, r, sum(r) / len(r), (max(r) - min(r)) / 2


PH_D, PH_R, PH_MEAN, PH_HALF = lab(PH_H)
PH_H2 = tuple(round(h - PH_OFF, 3) for h in PH_H)
PH_D2, PH_R2, PH_MEAN2, PH_HALF2 = lab(PH_H2)
assert [f(x, 3) for x in PH_D] == ["0.707", "0.703", "0.711", "0.701", "0.706"]
assert [f(x, 3) for x in PH_R] == ["0.529", "0.542", "0.515", "0.551", "0.534"]
assert (f(sum(round(x, 3) for x in PH_R), 3), f(PH_MEAN, 3), f(PH_HALF, 4)) == ("2.671", "0.534", "0.0182")
assert PH_H2 == (0.358, 0.365, 0.350, 0.370, 0.361)
assert [f(x, 3) for x in PH_D2] == ["0.715", "0.712", "0.719", "0.709", "0.714"]
assert [f(x, 3) for x in PH_R2] == ["0.500", "0.513", "0.487", "0.522", "0.506"]
assert (f(sum(round(x, 3) for x in PH_R2), 3), f(PH_MEAN2, 3), f(PH_HALF2, 4)) == ("2.528", "0.505", "0.0176")
assert f(2.671 / 5, 3) == "0.534" and f(2.528 / 5, 3) == "0.506" and f((0.551 - 0.515) / 2, 3) == "0.018"
assert f((0.522 - 0.487) / 2, 4) == "0.0175" and 0.35 + 0.02 < 0.40 < 0.51 - 0.02
# a tape reading of d would fail the check of step 4: the wrong h with the true d gives 0.807 m, not 0.800 m
assert f(math.hypot(PH_H[0], PH_D2[0]), 3) == "0.807"

# ------------------------------------------------------------------------------------------------ check yourself
# chk:frc-ready, chk:frc-friction, chk:frc-slope-parts, chk:frc-on-a-slope, chk:frc-roads, chk:frc-tilt-lab
assert (f(5.0 * G, 2), f(3.0 / 2.0, 1), f(math.hypot(0.60, 0.80), 2)) == ("49.05", "1.5", "1.00")
assert (f(0.6 * 20 * G, 2), f(0.4 * 20 * G, 2)) == ("117.72", "78.48")
assert (f(math.sqrt(5.0 ** 2 - 3.0 ** 2), 1), f(50 * 3.0 / 5.0, 1), f(50 * 4.0 / 5.0, 1)) == ("4.0", "30.0", "40.0")
assert (f(10 * 0.60, 1), f(10 * 0.80, 1), f(0.30 / 0.60, 2), f(0.60 / 0.80, 2)) == ("6.0", "8.0", "0.50", "0.75")
assert (f(2 * 5.0, 1), f(5.0 / G, 3), f(0.8 / 0.4, 1)) == ("10.0", "0.510", "2.0")
TL = (0.52, 0.55, 0.49, 0.53, 0.51)
assert (f(math.hypot(0.400, 0.916), 4), f(0.400 / 0.916, 4), f(sum(TL) / 5, 3), f((max(TL) - min(TL)) / 2, 3),
        f(math.hypot(0.35, 0.90), 4)) == ("0.9995", "0.4367", "0.520", "0.030", "0.9657")
CLAIM_PARK = 1.0 * 1200 * G          # exr:frc-claims (b): mu_s m g of a parked car, which is not the friction
assert f(CLAIM_PARK, 0) == "11772"


# ------------------------------------------------------------------------------------------------ drawing helper
def car_on(c, s, mid, w=4.2, h=1.6, facing=1, fill="muted!30"):
    """The car of _s14_08a.car_side (the same outline, wheels and window) standing on the Slope s, with its middle
    `mid` along the slope and its front up the slope (facing=1) or down it (facing=-1). phb is imported here, so
    that the numbers above run without it. Gives back the middle of the roof."""
    from phb.figlib import style

    def P(x, y):
        return tuple(s.at(mid + facing * (x - w / 2), y))

    yb = 0.1 * w
    body = [(0, yb), (w, yb), (w, yb + 0.45 * h), (0.78 * w, yb + 0.55 * h), (0.62 * w, yb + h), (0.22 * w, yb + h),
            (0.08 * w, yb + 0.55 * h), (0, yb + 0.5 * h)]
    c.path([P(*q) for q in body], color="ink", width=style.VECTOR, closed=True, fill=fill)
    win = [(0.27 * w, yb + 0.58 * h), (0.27 * w, yb + 0.9 * h), (0.58 * w, yb + 0.9 * h), (0.68 * w, yb + 0.58 * h)]
    c.path([P(*q) for q in win], color="ink", width=style.CTRL, closed=True, fill="white")
    for x in (0.22 * w, 0.78 * w):
        c.circle(P(x, 0.1 * w), 0.1 * w, color="ink", width=style.VECTOR, fill="ink!70")
    return P(0.42 * w, yb + h)


if __name__ == "__main__":
    print(f"ice: F_g {ICE_FG} N, wood limit {ICE_WOOD:.2f} N, ice limit {ICE_LIM:.2f} N, kinetic {ICE_KIN:.3f} N, "
          f"a {ICE_A:.4f} m/s^2")
    print(f"broom: F_g {BR_FG:.2f}; push down F_N {BR_FN_A:.2f} limit {BR_LIM_A:.2f}; pull up F_N {BR_FN_B:.2f} "
          f"limit {BR_LIM_B:.2f} kinetic {BR_KIN_B:.3f} a {BR_A_B:.4f}")
    print(f"chair: L {CH_L:.4f} F_par {CH_PAR:.3f} F_perp {CH_PERP:.3f} check {math.hypot(CH_PAR, CH_PERP):.3f}; "
          f"old L {CH_L2:.4f} F_par {CH_PAR2:.3f} ratio {CH_PAR2 / CH_PAR:.4f}")
    print(f"park: L {PK_L:.4f} F_g {PK_FG:.1f} F_par {PK_PAR:.2f} F_perp {PK_PERP:.2f} ice limit {PK_ICE_LIM:.2f}")
    print(f"slide: a {SL_A:.5f} v {SL_V:.3f} mu_k {SL_MUK:.5f}; waxed a {SL_A2:.5f} t {SL_T2:.4f} v {SL_V2:.3f}")
    print(f"van: d {VAN_D:.4f} F_par {VAN_PAR:.3f} F_perp {VAN_PERP:.3f} F_k {VAN_FK:.3f} limit {VAN_LIM:.3f} "
          f"push up {VAN_UP:.3f} dec {VAN_DEC:.4f} x {VAN_X:.5f} m hold {VAN_DOWN:.3f} h/d {VAN_H / VAN_D:.4f}")
    print(f"bike: a {BK_A:.3f} mu {BK_MU:.4f} wet x {BK_X2:.3f} t {BK_T:.4f} wet t {BK_T2:.4f}")
    print(f"skid: a {SK_A:.3f} v {SK_V:.3f} m/s = {SK_V * 3.6:.2f} km/h; range {[round(v, 3) for v in SK_RANGE]} "
          f"= {[round(v * 3.6, 2) for v in SK_RANGE]} km/h; ABS {SK_ABS:.3f} m")
    print("probe F_N", [round(x, 3) for x in PR_FN], "mu_s", [round(x, 4) for x in PR_MUS], "mu_k",
          [round(x, 4) for x in PR_MUK], f"means {sum(PR_MUS) / 4:.4f} {sum(PR_MUK) / 4:.4f},",
          f"side {PR_SIDE[0]:.4f} {PR_SIDE[1]:.4f}")
    print(f"hill: L {HL_L:.4f} a {HL_A:.4f} x {HL_X:.3f}; level a {HL_A0:.4f} x {HL_X0:.3f}")
    print(f"drive: F {DR_F:.2f} N a2 {DR_A2:.4f} t2 {DR_T2:.3f} a4 {DR_A4} t4 {DR_T4:.3f}; wet t2 {DR_T2 / DR_WET:.3f} "
          f"t4 {DR_T4 / DR_WET:.3f}")
    print("phone d", [round(x, 4) for x in PH_D], "h/d", [round(x, 4) for x in PH_R], f"mean {PH_MEAN:.4f} "
          f"half {PH_HALF:.4f}")
    print("corrected h", PH_H2, "d", [round(x, 4) for x in PH_D2], "h/d", [round(x, 4) for x in PH_R2],
          f"mean {PH_MEAN2:.4f} half {PH_HALF2:.4f}")
