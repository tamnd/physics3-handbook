"""S14, Chapter 3, sections 5 to 7 and their problems: the data shared by the figures of fork B.

HC_*: the typical stopping distances of The Highway Code, Rule 126 (data/S14/highway-code-stopping). The speeds are in
mph; 1 mph is 1609.344 m in 3600 s, which is exactly 0.44704 m/s. The fit d/v = t_r + v/(2a) is a straight line of
d/v against v, from all six rows; the worked example ex:acc-two-rows takes the rows at 30 mph and 70 mph.

The simulated readings of the ramp lab are marked as such, as the captions and the text say.
"""

import itertools
import os

import numpy as np

MPH = 0.44704   # m/s in one mile per hour, exact

# ------------------------------------------------------------------------------------------------ the Highway Code
HC_MPH = [20, 30, 40, 50, 60, 70]
HC_THINK = [6, 9, 12, 15, 18, 21]      # m
HC_BRAKE = [6, 14, 24, 38, 55, 75]     # m
HC_STOP = [12, 23, 36, 53, 73, 96]     # m
assert [a + b for a, b in zip(HC_THINK, HC_BRAKE)] == HC_STOP
HC_V = [MPH * m for m in HC_MPH]       # m/s


def _extract_check():
    """The numbers above are the numbers of extract/stopping.csv of the data set."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "data", "S14", "highway-code-stopping", "extract", "stopping.csv")
    if not os.path.exists(path):
        return
    rows = [line.strip().split(",") for line in open(path, encoding="utf-8") if line.strip()][1:]
    assert [int(r[0]) for r in rows] == HC_MPH
    assert [int(r[2]) for r in rows] == HC_THINK
    assert [int(r[3]) for r in rows] == HC_BRAKE
    assert [int(r[4]) for r in rows] == HC_STOP


_extract_check()


def line_fit(xs, ys):
    """The least squares line y = m x + b (no weights), as (m, b)."""
    m, b = np.polyfit(np.asarray(xs, float), np.asarray(ys, float), 1)
    return float(m), float(b)


# The fit of all six rows: d/v = t_r + v/(2a).
HC_DV = [d / v for d, v in zip(HC_STOP, HC_V)]
HC_SLOPE, HC_TR = line_fit(HC_V, HC_DV)
HC_A = 1 / (2 * HC_SLOPE)
assert f"{HC_TR:.2f}" == "0.66" and f"{HC_SLOPE:.4f}" == "0.0767" and f"{HC_A:.2f}" == "6.52", (HC_TR, HC_A)


def hc_stop(v, tr=HC_TR, a=HC_A):
    return v * tr + v * v / (2 * a)


# the fit is within 0.4 m of each row
assert max(abs(hc_stop(v) - d) for v, d in zip(HC_V, HC_STOP)) < 0.4


# The thinking time and the deceleration from each column alone.
HC_TR_ROWS = [d / v for d, v in zip(HC_THINK, HC_V)]
HC_A_ROWS = [v * v / (2 * d) for d, v in zip(HC_BRAKE, HC_V)]
assert all(f"{t:.3f}" == "0.671" for t in HC_TR_ROWS)
assert [f"{a:.1f}" for a in HC_A_ROWS] == ["6.7", "6.4", "6.7", "6.6", "6.5", "6.5"], HC_A_ROWS

# ex:acc-two-rows: the rows at 30 mph and 70 mph, divided by v, as two equations in t_r and 1/(2a).
V1, V2 = MPH * 30, MPH * 70
Q1, Q2 = 23 / V1, 96 / V2
TWO_B = (Q2 - Q1) / (V2 - V1)
TWO_TR = Q1 - V1 * TWO_B
TWO_A = 1 / (2 * TWO_B)
assert f"{V1:.2f} {V2:.2f} {Q1:.3f} {Q2:.3f}" == "13.41 31.29 1.715 3.068", (V1, V2, Q1, Q2)
assert f"{TWO_B:.4f} {TWO_TR:.2f} {TWO_A:.2f}" == "0.0757 0.70 6.61", (TWO_B, TWO_TR, TWO_A)

# fig:acc-stopping-vt: a stop from 30 mph with the numbers of its row: 9 m of thinking, then 14 m of braking.
VT_V = V1
VT_TR = 9 / VT_V
VT_TB = 2 * 14 / VT_V
VT_A = VT_V / VT_TB
assert f"{VT_TR:.2f} {VT_TB:.2f} {VT_A:.1f}" == "0.67 2.09 6.4", (VT_TR, VT_TB, VT_A)

# ------------------------------------------------------------------------------------------------ the ramp lab
# 06-acc-ramp-lab: SIMULATED hand times of a ball that rolls from rest down a board. Made with numpy, default_rng(336),
# from a true acceleration of 0.40 m/s^2, with a normal scatter (standard deviation) of 0.05 s for each hand time,
# rounded to 0.01 s. Five distances, three times each. With three times each, half the range is rough, so every mean
# time gets the largest half range of the five sets, RAMP_U = 0.05 s.
RAMP_A = 0.40
RAMP_SD = 0.05
RAMP_X = [0.30, 0.60, 0.90, 1.20, 1.50]


def simulate_times(seed, a, xs, n=3, sd=RAMP_SD):
    """Simulated hand times: t = sqrt(2 x / a) for each distance, n times, with a normal scatter sd, to 0.01 s."""
    rng = np.random.default_rng(seed)
    out = []
    for x in xs:
        t = np.sqrt(2 * x / a)
        out.append([float(v) for v in np.round(t + rng.normal(0, sd, n), 2)])
    return out


RAMP_T = simulate_times(336, RAMP_A, RAMP_X)


def mean_half_range(ts):
    """The mean and half the range of a set of readings, the rule of Chapter 1."""
    return sum(ts) / len(ts), (max(ts) - min(ts)) / 2


RAMP_MEAN = [mean_half_range(ts)[0] for ts in RAMP_T]
RAMP_HALF = [mean_half_range(ts)[1] for ts in RAMP_T]
RAMP_U = max(RAMP_HALF)
RAMP_T2 = [t * t for t in RAMP_MEAN]
# the uncertainty of t^2: from (t - dt)^2 to (t + dt)^2, half of it is 2 t dt
RAMP_T2_ERR = [2 * t * RAMP_U for t in RAMP_MEAN]
RAMP_FIT = line_fit(RAMP_T2, RAMP_X)


def extreme_lines_x(xs, ys, ex):
    """The steepest and the least steep lines y = m x + b that pass through all the horizontal error bars (half
    length ex[k] at the point k), as (m, b) pairs. Each of them touches the ends of two bars, so it is enough to try
    the lines through each pair of bar ends."""
    ends = [(x + s * e, y) for x, y, e in zip(xs, ys, ex) for s in (-1, 1)]
    good = []
    for (x1, y1), (x2, y2) in itertools.combinations(ends, 2):
        if abs(x1 - x2) < 1e-12 or abs(y1 - y2) < 1e-12:
            continue
        m = (y2 - y1) / (x2 - x1)
        b = y1 - m * x1
        if all(abs((y - b) / m - x) <= e + 1e-12 for x, y, e in zip(xs, ys, ex)):
            good.append((m, b))
    return max(good), min(good)


RAMP_STEEP, RAMP_FLAT = extreme_lines_x(RAMP_T2, RAMP_X, RAMP_T2_ERR)
assert RAMP_T == [[1.22, 1.17, 1.27], [1.75, 1.69, 1.72], [2.12, 2.15, 2.11], [2.42, 2.48, 2.43], [2.73, 2.75, 2.73]]
assert [f"{t:.3f}" for t in RAMP_MEAN] == ["1.220", "1.720", "2.127", "2.443", "2.737"]
assert [f"{t:.2f}" for t in RAMP_HALF] == ["0.05", "0.03", "0.02", "0.03", "0.01"]
assert f"{RAMP_U:.3f}" == "0.050"
assert [f"{t:.2f}" for t in RAMP_T2] == ["1.49", "2.96", "4.52", "5.97", "7.49"]
assert [f"{e:.2f}" for e in RAMP_T2_ERR] == ["0.12", "0.17", "0.21", "0.24", "0.27"]
assert f"{RAMP_FIT[0]:.4f} {RAMP_FIT[1]:.3f}" == "0.1998 0.004"
assert f"{RAMP_STEEP[0]:.4f} {RAMP_FLAT[0]:.4f}" == "0.2141 0.1876"
assert f"{(RAMP_STEEP[0] - RAMP_FLAT[0]) / 2:.4f}" == "0.0132"
assert f"{2 * RAMP_FIT[0]:.3f} {RAMP_STEEP[0] - RAMP_FLAT[0]:.3f}" == "0.400 0.026"

# Problems, exr:acc-lab-second: a second SIMULATED run on a steeper board, true a = 0.60 m/s^2, default_rng(404),
# the same scatter, the same distances. Only the means go into the problem.
RUN2_A = 0.60
RUN2_T = simulate_times(404, RUN2_A, RAMP_X)
RUN2_MEAN = [round(mean_half_range(ts)[0], 2) for ts in RUN2_T]
assert RUN2_MEAN == [1.0, 1.43, 1.74, 2.01, 2.21]

# ------------------------------------------------------------------------------------------------ Galileo
# Two New Sciences, Third Day, Theorem II, Corollary I (Crew and de Salvio 1914, p. 175): in equal times from rest the
# distances go as 1, 3, 5, 7, and the totals as 1, 4, 9, 16 (data/S14/galileo-1638-ramp).
ODD = [1, 3, 5, 7]
TOTAL = list(itertools.accumulate(ODD))
assert TOTAL == [1, 4, 9, 16] == [n * n for n in range(1, 5)]

# Problems, exr:acc-flash: a ball on a ramp, photographed each 0.50 s from rest (made up, a = 0.80 m/s^2), positions
# to 0.001 m.
FLASH_DT, FLASH_A = 0.50, 0.80
FLASH_X = [round(0.5 * FLASH_A * (FLASH_DT * k) ** 2, 3) for k in range(5)]
assert FLASH_X == [0.0, 0.1, 0.4, 0.9, 1.6]

# ------------------------------------------------------------------------------------------------ misconceptions
# 07-acc-misconceptions, fig:acc-mis-turn: a ball rolled up a straight ramp (made up), x up the ramp, v0 = 1.2 m/s,
# a = -0.4 m/s^2 for 6 s. It stops for an instant at 3 s, 1.8 m up, and is back at the start at 6 s.
TURN_V0, TURN_A, TURN_T = 1.2, -0.4, 6
TURN_TS = list(range(TURN_T + 1))
TURN_X = [round(TURN_V0 * t + 0.5 * TURN_A * t * t, 6) for t in TURN_TS]
TURN_V = [round(TURN_V0 + TURN_A * t, 6) for t in TURN_TS]
assert TURN_X == [0.0, 1.0, 1.6, 1.8, 1.6, 1.0, 0.0] and TURN_V[3] == 0.0

# fig:acc-mis-area: a walk to a shop and back (made up): +1.5 m/s for 40 s, then -1.5 m/s for 40 s.
WALK_V, WALK_T = 1.5, 40
WALK_OUT = WALK_V * WALK_T
assert WALK_OUT == 60.0

if __name__ == "__main__":
    print("HC v", [f"{v:.2f}" for v in HC_V])
    print("HC d/v", [f"{q:.3f}" for q in HC_DV])
    print("HC fit slope", HC_SLOPE, "t_r", HC_TR, "a", HC_A)
    print("HC fit d", [f"{hc_stop(v):.1f}" for v in HC_V])
    print("HC a rows", [f"{a:.2f}" for a in HC_A_ROWS])
    print("two rows", V1, V2, Q1, Q2, TWO_B, TWO_TR, TWO_A)
    print("vt", VT_TR, VT_TB, VT_A)
    print("ramp t", RAMP_T)
    print("ramp mean", [f"{t:.3f}" for t in RAMP_MEAN], "half", [f"{h:.3f}" for h in RAMP_HALF])
    print("ramp t2", [f"{t:.3f}" for t in RAMP_T2], "err", [f"{e:.3f}" for e in RAMP_T2_ERR])
    print("ramp fit", RAMP_FIT, "a", 2 * RAMP_FIT[0])
    print("steep", RAMP_STEEP, "flat", RAMP_FLAT, "a", 2 * RAMP_STEEP[0], 2 * RAMP_FLAT[0])
    print("run2", RUN2_T, RUN2_MEAN)
