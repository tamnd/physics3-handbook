"""R1, Chapter 3, sections 05 and 06: the numbers that the figures of the camera and of the lab share.

- The camera (fig:tdl-terrell, ex:tdl-terrell): a cube of side L0 at 0.8c, so gamma = 5/3. Its near face looks
  L0/gamma = 0.6 L0 wide and its rear face beta L0 = 0.8 L0 wide, as a cube at rest turned by asin(0.8) = 53.1 deg.
- The lab (fig:tdl-lab-setup, fig:tdl-lab-counts, ex:tdl-lab): 100 m of air from the roof to the foot of a building,
  from sims/R1/muons/out. The predicted ratio of the rates is 0.9887 with dilation and 0.8177 without. The simulated
  runs, not a measurement, give 3050 counts on the roof and 3099 at the foot, a ratio of 1.016 with the error 0.026.
"""

import csv
import json
import math
import os

from _r1_02 import gamma

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(_HERE, "..", ".."))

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
