"""S14, Chapter 6, sections 4 to 6 (part W2): the numbers shared by the figures s14-06-eq-..., s14-06-voyager-...,
s14-06-lab-... and s14-06-mis-....

CAR (ex:inr-car, made-up values close to a real car): a car of 1300 kg at a steady 100 km/h on a straight, level road.
The road pushes it forward with 450 N, the rolling resistance is 130 N, so the drag of the air is 450 - 130 = 320 N.
Its weight m g = 1300 x 9.81 = 12 753 N, about 1.28e4 N, and the push of the road up has the same size.

PARACHUTE (ex:inr-parachute, made up): a parachutist of 75 kg (with her harness) falls at a steady 5.0 m/s under an
open parachute. Her weight is 75 x 9.81 = 735.75 N, printed 736 N; with the push of the air on her body left out, the
pull of the lines of the parachute up is the same 736 N.

VOYAGER (ex:inr-voyager, fig:inr-voyager-speed): the speed of Voyager 1 relative to the Sun on 1 January of each year
from 1990 to 2025, from data/S14/voyager1-speed (JPL Horizons, refs/horizons2026.yaml). The mean of the eleven speeds
of 2015 to 2025 is 16.963 km/s, and half their range is 0.049 km/s. At 16.96 km/s, light-year / speed = c / v years
= 17 676 years, printed 1.77e4 yr. In one year (365.25 d) the craft goes 5.35e11 m, 3.58 au; the data show the
distance from the Sun growing by 3.57 au a year from 2015 to 2025.

The lab of 05-inr-coasting-lab: SIMULATED readings. A toy cart is pushed once on three surfaces and coasts. True
decelerations 0.80 (carpet), 0.25 (wooden floor) and 0.10 m/s^2 (smooth table), constant in each run. Three runs on
each surface, with start speeds LAB_V0. Tracker gives the velocity every 0.1 s, from t = 0 to 0.8 s on the carpet and
to 1.5 s on the other two surfaces, with a normal scatter of 0.02 m/s (standard deviation), read to 0.01 m/s;
numpy default_rng(606). A least-squares line through each run gives its deceleration (minus the slope). The nine
decelerations (m/s^2): carpet 0.820, 0.805, 0.807 (mean 0.811); wooden floor 0.249, 0.263, 0.242 (mean 0.251); smooth
table 0.094, 0.110, 0.087 (mean 0.097). Half the ranges, from these printed values: 0.0075, 0.0105 and 0.0115; the
largest, 0.0115 (0.0116 unrounded), gives the uncertainty 0.012 m/s^2 of each mean. The first run of each surface is
the one of fig:inr-lab-vt: lines v = 0.968 - 0.820 t, 0.786 - 0.249 t and 0.648 - 0.094 t (m/s, s).
"""

import csv
import math
import os

import numpy as np

G = 9.81    # m/s^2, \const{g}
C = 299792458.0    # m/s, \const{c}
AU = 149597870700.0    # m, \const{au}
YEAR = 365.25 * 86400    # s, the year of the unit yr

# ------------------------------------------------------------------------------------------------ the car
CAR_M = 1300.0
CAR_FORWARD = 450.0
CAR_ROLL = 130.0
CAR_DRAG = CAR_FORWARD - CAR_ROLL
CAR_WEIGHT = CAR_M * G
assert f"{CAR_DRAG:.0f} {CAR_WEIGHT:.0f} {CAR_WEIGHT:.3g}" == "320 12753 1.28e+04", (CAR_DRAG, CAR_WEIGHT)

# ------------------------------------------------------------------------------------------------ the parachutist
PARA_M = 75.0
PARA_V = 5.0
PARA_WEIGHT = PARA_M * G
assert f"{PARA_WEIGHT:.2f} {PARA_WEIGHT:.0f}" == "735.75 736", PARA_WEIGHT

# ------------------------------------------------------------------------------------------------ Voyager 1
HERE = os.path.dirname(os.path.abspath(__file__))
VOY_CSV = os.path.join(HERE, "..", "..", "data", "S14", "voyager1-speed", "extract", "voyager1.csv")
with open(VOY_CSV, newline="") as fh:
    _rows = list(csv.DictReader(fh))
VOY_YEAR = [int(r["date_tdb"][:4]) for r in _rows]
VOY_SPEED = [float(r["speed_km_s"]) for r in _rows]
VOY_R = [float(r["r_au"]) for r in _rows]
assert VOY_YEAR == list(range(1990, 2026)), VOY_YEAR
assert [VOY_SPEED[0], VOY_SPEED[25], VOY_SPEED[-1]] == [17.896, 17.019, 16.921], VOY_SPEED
assert [VOY_R[0], VOY_R[25], VOY_R[-1]] == [39.921, 130.017, 165.696], VOY_R
assert all(a > b for a, b in zip(VOY_SPEED, VOY_SPEED[1:])), "the speed falls every year"

VOY_LAST = VOY_SPEED[25:]                     # 2015 to 2025
VOY_MEAN = sum(VOY_LAST) / len(VOY_LAST)
VOY_HALF = (max(VOY_LAST) - min(VOY_LAST)) / 2
assert len(VOY_LAST) == 11 and f"{VOY_MEAN:.3f} {VOY_HALF:.3f}" == "16.963 0.049", (VOY_MEAN, VOY_HALF)
VOY_DROP_ALL = VOY_SPEED[0] - VOY_SPEED[-1]
VOY_DROP_LAST = VOY_SPEED[25] - VOY_SPEED[-1]
VOY_DROP_1990 = VOY_SPEED[0] - VOY_SPEED[1]
assert f"{VOY_DROP_ALL:.3f} {100 * VOY_DROP_ALL / VOY_SPEED[0]:.1f}" == "0.975 5.4"
assert f"{VOY_DROP_LAST:.3f} {100 * VOY_DROP_LAST / VOY_SPEED[25]:.1f}" == "0.098 0.6"
assert f"{VOY_DROP_1990:.3f}" == "0.100"

VOY_V = 16.96                                 # km/s, the printed mean
VOY_T = C / (VOY_V * 1e3)                     # years for one light-year
VOY_TLO, VOY_THI = C / ((VOY_MEAN + VOY_HALF) * 1e3), C / ((VOY_MEAN - VOY_HALF) * 1e3)
VOY_D = VOY_V * 1e3 * YEAR
VOY_DAU = VOY_D / AU
VOY_RATE = (VOY_R[-1] - VOY_R[25]) / 10
assert f"{VOY_T:.0f} {VOY_T:.3g}" == "17676 1.77e+04", VOY_T
assert f"{VOY_TLO:.0f} {VOY_THI:.0f}" == "17622 17725", (VOY_TLO, VOY_THI)
assert f"{VOY_D:.3g} {VOY_DAU:.2f} {VOY_RATE:.2f}" == "5.35e+11 3.58 3.57", (VOY_D, VOY_DAU, VOY_RATE)

# ------------------------------------------------------------------------------------------------ the lab
LAB_SURFACES = ["carpet", "wooden floor", "smooth table"]
LAB_TRUE_A = [0.80, 0.25, 0.10]                # m/s^2, the true decelerations
LAB_V0 = [[0.95, 1.02, 0.90], [0.78, 0.70, 0.84], [0.66, 0.72, 0.62]]
LAB_TEND = [0.8, 1.5, 1.5]
LAB_DT = 0.1
LAB_SIGMA = 0.02
LAB_SEED = 606


def line_fit(xs, ys):
    """The least-squares line through the points: (slope, intercept)."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    b = float(((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum())
    return b, float(y.mean() - b * x.mean())


def simulate_lab(seed=LAB_SEED):
    """For each surface, a list of three runs; each run is (times, velocities, slope, intercept)."""
    rng = np.random.default_rng(seed)
    out = []
    for a, v0s, tend in zip(LAB_TRUE_A, LAB_V0, LAB_TEND):
        ts = [round(LAB_DT * k, 1) for k in range(int(round(tend / LAB_DT)) + 1)]
        runs = []
        for v0 in v0s:
            vs = [float(v) for v in np.round(v0 - a * np.array(ts) + rng.normal(0, LAB_SIGMA, len(ts)), 2)]
            runs.append((ts, vs, *line_fit(ts, vs)))
        out.append(runs)
    return out


LAB_RUNS = simulate_lab()
LAB_DEC = [[-r[2] for r in runs] for runs in LAB_RUNS]
LAB_MEAN = [sum(d) / 3 for d in LAB_DEC]
LAB_HALF = [(max(d) - min(d)) / 2 for d in LAB_DEC]
LAB_UNC = max(LAB_HALF)
assert [[f"{x:.3f}" for x in d] for d in LAB_DEC] == [["0.820", "0.805", "0.807"], ["0.249", "0.263", "0.242"],
                                                      ["0.094", "0.110", "0.087"]], LAB_DEC
assert [f"{x:.3f}" for x in LAB_MEAN] == ["0.811", "0.251", "0.097"], LAB_MEAN
assert [f"{x:.3f}" for x in LAB_HALF] == ["0.008", "0.011", "0.012"], LAB_HALF
assert f"{LAB_UNC:.3f}" == "0.012"
LAB_SHOW = 0                                   # the run of each surface that fig:inr-lab-vt shows
assert [f"{runs[LAB_SHOW][3]:.3f} {runs[LAB_SHOW][2]:.3f}" for runs in LAB_RUNS] == [
    "0.968 -0.820", "0.786 -0.249", "0.648 -0.094"]

if __name__ == "__main__":
    print("car", CAR_DRAG, CAR_WEIGHT)
    print("parachute", PARA_WEIGHT)
    print("voyager", VOY_MEAN, VOY_HALF, VOY_DROP_ALL, VOY_DROP_LAST, VOY_DROP_1990, VOY_T, VOY_TLO, VOY_THI, VOY_D,
          VOY_DAU, VOY_RATE)
    for name, runs in zip(LAB_SURFACES, LAB_RUNS):
        for ts, vs, b, a in runs:
            print(name, f"slope {b:.4f} intercept {a:.4f}", vs)
    print("lab", LAB_DEC, LAB_MEAN, LAB_HALF, LAB_UNC)
