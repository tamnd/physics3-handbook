"""S14, Chapter 5, sections 4 to 7 and their problems: the numbers shared by the figures of fork B (s14-05-...).

LAUNCH: a ball rolls off a table h = 0.80 m high at v = 1.5 m/s, horizontally, with the air left out and a level floor
(sec:tdm-independent, ex:tdm-table-ball). It falls for t = sqrt(2h/g) = 0.4039 s and lands R = v t = 0.606 m from the
foot of the edge, with v_y = -g t = -3.962 m/s and the speed sqrt(1.5^2 + 3.962^2) = 4.236 m/s. A strobe flashes every
0.05 s, so there are nine pictures from 0 to 0.40 s before the landing.

FOLIO: Galileo's folio 116v as read by Drake 1973 (data/M1/galileo-folio-116v): five start heights on the ramp and the
landing distances from the foot of the table, in punti, with a table 828 punti high. The square-root rule from the
first row, d = 800 sqrt(h / 300), is the prediction of the book, not a number on the folio.
FOLIO_MEAN is the mean of the five ratios d / sqrt(h), 47.0, for exr:tdm-folio-root.

The lab of 06-tdm-table-lab: SIMULATED readings. True launch speeds 0.53, 0.75, 0.92 and 1.06 m/s from ramp heights of
2, 4, 6 and 8 cm, a table 76.2 cm high, numpy default_rng(505). For each height, three runs: the speed of each run
scatters about the true speed by 0.01 m/s (standard deviation); Tracker reads it with a further scatter of 0.01 m/s,
to 0.01 m/s; the landing mark lies at the speed of the run times sqrt(2H/g), with a scatter of 0.003 m, read to 1 mm.

The problems: EXR (exr:tdm-strobe-photo, made-up readings), DRONE, STAIR (made up), and RUN2 (exr:tdm-lab-second): a
second SIMULATED run on a bench 0.905 m high, default_rng(523), whose ranges the student measured from the leg of the
bench, 3.0 cm in from the edge, so each reported range is 3.0 cm too large (a systematic error).
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style

G = 9.81    # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ the launch
LAUNCH_H = 0.80
LAUNCH_V = 1.5
LAUNCH_T = math.sqrt(2 * LAUNCH_H / G)
LAUNCH_R = LAUNCH_V * LAUNCH_T
LAUNCH_VY = -G * LAUNCH_T
LAUNCH_SPEED = math.hypot(LAUNCH_V, LAUNCH_VY)
assert f"{LAUNCH_T:.4f} {LAUNCH_R:.4f} {LAUNCH_VY:.3f} {LAUNCH_SPEED:.3f}" == "0.4039 0.6058 -3.962 4.236", (
    LAUNCH_T, LAUNCH_R, LAUNCH_VY, LAUNCH_SPEED)
FLASH = 0.05
FLASH_TS = [round(k * FLASH, 2) for k in range(9)]
assert FLASH_TS[-1] == 0.40 and FLASH_TS[-1] < LAUNCH_T


def launch_x(t, v=LAUNCH_V):
    """The horizontal position (m) of the launched ball, from the edge of the table."""
    return v * t


def launch_y(t, h=LAUNCH_H):
    """The height (m) of either ball above the floor at the time t, with the air left out."""
    return h - 0.5 * G * t * t


DROPS_CM = [100 * 0.5 * G * t * t for t in FLASH_TS]
assert [f"{d:.1f}" for d in DROPS_CM] == ["0.0", "1.2", "4.9", "11.0", "19.6", "30.7", "44.1", "60.1", "78.5"]

# the launch speed from a measured range (ex:tdm-launch-speed)
SPEED_R = 0.45
SPEED_V = SPEED_R / LAUNCH_T
assert f"{SPEED_V:.3f}" == "1.114"

# a throw with given parts (ex:tdm-parts): v_x = 4.0 m/s, v_y = 3.0 m/s up, from the ground and back to the ground
PARTS_VX, PARTS_VY = 4.0, 3.0
PARTS_TAIR = 2 * PARTS_VY / G
PARTS_R = PARTS_VX * PARTS_TAIR
PARTS_TOP = PARTS_VY ** 2 / (2 * G)
assert f"{PARTS_TAIR:.4f} {PARTS_R:.3f} {PARTS_TOP:.4f}" == "0.6116 2.446 0.4587"

# fig:tdm-range-height: R = v sqrt(2h/g) for three launch speeds
RANGE_VS = [1.0, 1.5, 2.0]


def range_of(v, h):
    """The range (m) of a horizontal launch at v (m/s) from the height h (m), with no air, onto a level floor."""
    return v * math.sqrt(2 * h / G)


# ------------------------------------------------------------------------------------------------ folio 116v
HERE = os.path.dirname(os.path.abspath(__file__))
FOLIO_DIR = os.path.join(HERE, "..", "..", "data", "M1", "galileo-folio-116v", "extract")
with open(os.path.join(FOLIO_DIR, "folio116v.csv"), newline="") as fh:
    _rows = list(csv.DictReader(fh))
FOLIO_H = [int(r["h_punti"]) for r in _rows]
FOLIO_D = [int(r["d_punti"]) for r in _rows]
assert FOLIO_H == [300, 600, 800, 828, 1000] and FOLIO_D == [800, 1172, 1328, 1340, 1500], (FOLIO_H, FOLIO_D)
FOLIO_TABLE = 828
FOLIO_PRED = [FOLIO_D[0] * math.sqrt(h / FOLIO_H[0]) for h in FOLIO_H]
FOLIO_DIFF = [100 * (d - p) / p for d, p in zip(FOLIO_D, FOLIO_PRED)]
FOLIO_RATIO = [d / math.sqrt(h) for d, h in zip(FOLIO_D, FOLIO_H)]
assert [f"{p:.0f}" for p in FOLIO_PRED] == ["800", "1131", "1306", "1329", "1461"], FOLIO_PRED
assert [f"{x:.1f}" for x in FOLIO_DIFF] == ["0.0", "3.6", "1.7", "0.8", "2.7"], FOLIO_DIFF
assert [f"{x:.1f}" for x in FOLIO_RATIO] == ["46.2", "47.8", "47.0", "46.6", "47.4"], FOLIO_RATIO


def folio_path(h, n=60):
    """The path in punti of the ball of the row h: from the edge of the table (0, 828) to the floor at the landing
    distance of the folio, as a parabola y = 828 (1 - (x / d)^2), the shape of a horizontal launch."""
    d = FOLIO_D[FOLIO_H.index(h)]
    xs = np.linspace(0, d, n + 1)
    return [(float(x), FOLIO_TABLE * (1 - (x / d) ** 2)) for x in xs]


FOLIO_MEAN = sum(FOLIO_RATIO) / len(FOLIO_RATIO)
FOLIO_PRED_MEAN = [FOLIO_MEAN * math.sqrt(h) for h in FOLIO_H]
FOLIO_DIFF_MEAN = [100 * (d - p) / p for d, p in zip(FOLIO_D, FOLIO_PRED_MEAN)]
assert f"{FOLIO_MEAN:.1f}" == "47.0", FOLIO_MEAN
assert [f"{p:.0f}" for p in FOLIO_PRED_MEAN] == ["814", "1151", "1329", "1352", "1486"], FOLIO_PRED_MEAN
assert [f"{x:+.1f}" for x in FOLIO_DIFF_MEAN] == ["-1.7", "+1.8", "-0.1", "-0.9", "+0.9"], FOLIO_DIFF_MEAN

# ------------------------------------------------------------------------------------------------ the lab
LAB_TABLE = 0.762                    # m, read to 0.002 m
LAB_RAMP_CM = [2.0, 4.0, 6.0, 8.0]
LAB_TRUE_V = [0.53, 0.75, 0.92, 1.06]
LAB_SEED = 505
LAB_T = math.sqrt(2 * LAB_TABLE / G)


def simulate_lab(seed=LAB_SEED, vs=LAB_TRUE_V, h=LAB_TABLE):
    rng = np.random.default_rng(seed)
    t = math.sqrt(2 * h / G)
    speeds, ranges = [], []
    for v in vs:
        run = v + rng.normal(0, 0.01, 3)
        speeds.append([float(x) for x in np.round(run + rng.normal(0, 0.01, 3), 2)])
        ranges.append([float(x) for x in np.round(run * t + rng.normal(0, 0.003, 3), 3)])
    return speeds, ranges


LAB_V, LAB_R = simulate_lab()
LAB_VM = [sum(a) / 3 for a in LAB_V]
LAB_VH = [(max(a) - min(a)) / 2 for a in LAB_V]
LAB_RM = [sum(a) / 3 for a in LAB_R]
LAB_RH = [(max(a) - min(a)) / 2 for a in LAB_R]
LAB_DV = max(LAB_VH)
LAB_DR = max(LAB_RH)
LAB_PRED = [v * LAB_T for v in LAB_VM]
LAB_DPRED = LAB_DV * LAB_T
assert f"{LAB_T:.4f}" == "0.3941"
assert LAB_V == [[0.53, 0.52, 0.53], [0.76, 0.72, 0.75], [0.93, 0.94, 0.92], [1.04, 1.07, 1.08]], LAB_V
assert LAB_R == [[0.216, 0.202, 0.213], [0.287, 0.293, 0.292], [0.365, 0.364, 0.359], [0.417, 0.418, 0.419]], LAB_R
assert [f"{v:.3f}" for v in LAB_VM] == ["0.527", "0.743", "0.930", "1.063"]
assert [f"{100 * r:.2f}" for r in LAB_RM] == ["21.03", "29.07", "36.27", "41.80"]
assert f"{LAB_DV:.3f} {LAB_DR:.4f} {LAB_DPRED:.4f}" == "0.020 0.0070 0.0079", (LAB_DV, LAB_DR, LAB_DPRED)
assert [f"{100 * p:.2f}" for p in LAB_PRED] == ["20.76", "29.30", "36.66", "41.91"], LAB_PRED

# ------------------------------------------------------------------------------------------------ problems
# exr:tdm-strobe-photo: readings of a strobe photo of a ball launched sideways, a flash every 0.04 s (made up, close
# to v = 1.25 m/s and g = 9.81 m/s^2 with reading errors of a millimetre).
EXR_DT = 0.04
EXR_X = [0.0, 5.1, 10.0, 15.0, 20.1, 25.0, 30.0]     # cm
EXR_Y = [0.0, 0.8, 3.1, 7.1, 12.6, 19.6, 28.3]       # cm below the start
assert all(abs(y - round(100 * 0.5 * G * (k * EXR_DT) ** 2, 1)) <= 0.05 + 1e-9 for k, y in enumerate(EXR_Y))
assert all(abs(x - 125 * k * EXR_DT) <= 0.1 + 1e-9 for k, x in enumerate(EXR_X))
EXR_VX = EXR_X[-1] / 100 / (6 * EXR_DT)
EXR_G = 2 * EXR_Y[-1] / 100 / (6 * EXR_DT) ** 2
assert f"{EXR_VX:.3f} {EXR_G:.2f}" == "1.250 9.83", (EXR_VX, EXR_G)

# exr:tdm-drone: a drone flies level at 6.0 m/s, 20.0 m above flat ground, and lets go of a parcel (made up).
DRONE_H, DRONE_V = 20.0, 6.0
DRONE_T = math.sqrt(2 * DRONE_H / G)
DRONE_X = DRONE_V * DRONE_T
DRONE_VY = G * DRONE_T
DRONE_SPEED = math.hypot(DRONE_V, DRONE_VY)
assert f"{DRONE_T:.3f} {DRONE_X:.2f} {DRONE_VY:.2f} {DRONE_SPEED:.2f}" == "2.019 12.12 19.81 20.70"

# exr:tdm-stairs: a ball rolls off the top of a stair at 1.8 m/s; each step is 18 cm high and 25 cm deep (made up).
STAIR_V, STAIR_RISE, STAIR_RUN = 1.8, 0.18, 0.25


def stair_hit(v=STAIR_V, rise=STAIR_RISE, run=STAIR_RUN):
    """The first step n (1 is the step below the top) that the ball lands on, and the distance across at which it
    reaches the level of that step."""
    n = 1
    while True:
        x = v * math.sqrt(2 * n * rise / G)
        if x <= n * run:
            return n, x
        n += 1


STAIR_N, STAIR_X = stair_hit()
STAIR_X1 = STAIR_V * math.sqrt(2 * STAIR_RISE / G)
assert STAIR_N == 2 and f"{STAIR_X1:.3f} {STAIR_X:.3f}" == "0.345 0.488", (STAIR_N, STAIR_X1, STAIR_X)

# exr:tdm-lab-second: a second SIMULATED run on a bench 0.905 m high, true speeds 0.60, 0.85 and 1.05 m/s,
# default_rng(523), the same scatter as the lab. The problem gives the mean speeds and the mean ranges.
RUN2_H = 0.905
RUN2_V, RUN2_R = simulate_lab(seed=523, vs=[0.60, 0.85, 1.05], h=RUN2_H)
RUN2_VM = [round(sum(a) / 3, 2) for a in RUN2_V]
RUN2_RM = [round(100 * sum(a) / 3, 1) for a in RUN2_R]
RUN2_T = math.sqrt(2 * RUN2_H / G)
RUN2_PRED = [100 * v * RUN2_T for v in RUN2_VM]          # cm
RUN2_OFFSET = 3.0                                         # cm: the student measures from the leg, 3.0 cm in
RUN2_STUDENT = [r + RUN2_OFFSET for r in RUN2_RM]         # cm, the ranges in the student's report
assert RUN2_VM == [0.59, 0.85, 1.05] and RUN2_RM == [25.5, 36.6, 45.1], (RUN2_VM, RUN2_RM)
assert f"{RUN2_T:.4f}" == "0.4295" and [f"{p:.1f}" for p in RUN2_PRED] == ["25.3", "36.5", "45.1"], RUN2_PRED
assert [f"{s - p:.1f}" for s, p in zip(RUN2_STUDENT, RUN2_PRED)] == ["3.2", "3.1", "3.0"]



def table(c, edge, top, left, leg=0.25, thick=0.06, fill="muted!35"):
    """A table seen from the side: a top from x = left to the edge at x = edge, its upper face at y = top, and a leg
    `leg` in from the edge down to y = 0, all in the units of the drawing."""
    c.rounded_rect(left, top - thick, edge, top, 0.01, color="ink", width=style.CTRL, fill=fill)
    for x in (left + leg, edge - leg):
        c.path([(x, top - thick), (x, 0.0)], color="ink", width=1.6)


if __name__ == "__main__":
    print("launch", LAUNCH_T, LAUNCH_R, LAUNCH_VY, LAUNCH_SPEED, SPEED_V)
    print("parts", PARTS_TAIR, PARTS_R, PARTS_TOP)
    print("folio", FOLIO_PRED, FOLIO_DIFF, FOLIO_RATIO)
    print("lab", LAB_V, LAB_R, LAB_VM, LAB_VH, LAB_RM, LAB_RH, LAB_PRED, LAB_DPRED)
    print("drone", DRONE_T, DRONE_X, DRONE_VY, DRONE_SPEED)
    print("stairs", STAIR_N, STAIR_X1, STAIR_X)
    print("run2", RUN2_V, RUN2_R, RUN2_VM, RUN2_RM)
