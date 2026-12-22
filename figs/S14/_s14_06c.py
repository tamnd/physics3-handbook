"""S14, Chapter 6, the problems (part W3): the numbers of exercises.md and solutions.md, and the drawing helpers shared
by the figures s14-06-exr-.... All the numbers are made up for the problems, except the Voyager 1 rows (JPL Horizons,
data/S14/voyager1-speed) and the lab means of 05-fst-coasting-lab (simulated readings, _s14_06b). Run this file to
print every number that the problems and the solutions give.

WARDROBE (exr:fst-wardrobe): on one line, positive forward: the pull of the strap +140 N, the push of the hands
+190 N, the friction of the floor -300 N: net +30 N. Without the push: -160 N. A push of 160 N balances.
BARGE (exr:fst-barge): the pull of the tow rope 1200 N east, the push of the wind 500 N north: 1300 N, 5 north for
12 east (22.6 degrees from east). Scale 1 cm for 200 N: 6.0 cm, 2.5 cm and 6.5 cm.
GALILEO (exr:fst-galileo-slopes): a start 0.30 m high; slopes that rise 1 for 4, 1 for 20 and 1 for 1000 along the
ramp: 1.2 m, 6.0 m and 300 m. A real ball that rises 0.27 m on the first: 1.08 m.
CLOTH (exr:fst-tablecloth): the cloth speeds the plate up by 3.0 m/s each second for 0.10 s: 0.30 m/s and 1.5 cm;
then the table slows it by 4.0 m/s each second: 1.125 cm more; 2.625 cm in all.
TRAIN (exr:fst-train-toy): the place x' of a toy car relative to the carriage, every 0.5 s: 0 until 1.0 s, then
-0.5 a (t - 1)^2 with a = 0.40 m/s^2.
PEN (exr:fst-pen-car, estimate): a pen dropped from 0.80 m above the floor of a car that brakes at 6.0 m/s^2;
it falls for 0.40 s and lands h a / g = 0.49 m ahead of the point below the hand. Range: h 0.5 to 1.0 m, a 4 to 8.
CABIN (exr:fst-cabin-test): a drift of 1 cm in 2.0 s shows an acceleration of 0.005 m/s^2.
TUG (exr:fst-tug-of-war): left 260, 310, 240 and 190 N; right 350, 330 N and the missing pull 320 N.
LAMP (exr:fst-lamp): 2.0 kg, weight 19.62 N; two cords at a right angle, each 45 degrees from the vertical, pull
19.62 / sqrt(2) = 13.87 N each. Scale 1 cm for 5 N: 3.9 cm and 2.8 cm.
CRATE (exr:fst-crate): 60 kg, ropes 150 N east and 80 N north, steady velocity: friction 170 N, 8 south for 15 west;
the push of the floor 588.6 N.
RING (exr:fst-three-forces): 0.9 N east and 1.2 N north need a third pull of 1.5 N, 4 south for 3 west.
VINYL (exr:fst-lab-fourth, SIMULATED): -0.168, -0.183 and -0.161 m/s^2: mean -0.1707, half range 0.011.
GLIDER (exr:fst-air-track, SIMULATED): a glider on a level air track, v0 = 0.452 m/s, a = -0.012 m/s^2, readings every
0.25 s from 0 to 2.0 s with a normal scatter of 0.003 m/s, read to 0.001 m/s; numpy default_rng(637).
VOYAGER (exr:fst-voyager-drop): the rows 1990, 1995, 2020 and 2025 of the data set.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style

G = 9.81    # m/s^2, \const{g}
AU_KM = 149597870.700

# ------------------------------------------------------------------------------------------------ forces
WARD = {"strap": 140.0, "hands": 190.0, "floor": -300.0}
WARD_NET = sum(WARD.values())
WARD_NOPUSH = WARD["strap"] + WARD["floor"]
assert (WARD_NET, WARD_NOPUSH, -WARD_NOPUSH) == (30.0, -160.0, 160.0)

BARGE_E, BARGE_N = 1200.0, 500.0
BARGE_NET = math.hypot(BARGE_E, BARGE_N)
BARGE_DEG = math.degrees(math.atan2(BARGE_N, BARGE_E))
BARGE_CM = 200.0                       # newtons for each centimetre of the scale drawing
assert BARGE_NET == 1300.0 and round(BARGE_DEG) == 23
assert (BARGE_E / BARGE_CM, BARGE_N / BARGE_CM, BARGE_NET / BARGE_CM) == (6.0, 2.5, 6.5)

# ------------------------------------------------------------------------------------------------ inertia
GAL_H = 0.30
GAL_SLOPES = [4, 20, 1000]
GAL_D = [GAL_H * k for k in GAL_SLOPES]
GAL_REAL = 0.27 * GAL_SLOPES[0]
assert [f"{d:.3g}" for d in GAL_D] == ["1.2", "6", "300"] and f"{GAL_REAL:.2f}" == "1.08"

CLOTH_A1, CLOTH_T, CLOTH_A2 = 3.0, 0.10, 4.0
CLOTH_V = CLOTH_A1 * CLOTH_T
CLOTH_X1 = 0.5 * CLOTH_A1 * CLOTH_T ** 2
CLOTH_X2 = CLOTH_V ** 2 / (2 * CLOTH_A2)
assert f"{CLOTH_V:.2f} {100 * CLOTH_X1:.1f} {100 * CLOTH_X2:.3f} {100 * (CLOTH_X1 + CLOTH_X2):.3f}" == \
    "0.30 1.5 1.125 2.625"

# ------------------------------------------------------------------------------------------------ frames
TRAIN_A, TRAIN_T0 = 0.40, 1.0
TRAIN_T = [0.5 * k for k in range(7)]
TRAIN_X = [0.0 if t <= TRAIN_T0 else -0.5 * TRAIN_A * (t - TRAIN_T0) ** 2 for t in TRAIN_T]
assert [f"{x:.2f}" for x in TRAIN_X] == ["0.00", "0.00", "0.00", "-0.05", "-0.20", "-0.45", "-0.80"], TRAIN_X
assert math.isclose(2 * 0.80 / (3.0 - TRAIN_T0) ** 2, TRAIN_A)

PEN_H, PEN_A, PEN_V0 = 0.80, 6.0, 50 / 3.6      # the hand above the floor, the braking, a town speed of 50 km/h
PEN_T = math.sqrt(2 * PEN_H / G)
PEN_D = 0.5 * PEN_A * PEN_T ** 2
assert math.isclose(PEN_D, PEN_H * PEN_A / G) and PEN_A * PEN_T < PEN_V0
assert f"{PEN_T:.2f} {PEN_D:.3f} {PEN_A * PEN_T:.1f}" == "0.40 0.489 2.4", (PEN_T, PEN_D)
PEN_LO, PEN_HI = 0.5 * 4 / G, 1.0 * 8 / G
assert f"{PEN_LO:.2f} {PEN_HI:.2f}" == "0.20 0.82", (PEN_LO, PEN_HI)

CABIN_D, CABIN_T = 0.01, 2.0
CABIN_A = 2 * CABIN_D / CABIN_T ** 2
assert CABIN_A == 0.005

# ------------------------------------------------------------------------------------------------ equilibrium
TUG_LEFT = [260.0, 310.0, 240.0, 190.0]
TUG_RIGHT = [350.0, 330.0]
TUG_MISSING = sum(TUG_LEFT) - sum(TUG_RIGHT)
TUG_SLIP = (sum(TUG_RIGHT) + TUG_MISSING) - (sum(TUG_LEFT) - TUG_LEFT[-1])
assert (sum(TUG_LEFT), sum(TUG_RIGHT), TUG_MISSING, TUG_SLIP) == (1000.0, 680.0, 320.0, 190.0)

LAMP_M = 2.0
LAMP_W = LAMP_M * G
LAMP_T = LAMP_W / math.sqrt(2)
LAMP_CM = 5.0
assert math.isclose(math.hypot(LAMP_T, LAMP_T), LAMP_W)
assert f"{LAMP_W:.2f} {LAMP_T:.2f} {LAMP_T:.3g} {2 * LAMP_T:.1f} {LAMP_W / LAMP_CM:.1f} {LAMP_T / LAMP_CM:.1f}" == \
    "19.62 13.87 13.9 27.7 3.9 2.8"

CRATE_M, CRATE_E, CRATE_N = 60.0, 150.0, 80.0
CRATE_F = math.hypot(CRATE_E, CRATE_N)
CRATE_W = CRATE_M * G
assert CRATE_F == 170.0 and f"{CRATE_W:.1f} {CRATE_W:.0f}" == "588.6 589"

RING_E, RING_N = 0.9, 1.2
RING_F = math.hypot(RING_E, RING_N)
assert f"{RING_F:.2f}" == "1.50"

# ------------------------------------------------------------------------------------------------ the lab and the data
VINYL = [-0.168, -0.183, -0.161]
VINYL_MEAN = sum(VINYL) / 3
VINYL_HALF = (max(VINYL) - min(VINYL)) / 2
assert f"{VINYL_MEAN:.4f} {VINYL_MEAN:.3f} {VINYL_HALF:.4f}" == "-0.1707 -0.171 0.0110", (VINYL_MEAN, VINYL_HALF)
LAB_MEANS = {"carpet": -0.811, "wood": -0.251, "table": -0.097}      # the printed means of 05-fst-coasting-lab
assert f"{LAB_MEANS['wood'] - VINYL_MEAN:.3f} {VINYL_MEAN - LAB_MEANS['table']:.3f}" == "-0.080 -0.074"

GLIDE_V0, GLIDE_A, GLIDE_SD, GLIDE_SEED = 0.452, -0.012, 0.003, 637
GLIDE_T = [round(0.25 * k, 2) for k in range(9)]


def simulate_glider(seed=GLIDE_SEED):
    rng = np.random.default_rng(seed)
    return [float(v) for v in np.round(GLIDE_V0 + GLIDE_A * np.array(GLIDE_T) + rng.normal(0, GLIDE_SD, 9), 3)]


GLIDE_V = simulate_glider()
_x, _y = np.array(GLIDE_T), np.array(GLIDE_V)
GLIDE_SLOPE = float(((_x - _x.mean()) * (_y - _y.mean())).sum() / ((_x - _x.mean()) ** 2).sum())
GLIDE_ICPT = float(_y.mean() - GLIDE_SLOPE * _x.mean())
GLIDE_TWO = (GLIDE_V[-1] - GLIDE_V[0]) / (GLIDE_T[-1] - GLIDE_T[0])
assert GLIDE_V == [0.451, 0.446, 0.449, 0.443, 0.44, 0.438, 0.431, 0.429, 0.429], GLIDE_V
assert f"{GLIDE_SLOPE:.4f} {GLIDE_ICPT:.4f} {GLIDE_TWO:.4f}" == "-0.0120 0.4516 -0.0110", (GLIDE_SLOPE, GLIDE_TWO)
GLIDE_RATIO = LAB_MEANS["table"] / -0.012
assert f"{GLIDE_RATIO:.1f}" == "8.1"

HERE = os.path.dirname(os.path.abspath(__file__))
VOY_CSV = os.path.join(HERE, "..", "..", "data", "S14", "voyager1-speed", "extract", "voyager1.csv")
with open(VOY_CSV, newline="") as fh:
    _rows = {int(r["date_tdb"][:4]): r for r in csv.DictReader(fh)}
VOY = {y: (float(_rows[y]["r_au"]), float(_rows[y]["speed_km_s"])) for y in (1990, 1995, 2020, 2025)}
assert VOY == {1990: (39.921, 17.896), 1995: (58.086, 17.502), 2020: (147.876, 16.958),
               2025: (165.696, 16.921)}, VOY
VOY_DROP1 = (VOY[1990][1] - VOY[1995][1]) / 5
VOY_DROP2 = (VOY[2020][1] - VOY[2025][1]) / 5
VOY_MID1 = (VOY[1990][0] + VOY[1995][0]) / 2
VOY_MID2 = (VOY[2020][0] + VOY[2025][0]) / 2
VOY_KD, VOY_KR = VOY_DROP1 / VOY_DROP2, VOY_MID2 / VOY_MID1
assert f"{VOY_DROP1:.4f} {VOY_DROP2:.4f} {VOY_KD:.1f} {VOY_MID1:.1f} {VOY_MID2:.1f} {VOY_KR:.2f} {VOY_KR ** 2:.1f}" \
    == "0.0788 0.0074 10.6 49.0 156.8 3.20 10.2", (VOY_DROP1, VOY_DROP2, VOY_KD, VOY_MID1, VOY_MID2, VOY_KR)
# the mean speed from the distances, 1990 to 2025 (12784 days)
_days = float(_rows[2025]["jd_tdb"]) - float(_rows[1990]["jd_tdb"])
VOY_MEANV = (VOY[2025][0] - VOY[1990][0]) * AU_KM / (_days * 86400)
assert _days == 12784 and f"{VOY_MEANV:.2f}" == "17.03", VOY_MEANV


# ------------------------------------------------------------------------------------------------ drawing helpers
def label_box(c, p, words, pos="above", gap=3, color="ink"):
    """A word label beside a point (a thin wrapper, so that every word label of the problems has the same gap)."""
    c.text(p, words, pos=pos, gap=gap, color=color)


def strap(c, p, q):
    """A strap or a rope from p to q, drawn as a line of the width of the parts of a set-up."""
    c.path([tuple(p), tuple(q)], color="ink", width=style.CTRL)


if __name__ == "__main__":
    print("wardrobe", WARD_NET, WARD_NOPUSH)
    print("barge", BARGE_NET, round(BARGE_DEG, 2))
    print("galileo", GAL_D, GAL_REAL)
    print("cloth", CLOTH_V, CLOTH_X1, CLOTH_X2, CLOTH_X1 + CLOTH_X2)
    print("train", TRAIN_X)
    print("pen", PEN_T, PEN_D, PEN_A * PEN_T, PEN_LO, PEN_HI)
    print("cabin", CABIN_A)
    print("tug", TUG_MISSING, TUG_SLIP)
    print("lamp", LAMP_W, LAMP_T, 2 * LAMP_T)
    print("crate", CRATE_F, CRATE_W)
    print("ring", RING_F)
    print("vinyl", VINYL_MEAN, VINYL_HALF)
    print("glider", GLIDE_V, GLIDE_SLOPE, GLIDE_ICPT, GLIDE_TWO, GLIDE_RATIO)
    print("voyager", VOY_DROP1, VOY_DROP2, VOY_KD, VOY_MID1, VOY_MID2, VOY_KR, VOY_KR ** 2, VOY_MEANV)
