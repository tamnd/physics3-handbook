"""A1, Chapter 13, fig:exo-lab-depths (lab:exo-desk-transit). A simulated record of the desk transit, not
measurements: left, the light at the sensor, less the light of the room, for the three balls, ten swings each;
right, the depth of the dips against the ratio of the areas, with the fitted line through the origin and the line
of slope 1.

The set-up of the sample record of the lab: a bulb of D = 9.5 cm at H = 60.0 cm above the sensor, balls of d = 4.0,
4.3 and 6.0 cm at h = 50.0 cm, and the levels E1 and E2 of its table (853 and 649, 852 and 616, 854 and 392 lx).
Each ball swings on a thread of 30 cm from the arm of the lamp, with the period 2 pi sqrt(L/g) = 1.10 s and an
amplitude of 12 cm, taken as a straight line at the height h, and passes under the bulb twice in each period. Seen from the sensor the bulb and the ball are disks of the angular
radii D/(2H) and d/(2h); the light falls by (E1 - E2) times the share of the disk of the ball that lies on the
disk of the bulb. The readings come 50 times a second, with a Gaussian noise of 4 lx from a fixed seed.

Numbers checked below: the ratios (d H/(D h))^2 = 0.255, 0.295 and 0.574 and the depths 0.239, 0.277 and 0.541
(the table); every ball lies inside the disk of the bulb at the middle of a dip, so the dips reach E2; ten dips
for each ball;
the slope of the line through the origin 0.94 with the uncertainty 0.006 / sqrt(sum x^2) = 0.01 (the text).
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D, H, HB = 9.5, 60.0, 50.0
BALLS = [("table tennis", 4.0, 853.0, 649.0), ("golf", 4.3, 852.0, 616.0), ("rubber", 6.0, 854.0, 392.0)]
RATIO = np.array([(d * H / (D * HB)) ** 2 for _, d, _, _ in BALLS])
DEPTH = np.array([(e1 - e2) / e1 for _, _, e1, e2 in BALLS])
assert [round(float(x), 3) for x in RATIO] == [0.255, 0.295, 0.574]
assert [round(float(x), 3) for x in DEPTH] == [0.239, 0.277, 0.541]
RB = D / (2 * H)
assert all(d / (2 * HB) < RB for _, d, _, _ in BALLS)
SLOPE = float(np.sum(RATIO * DEPTH) / np.sum(RATIO ** 2))
ERR = 0.006
assert round(SLOPE, 2) == 0.94 and round(ERR / math.sqrt(float(np.sum(RATIO ** 2))), 2) == 0.01

L, AMP, RATE, NOISE, GAP = 0.30, 12.0, 50, 4.0, 7.0      # L in m, AMP in cm
PERIOD = 2 * math.pi * math.sqrt(L / 9.81)
assert round(PERIOD, 2) == 1.10


def overlap(dist, r1: float, r2: float):
    """The area shared by two disks of radii r1 and r2 whose centres are dist apart."""
    dist = np.asarray(dist, float)
    out = np.zeros_like(dist)
    inner = dist <= abs(r1 - r2)
    out[inner] = math.pi * min(r1, r2) ** 2
    part = (dist > abs(r1 - r2)) & (dist < r1 + r2)
    d = dist[part]
    a1 = r1 * r1 * np.arccos(np.clip((d * d + r1 * r1 - r2 * r2) / (2 * d * r1), -1, 1))
    a2 = r2 * r2 * np.arccos(np.clip((d * d + r2 * r2 - r1 * r1) / (2 * d * r2), -1, 1))
    a3 = 0.5 * np.sqrt(np.clip((-d + r1 + r2) * (d + r1 - r2) * (d - r1 + r2) * (d + r1 + r2), 0, None))
    out[part] = a1 + a2 - a3
    return out


RNG = np.random.default_rng(1306)
T_ALL, E_ALL = [], []
for j, (_, d, e1, e2) in enumerate(BALLS):
    t = np.arange(0, 5 * PERIOD, 1 / RATE)
    x = AMP * np.sin(2 * math.pi * t / PERIOD + math.pi / 2)
    rb = d / (2 * HB)
    share = overlap(np.abs(x) / HB, RB, rb) / (math.pi * rb * rb)
    T_ALL.append(t + j * GAP)
    E_ALL.append(e1 - (e1 - e2) * share + RNG.normal(0, NOISE, len(t)))
T1 = np.arange(0, 5 * PERIOD, 1 / RATE)
OFF = np.abs(AMP * np.sin(2 * math.pi * T1 / PERIOD + math.pi / 2)) > (RB + 3.0 / HB) * HB
assert int(np.sum(np.diff(OFF.astype(int)) == -1)) + (0 if OFF[0] else 1) == 10

ALT = ("Two panels. a, the light at the sensor, from 300 to 900 lux, against time over 20 seconds, in three runs "
       "of about 5.5 seconds. Each run is flat near 850 lux between ten dips: to about 650 lux "
       "for the table tennis ball, 615 for the golf ball and 390 for the rubber ball. b, the depth of the dips, "
       "from 0 to 0.6, against the ratio of the areas from 0 to 0.6: three dots with small error bars at 0.255, "
       "0.295 and 0.574 lie on a solid line through the origin of slope 0.94, a little below a dashed line of "
       "slope 1.")


@figure("a1-13-lab-depths", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def lab_depths(a, b):
    f = ph.Frame(a, (0.0, 20.0), (300.0, 900.0), box=(0, 0, 4.4, 3.2))
    f.axes("t", r"E - E_0", "s", "lx", xticks=[0, 5, 10, 15, 20], yticks=[300, 500, 700, 900], grid=True)
    for t, e in zip(T_ALL, E_ALL):
        f.curve((t, e), color="ink", width=0.6)
    a.caption = "the light at the sensor"
    g = ph.Frame(b, (0.0, 0.6), (0.0, 0.6), box=(0, 0, 3.2, 3.2))
    g.axes(r"(dH/Dh)^2", r"\delta", xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 0.2, 0.4, 0.6], grid=True)
    g.curve(lambda x: x, color="ink", width=style.CTRL, dash="dashed")
    g.curve(lambda x: SLOPE * x, color="accent", width=style.CURVE)
    g.errorbars(RATIO, DEPTH, yerr=ERR, color="ink")
    b.caption = "depth against the ratio of the areas"
