"""S14, Chapter 7, the problems and the solutions (part W3): the numbers of exercises.md and solutions.md, shared by
the figures s14-07-exr-... Every value is made up for the problems, except Bolt's split times (Graubner and Nixdorf
2011, data/S14/berlin-2009-100m), the pull, range and accuracy of SLAMMD (nlsp2026) and the lab readings of
exr:snd-lab-two-bands, which are SIMULATED. Run this file to print every number that the problems and the solutions
give; each assert holds the printed digits.

WAGON (exr:snd-wagon): 12 kg at 0.40 m/s^2 under one steady pull; twice the pull, a brother of 12 kg, the pull 4.8 N.
CARTS (exr:snd-two-carts, fig:snd-exr-two-carts): lines through the origin, cart P 2.5 m/s^2 and cart Q 0.83 m/s^2
for each newton (0.40 kg and 1.20 kg); at 0.60 N they give 1.5 and 0.50 m/s^2.
SAIL (exr:snd-sailboard, fig:snd-exr-sailboard): 90 kg, the push of the wind 240 N, the drag of the water 150 N;
then the wind drops to 60 N.
BAG (exr:snd-cargo-bag): 8.0 N for 0.60 s gives 0.40 m/s, then 0.25 m/s to a second bag.
SLAMMD (exr:snd-slammd-range): 23.3 N on 41 kg and on 109 kg; 75 kg known to 0.23 kg; a force 1 % off.
BIKE (exr:snd-cyclist, fig:snd-exr-cyclist): 85 kg from 4.0 to 7.0 m/s in 5.0 s, the drag of the air 12 N and the
rolling resistance 6.0 N.
CRANE (exr:snd-crane, fig:snd-exr-crane): 500 kg, the weight 4.91 kN, the pull of the cable 5.41 kN; a cable that
breaks above 6.0 kN.
BOLT (exr:snd-bolt-mid): the mean speed of 10 to 20 m and of 50 to 60 m, at the middle of their times.
PLANE (exr:snd-takeoff, an estimate): 70 t from rest to 75 m/s in 35 s; a passenger of 75 kg.
STEP (exr:snd-step-push, fig:snd-exr-step-push): a cart of 0.50 kg with no friction, the net force 1.0, 0.50, 0 and
-1.0 N in four steps of 1.0 s.
TWO (exr:snd-lab-two-bands, SIMULATED): the lab of sec:snd-cart-lab with two bands side by side, the pull 2.40 N, the
moving masses of the section, three runs each with a scatter of 4 % of the level and 0.011 m/s^2 of the phone,
rounded to 0.01 m/s^2; numpy default_rng(717). The text gives the mean of the three runs of each mass.
CARPET (exr:snd-lab-carpet): a line a = F/m - c with F = 1.15 N and c = 0.30 m/s^2.
TROLLEY (exr:snd-trolley, fig:snd-exr-trolley): 30 kg, 0 to 1.2 m/s in 2.0 s, steady to 6.0 s, back to 0 at 8.0 s,
the rolling resistance 6.0 N while it moves.
MOON (exr:snd-moon-crate): 60 kg, its weight 589 N on the Earth and 97 N on the Moon, a level push of 30 N.
"""

import csv
import os

import numpy as np

G = 9.81          # m/s^2, \const{g}
G_MOON = 1.62     # m/s^2, the value of sec:ffa-air


def f(x, d):
    return f"{x:.{d}f}"


# ------------------------------------------------------------------------------------------------ pull and mass
WAGON_M, WAGON_A, BROTHER = 12.0, 0.40, 12.0
WAGON_F = WAGON_M * WAGON_A
assert (f(2 * WAGON_A, 2), f(WAGON_A * WAGON_M / (WAGON_M + BROTHER), 2), f(WAGON_F, 1)) == ("0.80", "0.20", "4.8")

CARTS_F = 0.60
CARTS_A = {"P": 1.5, "Q": 0.50}
CARTS_K = {k: a / CARTS_F for k, a in CARTS_A.items()}             # m/s^2 for each newton, 1/m
CARTS_M = {k: 1 / s for k, s in CARTS_K.items()}
assert (f(CARTS_K["P"], 1), f(CARTS_K["Q"], 2), f(CARTS_M["P"], 2), f(CARTS_M["Q"], 2)) == ("2.5", "0.83", "0.40", "1.20")
CARTS_ADD = CARTS_M["Q"] - CARTS_M["P"]
CARTS_AP3 = 0.30 / CARTS_M["P"]                                     # P under 0.30 N
CARTS_FQ = CARTS_M["Q"] * CARTS_AP3                                 # the pull that gives Q the same
assert (f(CARTS_ADD, 2), f(CARTS_AP3, 2), f(CARTS_FQ, 2)) == ("0.80", "0.75", "0.90")

# ------------------------------------------------------------------------------------------------ the law, the newton
UNITS_F, UNITS_M = 2.5e3, 1.25e3
assert f(UNITS_F / UNITS_M, 1) == "2.0"

SAIL_M, SAIL_WIND, SAIL_DRAG, SAIL_WIND2 = 90.0, 240.0, 150.0, 60.0
SAIL_A1 = (SAIL_WIND - SAIL_DRAG) / SAIL_M
SAIL_A2 = (SAIL_WIND2 - SAIL_DRAG) / SAIL_M
assert (f(SAIL_WIND - SAIL_DRAG, 0), f(SAIL_A1, 1), f(SAIL_WIND2 - SAIL_DRAG, 0), f(SAIL_A2, 1)) == \
    ("90", "1.0", "-90", "-1.0")

# ------------------------------------------------------------------------------------------------ mass
BAG_F, BAG_T, BAG_DV1, BAG_DV2 = 8.0, 0.60, 0.40, 0.25
BAG_A1, BAG_A2 = BAG_DV1 / BAG_T, BAG_DV2 / BAG_T
BAG_M1, BAG_M2 = BAG_F / BAG_A1, BAG_F / BAG_A2
assert (f(BAG_A1, 3), f(BAG_M1, 1), f(BAG_A2, 3), f(BAG_M2, 1)) == ("0.667", "12.0", "0.417", "19.2")
assert f(BAG_F * BAG_T / BAG_DV1, 0) == "12" and f(BAG_F * BAG_T / BAG_DV2, 1) == "19.2"

SLAMMD_F, SLAMMD_LO, SLAMMD_HI, SLAMMD_M, SLAMMD_DM = 23.3, 41.0, 109.0, 75.0, 0.23
SL_AHI, SL_ALO, SL_A75 = SLAMMD_F / SLAMMD_LO, SLAMMD_F / SLAMMD_HI, SLAMMD_F / SLAMMD_M
SL_FRAC = SLAMMD_DM / SLAMMD_M
SL_DA = SL_FRAC * SL_A75
assert (f(SL_AHI, 3), f(SL_ALO, 3), f(SL_A75, 3)) == ("0.568", "0.214", "0.311"), (SL_AHI, SL_ALO, SL_A75)
assert (f(100 * SL_FRAC, 2), f(SL_DA, 5), f(100 * 0.23 / 75, 1)) == ("0.31", "0.00095", "0.3")
assert f(0.0031 * 0.311, 5) == "0.00096"         # from the printed 0.31 % and 0.311 m/s^2
assert f(0.01 * SLAMMD_M, 2) == "0.75"
# the device in pounds (nlsp2026): 90 to 240 lb, 0.5 lb, 5.25 lb of force
LB = 0.45359237
assert (f(90 * LB, 0), f(240 * LB, 0), f(0.5 * LB, 2), f(5.25 * LB * 9.80665, 1)) == ("41", "109", "0.23", "23.4")

# ------------------------------------------------------------------------------------------------ the method
BIKE_M, BIKE_V0, BIKE_V1, BIKE_T, BIKE_DRAG, BIKE_ROLL = 85.0, 4.0, 7.0, 5.0, 12.0, 6.0
BIKE_A = (BIKE_V1 - BIKE_V0) / BIKE_T
BIKE_NET = BIKE_M * BIKE_A
BIKE_PUSH = BIKE_NET + BIKE_DRAG + BIKE_ROLL
BIKE_X = 0.5 * (BIKE_V0 + BIKE_V1) * BIKE_T
assert (f(BIKE_A, 2), f(BIKE_NET, 0), f(BIKE_PUSH, 0), f(BIKE_X, 1)) == ("0.60", "51", "69", "27.5")

CRANE_M, CRANE_W, CRANE_T, CRANE_MAX = 500.0, 4.91e3, 5.41e3, 6.0e3
assert f(CRANE_M * G, 0) == "4905" and f(CRANE_M * G / 1e3, 2) == "4.91"
CRANE_A = (CRANE_T - CRANE_W) / CRANE_M
CRANE_T3 = CRANE_W + CRANE_M * (-0.50)
CRANE_AMAX = (CRANE_MAX - CRANE_W) / CRANE_M
assert (f(CRANE_A, 2), f(CRANE_T3, 0), f(CRANE_AMAX, 2)) == ("1.00", "4660", "2.18")

HERE = os.path.dirname(os.path.abspath(__file__))
SPLITS = os.path.join(HERE, "..", "..", "data", "S14", "berlin-2009-100m", "extract", "splits_10m.csv")
with open(SPLITS, newline="") as fh:
    _bolt = next(r for r in csv.DictReader(fh) if r["athlete"] == "Bolt")
BOLT_T = [0.0] + [float(_bolt[f"t{10 * k}_s"]) for k in range(1, 11)]          # at 0, 10, ..., 100 m
assert BOLT_T[1:3] == [1.88, 2.88] and BOLT_T[5:9] == [5.47, 6.29, 7.10, 7.92]
BOLT_M = 94.0
B_V1 = 10.0 / (BOLT_T[2] - BOLT_T[1])                 # 10 to 20 m
B_V2 = 10.0 / (BOLT_T[6] - BOLT_T[5])                 # 50 to 60 m
B_M1 = (BOLT_T[1] + BOLT_T[2]) / 2
B_M2 = (BOLT_T[5] + BOLT_T[6]) / 2
B_A = (B_V2 - B_V1) / (B_M2 - B_M1)
B_F = BOLT_M * B_A
B_LATE = [BOLT_T[k + 1] - BOLT_T[k] for k in (5, 6, 7)]  # 50-60, 60-70, 70-80 m
assert (f(B_V1, 2), f(B_V2, 2), f(B_M1, 2), f(B_M2, 2)) == ("10.00", "12.20", "2.38", "5.88")
assert (f(B_V2 - B_V1, 2), f(B_M2 - B_M1, 2), f(B_A, 2), f(B_F, 0)) == ("2.20", "3.50", "0.63", "59"), (B_A, B_F)
assert f(2.20 / 3.50, 2) == "0.63" and f(94 * 0.63, 0) == "59"          # from the printed values
assert [f(x, 2) for x in B_LATE] == ["0.82", "0.81", "0.82"]
assert f(625 / B_F, 1) == "10.6"
# the uncertainty of the 0.02 s of each split: each mean speed has about v * 0.04 / dt
B_E1, B_E2 = B_V1 * 0.04 / 1.00, B_V2 * 0.04 / 0.82
B_EA = (B_E1 ** 2 + B_E2 ** 2) ** 0.5 / 3.50
assert (f(B_E1, 1), f(B_E2, 1), f(B_EA, 2), f(BOLT_M * B_EA, 0)) == ("0.4", "0.6", "0.20", "19"), (B_E1, B_E2, B_EA)
B_LATE_V = [10.0 / x for x in B_LATE]
assert [f(x, 1) for x in B_LATE_V] == ["12.2", "12.3", "12.2"]

PLANE_M, PLANE_V, PLANE_T, PASS_M = 7.0e4, 75.0, 35.0, 75.0
PLANE_A = PLANE_V / PLANE_T
PLANE_F = PLANE_M * PLANE_A
PASS_F = PASS_M * PLANE_A
assert (f(PLANE_A, 2), f(PLANE_F / 1e3, 0), f(PASS_F, 0)) == ("2.14", "150", "161"), (PLANE_A, PLANE_F, PASS_F)
assert f(PLANE_A / G, 2) == "0.22"
# the range of fair choices: 50 to 90 t, 65 to 85 m/s, 25 to 45 s
_lo, _hi = 5e4 * 65 / 45, 9e4 * 85 / 25
assert (f(_lo / 1e3, 0), f(_hi / 1e3, 0)) == ("72", "306"), (_lo, _hi)

# ------------------------------------------------------------------------------------------------ a changing force
STEP_M = 0.50
STEP_F = [1.0, 0.50, 0.0, -1.0]                      # N, each for 1.0 s from t = 0
STEP_A = [x / STEP_M for x in STEP_F]
STEP_V = [float(v) for v in np.cumsum([a * 1.0 for a in STEP_A])]
assert STEP_A == [2.0, 1.0, 0.0, -2.0] and STEP_V == [2.0, 3.0, 3.0, 1.0]
STEP_STOP = 3.0 + STEP_V[2] / 2.0                    # if the -1.0 N went on
assert STEP_STOP == 4.5


def step_force(t):
    """The net force on the cart of exr:snd-step-push, in newtons, at the time t in seconds (0 to 4 s)."""
    if t < 0 or t >= 4.0:
        return 0.0
    return STEP_F[int(t)]


# ------------------------------------------------------------------------------------------------ the lab (SIMULATED)
TWO_F, TWO_SEED = 2.40, 717
TWO_MASS = [0.812, 1.214, 1.607]                    # the moving masses of sec:snd-cart-lab


def simulate_two_bands():
    rng = np.random.default_rng(TWO_SEED)
    rows = []
    for m in TWO_MASS:
        rows.append([round(float(TWO_F / m * (1 + 0.04 * rng.normal()) + 0.011 * rng.normal()), 2)
                     for _ in range(3)])
    return rows


TWO_READ = simulate_two_bands()
TWO_MEAN = [round(sum(r) / 3, 3) for r in TWO_READ]
TWO_MA = [m * a for m, a in zip(TWO_MASS, TWO_MEAN)]
TWO_MA_MEAN = sum(round(x, 2) for x in TWO_MA) / 3

CARPET_F, CARPET_C = 1.15, 0.30
CARPET_MSTOP = CARPET_F / CARPET_C
assert f(CARPET_MSTOP, 1) == "3.8" and f(CARPET_MSTOP, 2) == "3.83"
CARPET_R = [CARPET_C * m for m in TWO_MASS]           # the backward force on each moving mass
assert [f(x, 2) for x in CARPET_R] == ["0.24", "0.36", "0.48"]

# ------------------------------------------------------------------------------------------------ misconceptions
TROL_M, TROL_V, TROL_ROLL = 30.0, 1.2, 6.0
TROL_TS = [0.0, 2.0, 6.0, 8.0, 9.0]
TROL_VS = [0.0, TROL_V, TROL_V, 0.0, 0.0]
TROL_A = [TROL_V / 2.0, 0.0, -TROL_V / 2.0]
TROL_NET = [TROL_M * a for a in TROL_A]
TROL_PUSH = [x + TROL_ROLL for x in TROL_NET]
assert [f(x, 2) for x in TROL_A] == ["0.60", "0.00", "-0.60"]
assert [f(x, 0) for x in TROL_NET] == ["18", "0", "-18"] and [f(x, 0) for x in TROL_PUSH] == ["24", "6", "-12"]

MOON_M, MOON_PUSH = 60.0, 30.0
assert (f(MOON_M * G, 0), f(MOON_M * G_MOON, 0), f(MOON_PUSH / MOON_M, 2)) == ("589", "97", "0.50")
assert f(589 / 97, 1) == "6.1"

# ------------------------------------------------------------------------------------------------ the check answers
CHK = {
    "ready": (1.2 / 2.0, 0.90 / 3.0, 2.0 * 5.0, 12 - 5),
    "pull": (0.50 * 0.60 / 0.20, 0.80 * 2.0 / 4.0),
    "law": (6.0 / 3.0,),
    "mass": (12 / 3.0,),
    "method": ((80 - 55) / 25, (0 - 20) / 4.0, 1500 * (0 - 20) / 4.0),
    "force": (6.0 / 4.0, 6.0 / 4.0 * 0.50, 900 / 0.43, 0.5 * 0.010 * 900 / 0.43),
    "lab": (1.20 / 0.60,),
}
assert f(0.5 * 0.010 * 2.09e3, 0) == "10" and f(CHK["force"][3], 0) == "10" and f(900 / 0.43, -1 + 1) == "2093"

# ------------------------------------------------------------------------------------------------ as solutions.md prints them
assert f(CARTS_M["Q"], 1) == "1.2" and f(1.2 - 0.40, 2) == "0.80" and f(1.2 * 0.75, 2) == "0.90"
assert (f(BAG_A1, 2), f(BAG_M1, 0), f(BAG_M2, 0), f(12 * 0.40 / 0.25, 0)) == ("0.67", "12", "19", "19")
assert (f(CRANE_T - CRANE_W, 0), f(CRANE_A, 1), f(CRANE_M * -0.50, 0), f(CRANE_MAX - CRANE_W, 0), f(CRANE_AMAX, 1)) == \
    ("500", "1.0", "-250", "1090", "2.2")
assert (f(B_V1, 1), f(B_V2, 1), f(10 / 0.81, 1), f((12.2 - 10.0) / 3.50, 2)) == ("10.0", "12.2", "12.3", "0.63")
assert (f(PLANE_A, 1), f(7e4 * 2.1 / 1e5, 1), f(PLANE_F / 1e5, 1), f(75 * 2.1, -1 + 1)[:2], f(PASS_F, 0)[:2]) == \
    ("2.1", "1.5", "1.5", "15", "16")                # 157.5 and 160.7 N, both 160 N to two figures
assert round(75 * 2.1, -1) == 160 and round(PASS_F, -1) == 160 and round(_lo, -4) == 7e4 and round(_hi, -5) == 3e5
assert TWO_READ == [[3.03, 2.87, 3.07], [1.85, 1.89, 1.94], [1.47, 1.54, 1.49]]
assert [f(x, 3) for x in TWO_MEAN] == ["2.990", "1.893", "1.500"] and [f(x, 2) for x in TWO_MA] == ["2.43", "2.30", "2.41"]
assert (f(TWO_MA_MEAN, 2), f(2.38 / 1.18, 2)) == ("2.38", "2.02")
# solutions.md compares with twice the bottle of sec:snd-cart-lab: 2 x 0.122 kg x g = 2 x 1.197 N = 2.39 N
TWO_BOTTLE2 = 2 * 0.122 * G
assert (f(TWO_BOTTLE2 / 2, 3), f(TWO_BOTTLE2, 2)) == ("1.197", "2.39")
assert abs(2.38 / 2.39 - 1) < 0.01 and abs(TWO_MA_MEAN / TWO_BOTTLE2 - 1) < 0.01
assert (f(BIKE_A, 2), f(BIKE_PUSH, 0), f(BIKE_X, 1)) == ("0.60", "69", "27.5")
assert f(9.81 / 1.62, 1) == "6.1" and f(MOON_PUSH / MOON_M, 2) == "0.50"

if __name__ == "__main__":
    for k, v in CHK.items():
        print("chk", k, [round(x, 4) for x in v])
    print(f"wagon: 2a {2 * WAGON_A:.2f}, loaded {WAGON_A * WAGON_M / (WAGON_M + BROTHER):.3f}, F {WAGON_F:.2f} N")
    print("carts: slopes", {k: round(v, 4) for k, v in CARTS_K.items()}, "masses", {k: round(v, 4) for k, v in CARTS_M.items()},
          f"added {CARTS_ADD:.3f}, P at 0.30 N {CARTS_AP3:.3f}, Q needs {CARTS_FQ:.3f} N")
    print(f"units: {UNITS_F / UNITS_M:.3f} m/s^2; sail: a1 {SAIL_A1:.4f}, a2 {SAIL_A2:.4f}")
    print(f"bag: a1 {BAG_A1:.4f} m1 {BAG_M1:.3f}; a2 {BAG_A2:.4f} m2 {BAG_M2:.3f}")
    print(f"slammd: a(41) {SL_AHI:.4f} a(109) {SL_ALO:.4f} a(75) {SL_A75:.5f} frac {100 * SL_FRAC:.3f} % da {SL_DA:.6f};"
          f" 1 % of 75 kg {0.01 * SLAMMD_M:.3f} kg")
    print(f"bike: a {BIKE_A:.3f} net {BIKE_NET:.2f} push {BIKE_PUSH:.2f} x {BIKE_X:.2f}")
    print(f"crane: a {CRANE_A:.4f}, slowing pull {CRANE_T3:.1f}, amax {CRANE_AMAX:.4f}; mg {CRANE_M * G:.1f}")
    print(f"bolt: v(10-20) {B_V1:.3f} at {B_M1:.3f}; v(50-60) {B_V2:.3f} at {B_M2:.3f}; a {B_A:.4f}; F {B_F:.2f} N;"
          f" 625/F {625 / B_F:.2f}; +-v {B_E1:.3f} {B_E2:.3f}; +-a {B_EA:.3f}; +-F {BOLT_M * B_EA:.1f};"
          f" late {B_LATE} -> {[round(x, 3) for x in B_LATE_V]}")
    print(f"plane: a {PLANE_A:.4f} ({PLANE_A / G:.3f} g), F {PLANE_F:.0f} N, passenger {PASS_F:.1f} N;"
          f" range {_lo:.0f} to {_hi:.0f} N")
    print(f"step: a {STEP_A} v {STEP_V} stop {STEP_STOP}")
    print("two bands (simulated):", TWO_READ, "means", TWO_MEAN, "m a", [round(x, 4) for x in TWO_MA],
          f"mean of rounded m a {TWO_MA_MEAN:.4f}; ratio to 1.18: {TWO_MA_MEAN / 1.18:.3f}; to 1.20: {TWO_MA_MEAN / 1.20:.3f}")
    print(f"carpet: m stop {CARPET_MSTOP:.3f} kg; backward forces {[round(x, 3) for x in CARPET_R]}")
    print(f"trolley: a {TROL_A} net {TROL_NET} push {TROL_PUSH}")
    print(f"moon: earth {MOON_M * G:.1f} N moon {MOON_M * G_MOON:.1f} N ratio {G / G_MOON:.3f}; a {MOON_PUSH / MOON_M}")
