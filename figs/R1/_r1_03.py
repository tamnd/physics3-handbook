"""R1, Chapter 3: the numbers that several figures of the chapter share.

- The mean life of the muon at rest, tau_mu = 2.197 us [navas2024]; c tau_mu = 659 m, written 660 m in the text.
- The train of ex:tdl-train and fig:tdl-reciprocal: 1.80 km between the clocks A and B of the platform, at 0.6c, so
  gamma = 1.25. The trip takes 10.0 us on the platform and 8.0 us on the train clock. In the frame of the train, B is
  ahead of A by the lag Lv/c^2 = 3.6 us, the clocks of the platform advance 8.0/1.25 = 6.4 us during the trip, and B
  reads 3.6 + 6.4 = 10.0 us when the train clock reaches it. The platform is 1.80/1.25 = 1.44 km long for the train.
- Frisch and Smith (fig:tdl-fs-counts, fig:tdl-survival, ex:tdl-fs): a fall of 1907 m; muons of gamma = 9, so
  beta = 0.99381 and the fall takes 6.40 us on the ground; survival 0.723 with dilation and 0.054 without, so 407 and
  31 of the 563 an hour of the summit. The runs come from data/R1/frisch-smith-1963.
- The ring of CERN (fig:tdl-ring, fig:tdl-ring-decay): gamma = 29.33, radius 7.0 m, mean life 64.4 us in the ring
  against 2.197 us at rest [bailey1977].
- The atmosphere in two frames (fig:tdl-two-frames): 15 km of air and a muon of gamma = 9. The fall takes 50.3 us on
  the ground and 5.6 us on the muon clock, and the air is 15/9 = 1.67 km thick in the frame of the muon, moving at
  0.994c.
- The camera (fig:tdl-terrell, ex:tdl-terrell): a cube of side L0 at 0.8c, so gamma = 5/3. Its near face looks
  L0/gamma = 0.6 L0 wide and its rear face beta L0 = 0.8 L0 wide, as a cube at rest turned by asin(0.8) = 53.1 deg.
- The lab (fig:tdl-lab-setup, fig:tdl-lab-counts, ex:tdl-lab): 100 m of air from the roof to the foot of a building,
  from sims/R1/muons/out. The predicted ratio of the rates is 0.9887 with dilation and 0.8177 without. The simulated
  runs, not a measurement, give 3050 counts on the roof and 3099 at the foot, a ratio of 1.016 with the error 0.026.
"""

import csv
import math
import os

from _r1_02 import C, gamma

TAU_MU = 2.197e-6                 # s, at rest [navas2024]
assert round(C * TAU_MU) == 659


def beta_of(g: float) -> float:
    """The speed in units of c for the Lorentz factor g."""
    return math.sqrt(1.0 - 1.0 / (g * g))


def survival(t: float, g: float = 1.0, tau: float = TAU_MU) -> float:
    """The fraction of muons left after a time t of the ground at the Lorentz factor g (eq:tdl-decay-moving)."""
    return math.exp(-t / (g * tau))


# the train
BETA_T = 0.6
D_TRAIN = 1800.0                  # m, from A to B on the platform
G_T = gamma(BETA_T)
T_TRIP = D_TRAIN / (BETA_T * C)   # s, on the platform
T_TRAIN = T_TRIP / G_T            # s, on the train clock
LAG_T = D_TRAIN * BETA_T / C      # s, Lv/c^2
T_ADV = T_TRAIN / G_T             # s, how far the platform clocks advance in the frame of the train
assert G_T == 1.25 or abs(G_T - 1.25) < 1e-12
assert round(T_TRIP * 1e6, 1) == 10.0 and round(T_TRAIN * 1e6, 1) == 8.0
assert round(LAG_T * 1e6, 1) == 3.6 and round(T_ADV * 1e6, 1) == 6.4
assert abs(LAG_T + T_ADV - T_TRIP) < 1e-15
assert round(D_TRAIN / G_T) == 1440

# Frisch and Smith
H_FS = 1907.0                     # m, the vertical path from the summit to sea level
G_FS = 9.0
B_FS = beta_of(G_FS)
T_FS = H_FS / (B_FS * C)          # s, the fall on the ground
S_DIL = survival(T_FS, G_FS)
S_NO = survival(T_FS)
N_TOP, N_SEA = 563, 408           # an hour, the averages of the runs
F_MEAS, F_ERR = 0.722, 0.021      # (408 - 11)/(563 - 13), with its error
assert round(B_FS, 5) == 0.99381 and round(T_FS * 1e6, 2) == 6.40
assert round(S_DIL, 3) == 0.723 and round(S_NO, 3) == 0.054
assert round(N_TOP * S_DIL) == 407 and round(N_TOP * S_NO) == 31
assert round(397 / 550, 3) == F_MEAS

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(_HERE, "..", ".."))
FS_DATA = os.path.join(_ROOT, "data/R1/frisch-smith-1963", "extract", "runs.csv")


def fs_runs() -> dict:
    """The counts of the one-hour runs of Frisch and Smith: place -> list of counts, in the order of the paper."""
    runs: dict = {}
    with open(FS_DATA, newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            runs.setdefault(row["place"], []).append(int(row["count"]))
    assert round(sum(runs["summit"]) / len(runs["summit"])) == N_TOP
    assert round(sum(runs["sea"]) / len(runs["sea"])) == N_SEA
    return runs


# the ring of CERN
G_RING = 29.33
R_RING = 7.0                      # m
TAU_RING = 64.419e-6              # s, the mean life of the positive muons in the ring [bailey1977]
assert round(G_RING * TAU_MU * 1e6, 2) == 64.44 and round(TAU_RING * 1e6, 1) == 64.4

# the atmosphere in two frames
H_AIR = 15.0e3                    # m
G_AIR = 9.0
B_AIR = beta_of(G_AIR)
T_AIR = H_AIR / (B_AIR * C)       # s, on the ground
T_MU = T_AIR / G_AIR              # s, on the muon clock
L_AIR = H_AIR / G_AIR             # m, in the frame of the muon
assert round(T_AIR * 1e6, 1) == 50.3 and round(T_MU * 1e6, 1) == 5.6
assert round(L_AIR / 1e3, 2) == 1.67 and round(B_AIR, 3) == 0.994

# the camera
BETA_CAM = 0.8
G_CAM = gamma(BETA_CAM)
ALPHA_CAM = math.degrees(math.asin(BETA_CAM))
assert abs(G_CAM - 5.0 / 3.0) < 1e-12 and round(ALPHA_CAM, 1) == 53.1
assert abs(1 / G_CAM - 0.6) < 1e-12

# the lab
MU_OUT = os.path.join(_ROOT, "sims", "R1", "muons", "out")


def lab_summary() -> dict:
    """The summary of the simulation muons: the predictions and the totals of the simulated runs."""
    import json
    with open(os.path.join(MU_OUT, "summary.json"), encoding="utf-8") as fh:
        s = json.load(fh)
    assert s["height_m"] == 100 and round(s["ratio_with_dilation"], 4) == 0.9887
    assert round(s["ratio_without_dilation"], 4) == 0.8177
    assert (s["simulated_counts_on_the_roof"], s["simulated_counts_at_the_foot"]) == (3050, 3099)
    return s


def lab_runs() -> list:
    """The simulated runs, not a measurement: (number, place, counts) in the order they are taken."""
    with open(os.path.join(MU_OUT, "runs.csv"), newline="", encoding="utf-8") as fh:
        rows = [r for r in csv.DictReader(line for line in fh if not line.startswith("#"))]
    return [(int(r["run"]), r["place"], int(r["counts"])) for r in rows]
