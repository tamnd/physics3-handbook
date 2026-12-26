"""F5, Chapter 1, the lab of a phone in free fall: simulated readings of the accelerometer, and their analysis.

The readings are simulated, not measured. Five drops of a phone from a mark 0.800 m above a cushion are sampled at
400 Hz for 1.5 s each. The hand holds the bottom of the phone at the mark with a scatter of 4 mm from drop to drop.
At rest the magnitude of the acceleration reads 9.81 m/s² with a scatter of 0.04 m/s². In flight it reads the length
of a vector of three normal errors of 0.05 m/s² each. The release comes at a random time from 0.4 to 0.6 s, and the
flight lasts sqrt(2h/g) for the height h of that drop, with g = 9.80665 m/s² and no air. On the cushion
the reading rises as a half sine of 45 m/s² and 0.05 s, and then rings down to 9.81 m/s². The function interval
repeats Interval of examples/F5/freefall step for step. The asserts check the numbers that the text prints.
"""
import math

import numpy as np

G = 9.80665          # m/s²
H = 0.800            # m, the drop of the lab
UH = 0.003           # m, the standard uncertainty of the mark, read on a tape
HOLD = 0.004         # m, the scatter of the height of the hand from drop to drop
RATE = 400           # Hz
DT = 1 / RATE        # s, the sample period
N = 600              # samples in one record, 1.5 s
THR = 3.0            # m/s², the threshold of free fall
TF = math.sqrt(2 * H / G)   # s, the time of the fall from the mark
SEED = 1224
DROPS = 5


def record(rng):
    """One simulated record: the times and the magnitude of the acceleration."""
    t = np.arange(N) * DT
    h = H + HOLD * rng.standard_normal()   # the height of this drop
    t0 = 0.4 + 0.2 * rng.random()          # the release
    tc = t0 + math.sqrt(2 * h / G)         # the contact with the cushion
    a = np.empty(N)
    for i, ti in enumerate(t):
        if ti < t0:
            a[i] = 9.81 + 0.04 * rng.standard_normal()
        elif ti < tc:
            a[i] = math.sqrt(np.sum((0.05 * rng.standard_normal(3)) ** 2))
        elif ti < tc + 0.05:
            a[i] = 45 * math.sin(math.pi * (ti - tc) / 0.05) + 0.3 * rng.standard_normal()
        else:
            s = ti - tc - 0.05
            a[i] = 9.81 + 6 * math.exp(-s / 0.03) * math.cos(2 * math.pi * 15 * s) + 0.04 * rng.standard_normal()
    return t, a, t0, tc, h


def interval(t, a, thr):
    """The longest run of readings below thr: its first reading and the first reading after it, as Interval."""
    best, first, start, end = -1.0, -1, 0.0, 0.0
    for i in range(len(a)):
        if a[i] < thr:
            if first < 0:
                first = i
            continue
        if first >= 0 and t[i] - t[first] > best:
            best, start, end = t[i] - t[first], t[first], t[i]
        first = -1
    return start, end


_rng = np.random.default_rng(SEED)
RECORDS = [record(_rng) for _ in range(DROPS)]
EDGES = [interval(r[0], r[1], THR) for r in RECORDS]
TIMES = [e - s for s, e in EDGES]
NSAMP = [round(x / DT) for x in TIMES]
MEAN = sum(TIMES) / DROPS
SD = math.sqrt(sum((x - MEAN) ** 2 for x in TIMES) / (DROPS - 1))
UA = SD / math.sqrt(DROPS)
UT_H = TF * UH / (2 * H)                    # the uncertainty of the predicted time from that of h
DIFF = MEAN - TF
U_DIFF = math.sqrt(UA ** 2 + UT_H ** 2)

# the delay of the end: the half sine of 45 m/s² over 0.05 s passes 3 m/s² this long after the contact
DELAY = 0.05 / math.pi * math.asin(THR / 45)

assert f"{TF:.6f}" == "0.403924"
assert f"{DELAY * 1000:.2f}" == "1.06"
assert NSAMP == [163, 161, 162, 162, 162]
assert [f"{s:.4f}" for s, _ in EDGES] == ["0.5875", "0.5025", "0.4925", "0.5825", "0.4975"]
assert [f"{e:.4f}" for _, e in EDGES] == ["0.9950", "0.9050", "0.8975", "0.9875", "0.9025"]
assert f"{MEAN:.6f}" == "0.405000" and f"{SD * 1000:.2f}" == "1.77" and f"{UA * 1000:.2f}" == "0.79"
assert f"{UT_H * 1000:.2f}" == "0.76" and f"{DIFF * 1000:.2f}" == "1.08" and f"{U_DIFF * 1000:.2f}" == "1.09"
