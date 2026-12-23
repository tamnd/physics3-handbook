"""S14, Chapter 13, sections 7 and 8 (part W4): the numbers of 07-nla-atwood-lab and 08-nla-misconceptions, shared by
the figures s14-13-lab-... and s14-13-mis-... of these sections. The lab readings are SIMULATED. Run this file with
python3 (no numpy) to print every number that the text gives; the asserts check the numbers as printed in the text.
g is \\const{g}, 9.81 m/s^2.

SET-UP (lab:nla-atwood-bottles). A broom handle lies across the tops of two tall supports about 1.8 m above the floor,
taped down. Two clothesline pulleys hang from it 0.30 m apart, and one strong light string runs from the cap of
bottle 1 up over the first pulley, across to the second and down to the cap of bottle 2. The two bottles hang 0.30 m
apart, so they pass each other without touching (a 1.5 L bottle is about 9 cm across, wider than a pulley wheel).
The lighter bottle 1 stands on a cushion, held by a hand; the heavier bottle 2 hangs with its bottom 0.80 m above the
cushion (FALL). A phone films at 60 frames per second from about 2 m; Tracker reads the cap of bottle 2 in every
third frame (each 0.05 s), with a y axis that points down (origin at the top of a metre stick beside the path).

MODEL OF THE SIMULATION. A light string that does not stretch; the two pulleys together give a friction force F_f
(F_F = 0.20 N) that makes the tension on the heavy side larger than on the light side by F_f; no air drag. Then
    m2 g - F_T2 = m2 a,  F_T1 - m1 g = m1 a,  F_T2 - F_T1 = F_f  ->  a = ((m2 - m1) g - F_f) / (m1 + m2).
Five pairs with the same total mass M = 2.000 kg (PAIRS), three runs each. In each run the friction is
F_f (1 + 0.10 z) with z normal (the friction changes a little from run to run), the release falls at a random moment
between two frames, and each position has a normal scatter of 2 mm (the clicks), rounded to 1 mm. random.Random(1307).
The fit: the least-squares curve y = A t^2 + B t + C through the points of a run, from the first frame after the
release until the cap has fallen 0.75 m (the bottom is then 5 cm above the cushion); a = 2A, printed to 0.01 m/s^2.
For each pair: the mean of the three runs (to 0.001) and half their range; the uncertainty of every mean is the
largest half range of the five pairs (as in the ramp lab of chapter 3). The prediction for a light smooth pulley
a_0 = (m2 - m1) g / M; the gap a_0 - a for each pair; F_f = M times the mean gap, with M times half the range of the
five gaps as its uncertainty.

THE NUDGE RUN (the zero of the friction). Bottles of 1.000 kg and 1.000 kg + dm, dm in steps of 5 g; a gentle nudge
of about 0.2 m/s down; the run is 0.75 m. With F_f = 0.20 N: dm = 15 g slows almost to rest, 20 g keeps a steady speed,
25 g speeds up by about a third. So dm_0 = 20 g +- 5 g and F_f = dm_0 g = 0.20 N +- 0.05 N, found without the
five runs. Without a nudge the bottles stay at rest at 15 g and 20 g: the static friction at the pulleys is at least
the kinetic one (an assumption of the model).

MISCONCEPTIONS (08): the tensions on the two sides from the measured a of each pair, F_T1 = m1 (g + a) and
F_T2 = m2 (g - a), against the two weights m1 g and m2 g (fig:nla-mis-tensions); the example of 03 (0.50 kg and
0.60 kg over a light smooth pulley).
"""
import math
import random

G = 9.81                 # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ the set-up
ROD_H = 1.80             # m, the broom handle above the floor
PUL_GAP = 0.30           # m, between the two pulleys
FALL = 0.80              # m, the bottom of bottle 2 above the cushion at the start
FIT_FALL = 0.75          # m, the fit ends when the cap has fallen this far
BOTTLE_H = 0.31          # m, a 1.5 L bottle
CUSHION = 0.10           # m, its thickness

# ------------------------------------------------------------------------------------------------ the lab (SIMULATED)
SEED = 1307
F_F = 0.20               # N, the friction at the two pulleys (true value of the simulation)
FRIC_SD = 0.10           # the scatter of the friction from run to run
POS_SD = 0.002           # m, the clicks
FPS, EVERY = 60, 3
DT = EVERY / FPS         # s, 0.05
N_RUN = 3
SCALE = 0.001            # kg, the kitchen scale reads to 1 g
M_TOT = 2.000            # kg
PAIRS = [(0.950, 1.050), (0.900, 1.100), (0.850, 1.150), (0.800, 1.200), (0.750, 1.250)]
DM = [m2 - m1 for m1, m2 in PAIRS]
A0 = [d * G / M_TOT for d in DM]                         # m/s^2, a light smooth pulley
A_TRUE = [(d * G - F_F) / M_TOT for d in DM]             # m/s^2, with the friction


def run(rng, a):
    """One run: the times (from the first frame after the release) and positions y (m, down, rounded to 1 mm) of the
    frames that Tracker reads, until the cap has fallen FIT_FALL."""
    tau = rng.uniform(0.0, DT)          # the release came tau before the first frame
    y0 = 0.004                          # the cap starts 4 mm below the top of the stick
    ts, ys = [], []
    k = 0
    while True:
        t = k * DT
        s = 0.5 * a * (t + tau) ** 2
        if s > FIT_FALL:
            break
        ts.append(round(t, 4))
        ys.append(round(y0 + s + rng.gauss(0.0, POS_SD), 3))
        k += 1
    return ts, ys


def solve3(m, v):
    """Solve the 3 x 3 system m x = v by elimination."""
    m = [row[:] + [v[i]] for i, row in enumerate(m)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(3):
            if r != i:
                f = m[r][i] / m[i][i]
                m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return [m[i][3] / m[i][i] for i in range(3)]


def quad_fit(ts, ys):
    """The least-squares curve y = A t^2 + B t + C: gives back (A, B, C)."""
    s = [sum(t ** k for t in ts) for k in range(5)]
    r = [sum(y * t ** k for t, y in zip(ts, ys)) for k in range(3)]
    return tuple(solve3([[s[4], s[3], s[2]], [s[3], s[2], s[1]], [s[2], s[1], s[0]]], [r[2], r[1], r[0]]))


_rng = random.Random(SEED)
RUNS = []                # RUNS[i][j] = (ts, ys) of run j of pair i
for _d in DM:
    _row = []
    for _ in range(N_RUN):
        _f = F_F * (1 + FRIC_SD * _rng.gauss(0.0, 1.0))
        _row.append(run(_rng, (_d * G - _f) / M_TOT))
    RUNS.append(_row)

FITS = [[quad_fit(*r) for r in row] for row in RUNS]
A_RUN = [[round(2 * f[0], 2) for f in row] for row in FITS]           # printed to 0.01 m/s^2
MEAN = [sum(r) / len(r) for r in A_RUN]
MEAN_P = [round(x, 3) for x in MEAN]
HALF = [(max(r) - min(r)) / 2 for r in A_RUN]
DA = max(HALF)                                                        # the uncertainty of every mean
GAP = [a0 - m for a0, m in zip(A0, MEAN_P)]
GAP_MEAN = sum(GAP) / len(GAP)
GAP_HALF = (max(GAP) - min(GAP)) / 2
FF_GAP = M_TOT * GAP_MEAN
FF_GAP_U = M_TOT * GAP_HALF
A0_U = 2 * SCALE * G / M_TOT                                          # from dm +- 2 g

# the nudge run
NUDGE_V = 0.20           # m/s
NUDGE = {}
for _g in (0, 5, 10, 15, 20, 25, 30):
    _dm = _g * 1e-3
    _a = (_dm * G - F_F) / (2.000 + _dm)
    _v2 = NUDGE_V ** 2 + 2 * _a * FIT_FALL
    NUDGE[_g] = (_a, math.sqrt(_v2) if _v2 > 0 else 0.0, -NUDGE_V ** 2 / (2 * _a) if _a < 0 else None)
DM0, DM0_U = 0.020, 0.005
FF_NUDGE, FF_NUDGE_U = DM0 * G, DM0_U * G

# the prediction with the friction of the nudge run, and the test (the milestone)
A_PRED = [(d * G - FF_NUDGE) / M_TOT for d in DM]
A_PRED_U = A0_U + FF_NUDGE_U / M_TOT
DIFF = [m - p for m, p in zip(MEAN_P, A_PRED)]
PASS = [abs(d) <= DA + A_PRED_U for d in DIFF]
FAIL0 = [abs(a0 - m) > DA + A0_U for a0, m in zip(A0, MEAN_P)]

# the misconceptions: tensions from the measured accelerations (08)
T1 = [m1 * (G + a) for (m1, _), a in zip(PAIRS, MEAN_P)]
T2 = [m2 * (G - a) for (_, m2), a in zip(PAIRS, MEAN_P)]
W1 = [m1 * G for m1, _ in PAIRS]
W2 = [m2 * G for _, m2 in PAIRS]
# 03's example: 0.50 kg and 0.60 kg over a light smooth pulley
EX_A = (0.60 - 0.50) * G / 1.10
EX_T = 2 * 0.50 * 0.60 * G / 1.10
# time to fall the 0.80 m of the lab at the smallest and largest measured a
T_FALL = [math.sqrt(2 * FALL / a) for a in (MEAN_P[0], MEAN_P[-1])]
V_LAND = math.sqrt(2 * MEAN_P[-1] * FALL)
COAST = V_LAND ** 2 / (2 * G)


# ------------------------------------------------------------------------------------------------ the numbers of the text
assert [f"{a:.4f}" for a in A0] == ["0.4905", "0.9810", "1.4715", "1.9620", "2.4525"]
assert A_RUN == [[0.40, 0.40, 0.38], [0.86, 0.89, 0.87], [1.36, 1.37, 1.36], [1.84, 1.86, 1.85], [2.34, 2.36, 2.38]]
assert [f"{m:.3f}" for m in MEAN_P] == ["0.393", "0.873", "1.363", "1.850", "2.360"]
assert [f"{h:.3f}" for h in HALF] == ["0.010", "0.015", "0.005", "0.010", "0.020"] and f"{DA:.3f}" == "0.020"
assert [f"{g:.4f}" for g in GAP] == ["0.0975", "0.1080", "0.1085", "0.1120", "0.0925"]
assert f"{GAP_MEAN:.4f} {FF_GAP:.4f} {FF_GAP_U:.4f}" == "0.1037 0.2074 0.0195" and abs(GAP_HALF - 0.00975) < 1e-9
assert f"{A0_U:.4f} {FF_NUDGE:.3f} {FF_NUDGE_U:.2f} {FF_NUDGE_U / M_TOT:.4f}" == "0.0098 0.196 0.05 0.0245"
assert NUDGE[15][1] < 0.03 and NUDGE[20][0] < 0 < NUDGE[25][0] and abs(NUDGE[20][1] / NUDGE_V - 1) < 0.05
assert 1.3 < NUDGE[25][1] / NUDGE_V < 1.4                      # speeds up by about a third
assert f"{A_PRED[3]:.3f} {A_PRED_U:.3f} {abs(DIFF[3]):.3f} {DA + A_PRED_U:.3f}" == "1.864 0.034 0.014 0.054"
assert f"{A0[3] - MEAN_P[3]:.3f} {DA + A0_U:.3f}" == "0.112 0.030"
assert all(PASS) and all(FAIL0)
assert [len(r[0][0]) for r in RUNS] == [38, 27, 21, 18, 16] and min(len(t) for row in RUNS for t, _ in row) == 16
assert max(len(t) for row in RUNS for t, _ in row) == 40
assert f"{FITS[4][0][0]:.3f} {2 * FITS[4][0][0]:.2f}" == "1.168 2.34"
_tf = [math.sqrt(2 * FIT_FALL / a) for a in (MEAN_P[-1], MEAN_P[0])]
assert f"{_tf[0]:.1f} {_tf[1]:.1f}" == "0.8 2.0"
assert f"{100 * GAP[4] / MEAN_P[4]:.0f} {100 * GAP[0] / MEAN_P[0]:.0f}" == "4 25"
assert 9.1 < min(T1) and max(T2) < 9.9
V_FIT = math.sqrt(2 * MEAN_P[-1] * FIT_FALL)                  # the fastest speed in a fit
DRAG = 0.5 * 1.2 * 1.0 * math.pi * 0.045 ** 2 * V_FIT ** 2     # N, C = 1, a bottle 9 cm across
assert f"{V_FIT:.1f} {DRAG:.3f}" == "1.9 0.014" and DRAG < F_F / 10
WHEELS = 2 * 0.5 * 0.015                                       # kg, two discs of 15 g act as half their mass
assert WHEELS / M_TOT < 0.01


if __name__ == "__main__":
    print(f"M = {M_TOT} kg, F_f = {F_F} N, gap F_f/M = {F_F / M_TOT:.4f} m/s^2")
    for (m1, m2), row, fr, ar in zip(PAIRS, RUNS, FITS, A_RUN):
        for (ts, ys), f, a in zip(row, fr, ar):
            print(f"{m1:.3f}/{m2:.3f}: pts {len(ts)} t_end {ts[-1]:.2f} y_end {ys[-1]:.3f} A {f[0]:.4f} B {f[1]:.4f}"
                  f" C {f[2]:.4f} -> a {a:.2f}")
    for (m1, m2), a0, at, ar, mn, mp, h, gp in zip(PAIRS, A0, A_TRUE, A_RUN, MEAN, MEAN_P, HALF, GAP):
        print(f"{m1:.3f}/{m2:.3f}: a0 {a0:.4f} true {at:.4f} runs {ar} mean {mn:.4f} -> {mp:.3f} half {h:.3f}"
              f" gap {gp:.4f}")
    print(f"da = {DA:.3f}; a0 +- {A0_U:.4f}; gap mean {GAP_MEAN:.4f} half {GAP_HALF:.4f}; F_f = {FF_GAP:.4f} +- "
          f"{FF_GAP_U:.4f} N")
    for g_, (a_, v_, s_) in NUDGE.items():
        print(f"nudge dm {g_} g: a {a_:+.4f} m/s^2, v after {FIT_FALL} m {v_:.3f} m/s, stops after {s_}")
    print(f"nudge F_f = {FF_NUDGE:.4f} +- {FF_NUDGE_U:.4f} N")
    for (m1, m2), p, mp, d, ok, f0 in zip(PAIRS, A_PRED, MEAN_P, DIFF, PASS, FAIL0):
        print(f"{m1:.3f}/{m2:.3f}: pred {p:.4f} +- {A_PRED_U:.4f} meas {mp:.3f} +- {DA:.3f} diff {d:+.4f} "
              f"pass {ok} frictionless fails {f0}")
    for (m1, m2), t1, t2, w1, w2 in zip(PAIRS, T1, T2, W1, W2):
        print(f"{m1:.3f}/{m2:.3f}: W1 {w1:.3f} T1 {t1:.3f} T2 {t2:.3f} W2 {w2:.3f} T2-T1 {t2 - t1:.3f}")
    print(f"ex 03: a {EX_A:.4f} T {EX_T:.4f}, weights {0.5 * G:.4f} {0.6 * G:.4f}")
    print(f"fall times {T_FALL[0]:.3f} {T_FALL[1]:.3f} s; frames at 60 fps {T_FALL[0] * 60:.0f} {T_FALL[1] * 60:.0f};"
          f" landing {V_LAND:.3f} m/s; coast {COAST:.3f} m")
