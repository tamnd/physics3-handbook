"""S14, Chapter 2, sections 4 to 7 and their problems: the data shared by the figures of fork B.

The made-up and the simulated readings are marked as such, as the captions and the text say.
"""

import itertools

import numpy as np

# 04-vel-instantaneous: a cart that rolls from rest down a slope, x = 0.5 t^2 (x in m, t in s). The chords start at
# P (2 s, 2 m); their slopes are 3.0, 2.5 and 2.25 m/s, and the tangent at P has the slope 2.0 m/s.
def cart_x(t):
    return 0.5 * t * t


P_T = 2.0
CHORD_ENDS = [4.0, 3.0, 2.5]
TANGENT_SLOPE = P_T
assert [round((cart_x(t) - cart_x(P_T)) / (t - P_T), 2) for t in CHORD_ENDS] == [3.0, 2.5, 2.25]

# 04-vel-instantaneous: the walk of Mai (made up): away to 30 m in 20 s, a stop of 10 s, back to the gate in 15 s.
WALK = [(0, 0), (20, 30), (30, 30), (45, 0)]
WALK_V = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(WALK, WALK[1:])]
assert WALK_V == [1.5, 0.0, -2.0]

# 05-vel-relative, ex:vel-cars-meet: car A from 0 at 20 m/s, car B from 900 m at -25 m/s; they meet at 20 s, 400 m.
CAR_A, CAR_B, GAP = 20.0, -25.0, 900.0
MEET_T = GAP / (CAR_A - CAR_B)
MEET_X = CAR_A * MEET_T
assert (MEET_T, MEET_X, GAP + CAR_B * MEET_T) == (20.0, 400.0, 400.0)

# 06-vel-tracker-lab: SIMULATED positions of a toy car, one each 0.2 s (every sixth frame at 30 frames per second).
# Made with numpy, default_rng(52), from a true velocity of 0.36 m/s and x = 0.150 m at t = 0, with a scatter
# (standard deviation) of 0.005 m for the clicks, rounded to 0.001 m. Each position has an error bar of 0.01 m.
LAB_T = [round(0.2 * k, 1) for k in range(11)]
LAB_X = [0.146, 0.223, 0.294, 0.366, 0.440, 0.513, 0.583, 0.655, 0.720, 0.801, 0.868]
LAB_SIGMA = 0.01


def simulate(seed, v, x0, ts, sd=0.005):
    """Simulated positions: a steady velocity v from x0, with a normal scatter sd, rounded to 1 mm."""
    rng = np.random.default_rng(seed)
    ts = np.asarray(ts, float)
    return [float(x) for x in np.round(x0 + v * ts + rng.normal(0, sd, ts.size), 3)]


assert simulate(52, 0.36, 0.150, LAB_T) == LAB_X


def extreme_lines(ts, xs, e):
    """The steepest and the least steep lines that pass through all the error bars of half-length e, as
    (slope, intercept) pairs. Each of them touches the ends of two bars, so it is enough to try the lines through
    each pair of bar ends."""
    ends = [(t, x + s * e) for t, x in zip(ts, xs) for s in (-1, 1)]
    good = []
    for (t1, x1), (t2, x2) in itertools.combinations(ends, 2):
        if t1 == t2:
            continue
        m = (x2 - x1) / (t2 - t1)
        b = x1 - m * t1
        if all(abs(m * t + b - x) <= e + 1e-12 for t, x in zip(ts, xs)):
            good.append((m, b))
    return max(good), min(good)


LAB_STEEP, LAB_FLAT = extreme_lines(LAB_T, LAB_X, LAB_SIGMA)
assert f"{LAB_STEEP[0]:.3f}" == "0.369" and f"{LAB_FLAT[0]:.3f}" == "0.353"
assert f"{(LAB_STEEP[0] - LAB_FLAT[0]) / 2:.3f}" == "0.008"

# Problems, exr:vel-lab-fit: a second SIMULATED run, a slower car, one point each 0.4 s. default_rng(117), true
# velocity 0.25 m/s, x = 0.100 m at t = 0, scatter 0.005 m, error bars of 0.01 m. Trend line 0.250 m/s; the
# steepest and the least steep lines through the bars have 0.2575 and 0.2438 m/s, so 0.250 +- 0.007 m/s.
RUN2_T = [round(0.4 * k, 1) for k in range(7)]
RUN2_X = [0.100, 0.205, 0.293, 0.408, 0.499, 0.597, 0.703]
assert simulate(117, 0.25, 0.100, RUN2_T) == RUN2_X
