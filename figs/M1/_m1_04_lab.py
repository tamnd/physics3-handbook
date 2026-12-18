"""M1, Chapter 4: the simulated record of lab:coffee-filters, shared by fig:filter-fall-tracks and fig:filter-vt-vs-mass.

A simulated record, not a measurement. Stacks of 1 to 5 nested filters (1.0 g each, C_D A = 0.0135 m^2, the filter
model of _m1_04.py) fall 2 m from rest. Each stack falls five times. The terminal speed of each drop differs from the
model by a random 3 percent (a filter that tilts, a draught), and each position that Tracker reads has a random error
of 3 mm. The video has 30 frames per second. The speed of a drop is the slope of a straight line fitted to its
positions in the last metre of the fall. The record of a stack is the mean of its five speeds, with the standard
error of the mean. The weighted fit of ln v_t against ln m gives the slope 0.495 +- 0.009, with chi-square 2.1 for
3 degrees of freedom.
"""

import math

from _m1_04 import FILTER_M, G, Noise, fall_time, filter_vt, lfit, tanh_y, wfit

SEED = 1
DROPS = 5
SD_V = 0.03          # the spread of the terminal speed from drop to drop
SD_Y = 0.003         # m, the error of a position read in Tracker
FPS = 30
HEIGHT = 2.0         # m


def runs(seed=SEED):
    """For n = 1 to 5: (n, mean speed, standard error, the five speeds, the tracks of the five drops).
    A track is a list of (t, y), with y the distance fallen."""
    rng = Noise(seed)
    out = []
    for n in range(1, 6):
        vs, tracks = [], []
        for _ in range(DROPS):
            vt = filter_vt(n) * (1 + rng.normal(SD_V))
            T = fall_time(vt, HEIGHT)
            ts = [i / FPS for i in range(int(T * FPS) + 1)]
            ys = [tanh_y(vt, t) + rng.normal(SD_Y) for t in ts]
            sel = [(t, y) for t, y in zip(ts, ys) if y > HEIGHT / 2]
            m, c, sm, sc = lfit([a for a, b in sel], [b for a, b in sel])
            vs.append(m)
            tracks.append(list(zip(ts, ys)))
        mean = sum(vs) / DROPS
        sd = math.sqrt(sum((v - mean) ** 2 for v in vs) / (DROPS - 1))
        out.append((n, mean, sd / math.sqrt(DROPS), vs, tracks))
    return out


RUNS = runs()
MASS = [n * FILTER_M for n, *_ in RUNS]
VT = [v for _, v, *_ in RUNS]
DVT = [e for _, _, e, *_ in RUNS]
SLOPE, ICPT, DSLOPE, DICPT, CHI2 = wfit([math.log(m) for m in MASS], [math.log(v) for v in VT],
                                       [e / v for v, e in zip(VT, DVT)])
assert abs(SLOPE - 0.495) < 0.001 and abs(DSLOPE - 0.009) < 0.001 and abs(CHI2 - 2.12) < 0.01, (SLOPE, DSLOPE, CHI2)
assert [round(v, 2) for v in VT] == [1.10, 1.57, 1.87, 2.19, 2.44], VT
assert abs(filter_vt(1) - 1.10) < 0.005 and abs(G) > 9
