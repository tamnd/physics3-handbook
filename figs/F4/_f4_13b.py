"""Shared numbers of F4, Chapter 13, part 2: light, the action of a pendulum and the marble race lab.

The pond (section 5): a lamp a = 1.20 m above the water, a pebble b = 0.80 m deep and D = 1.50 m along, n = 1.333 for
water, c = 2.998e8 m/s. The ray enters at x = 1.047 m, at 41.1 and 29.5 degrees from the upright line, in 9.400 ns;
the straight line enters at 0.90 m and takes 9.450 ns.
pond_time(x)           the time in ns of the ray that enters the water at x.

The pendulum (section 6): m = 0.200 kg, l = 1.00 m, from theta = 0 at t = 0 to theta = 0.50 at t1 = 0.40 s.
true_motion(n)         t, theta of the true motion (fourth-order Runge-Kutta, the start speed found by halving):
                       1.641 rad/s at the bottom, 0.538 rad/s at the end, the action 26.35 mJ s.
family(a, t)           the trial motion 0.50 t/t1 + a sin(pi t/t1).
action(t, th)          the action in J s by Simpson's rule on equal steps (n even).
The family does best at a = 0.0588 with 26.59 mJ s; the steady turning (a = 0) has 30.21 mJ s.

The lab (section 7): the race of the opening at 0.4 of its size, H = 0.40 m down and D = 0.80 m along. The cycloid
has phi = 3.508 and R = 0.207 m, dips 1.4 cm below the end at 65.0 cm along and is 97.8 cm long; the ramp is
89.4 cm. Sliding takes 0.509 and 0.639 s, rolling (factor 7/5) 0.603 and 0.756 s, the ratio 1.253.
lab_cycloid(n), lab_ramp(n)   dense points x, y (y down) from the start to the end.
CYC_RUNS, RAMP_RUNS    the simulated readings of the lab, in s.
"""

import math

import numpy as np
from _f4_13 import G, K_ROLL, PHI, R, cycloid, walk

# ---------------------------------------------------------------------------------------------- the pond
A_LAMP, B_PEB, D_PEB, N_W, C_LIGHT = 1.20, 0.80, 1.50, 1.333, 2.998e8


def pond_time(x):
    x = np.asarray(x, float)
    return (np.hypot(A_LAMP, x) + N_W * np.hypot(B_PEB, D_PEB - x)) / C_LIGHT * 1e9


def _bisect(f, a, b, n=200):
    fa = f(a)
    for _ in range(n):
        m = 0.5 * (a + b)
        fm = f(m)
        if fa * fm <= 0:
            b = m
        else:
            a, fa = m, fm
    return 0.5 * (a + b)


X_ENTRY = _bisect(lambda x: x / math.hypot(A_LAMP, x) - N_W * (D_PEB - x) / math.hypot(B_PEB, D_PEB - x), 0, D_PEB)
X_STRAIGHT = D_PEB * A_LAMP / (A_LAMP + B_PEB)
TH_AIR = math.degrees(math.atan(X_ENTRY / A_LAMP))
TH_WATER = math.degrees(math.atan((D_PEB - X_ENTRY) / B_PEB))
assert round(X_ENTRY, 3) == 1.047 and round(TH_AIR, 1) == 41.1 and round(TH_WATER, 1) == 29.5
assert round(float(pond_time(X_ENTRY)), 3) == 9.400 and round(float(pond_time(X_STRAIGHT)), 3) == 9.450

# ---------------------------------------------------------------------------------------------- the pendulum
M_BOB, ELL, T1, TH1 = 0.200, 1.00, 0.40, 0.50


def _run(w0, n):
    h = T1 / n
    th, w = 0.0, w0
    out = [th]
    f = lambda th_: -G / ELL * math.sin(th_)  # noqa: E731
    for _ in range(n):
        k1t, k1w = w, f(th)
        k2t, k2w = w + h / 2 * k1w, f(th + h / 2 * k1t)
        k3t, k3w = w + h / 2 * k2w, f(th + h / 2 * k2t)
        k4t, k4w = w + h * k3w, f(th + h * k3t)
        th, w = th + h / 6 * (k1t + 2 * k2t + 2 * k3t + k4t), w + h / 6 * (k1w + 2 * k2w + 2 * k3w + k4w)
        out.append(th)
    return np.array(out), w


def true_motion(n=2000):
    w0 = _bisect(lambda w: _run(w, n)[0][-1] - TH1, 1.0, 2.5, 80)
    th, w1 = _run(w0, n)
    return np.linspace(0, T1, n + 1), th, w0, w1


def family(a, t):
    t = np.asarray(t, float)
    return TH1 * t / T1 + a * np.sin(math.pi * t / T1)


def action(t, th):
    t, th = np.asarray(t, float), np.asarray(th, float)
    h = t[1] - t[0]
    w = np.gradient(th, h, edge_order=2)
    lag = 0.5 * M_BOB * ELL ** 2 * w ** 2 - M_BOB * G * ELL * (1 - np.cos(th))
    return float(h / 3 * (lag[0] + lag[-1] + 4 * lag[1:-1:2].sum() + 2 * lag[2:-1:2].sum()))


def family_action(a, n=2000):
    t = np.linspace(0, T1, n + 1)
    th = family(a, t)
    wd = TH1 / T1 + a * math.pi / T1 * np.cos(math.pi * t / T1)
    lag = 0.5 * M_BOB * ELL ** 2 * wd ** 2 - M_BOB * G * ELL * (1 - np.cos(th))
    h = t[1] - t[0]
    return float(h / 3 * (lag[0] + lag[-1] + 4 * lag[1:-1:2].sum() + 2 * lag[2:-1:2].sum()))


T_TRUE, TH_TRUE, W0_TRUE, W1_TRUE = true_motion()
S_TRUE = action(T_TRUE, TH_TRUE)
A_BEST = _bisect(lambda a: family_action(a + 1e-5) - family_action(a - 1e-5), 0.0, 0.12, 60)
S_BEST, S_STEADY = family_action(A_BEST), family_action(0.0)
assert round(W0_TRUE, 2) == 1.64 and round(W1_TRUE, 2) == 0.54 and round(S_TRUE * 1e3, 2) == 26.35
assert round(A_BEST, 3) == 0.059 and round(S_BEST * 1e3, 2) == 26.59 and round(S_STEADY * 1e3, 2) == 30.21

# ---------------------------------------------------------------------------------------------- the lab
SCALE, HL, DL = 0.4, 0.40, 0.80
RL = SCALE * R


def lab_cycloid(n=40000):
    return cycloid(PHI * np.linspace(0, 1, n + 1) ** 2, RL)


def lab_ramp(n=4000):
    s = np.linspace(0, 1, n + 1) ** 2
    return DL * s, HL * s


T_SLIDE_C = PHI * math.sqrt(RL / G)
T_SLIDE_R = math.sqrt(2 * (HL ** 2 + DL ** 2) / (G * HL))
T_ROLL_C, T_ROLL_R = math.sqrt(K_ROLL) * T_SLIDE_C, math.sqrt(K_ROLL) * T_SLIDE_R
assert (round(T_SLIDE_C, 3), round(T_SLIDE_R, 3), round(T_ROLL_C, 3), round(T_ROLL_R, 3)) == (0.509, 0.639, 0.603,
                                                                                                0.756)
assert abs(walk(*lab_cycloid(), K_ROLL)[-1] - T_ROLL_C) < 3e-4
assert round(T_SLIDE_R / T_SLIDE_C, 3) == 1.253 and round(2 * RL - HL, 4) == 0.0138
CYC_RUNS = (0.620, 0.633, 0.615, 0.607, 0.623)
RAMP_RUNS = (0.784, 0.782, 0.783, 0.778, 0.774)
assert round(sum(CYC_RUNS) / 5, 3) == 0.620 and round(sum(RAMP_RUNS) / 5, 3) == 0.780
assert round(sum(RAMP_RUNS) / sum(CYC_RUNS), 3) == 1.259
