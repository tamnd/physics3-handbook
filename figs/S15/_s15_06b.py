"""S15, Chapter 6 (Impulse), part W2: the numbers of the section sec:imp-crashes and the drawing helpers of its
figures s15-06-crash-pulse, s15-06-ex-person, s15-06-pulse and s15-06-airbag-helmet. The numbers need no phb and no
numpy, so `python3 _s15_06b.py` prints every number that the text gives. g is \\const{g}, 9.81 m/s^2.

CRASH PULSE (ex:imp-camry, fig:imp-crash-pulse), from data/M1/nhtsa-crash-pulse (NHTSA test 10146, nhtsa10146):
a 2018 Toyota Camry LE of test mass 1719 kg hits a rigid barrier at 57.09 km/h = 15.858 m/s. The extract gives the
acceleration of four accelerometers on the rear seat cross member, every 1 ms from -0.010 s to 0.200 s, filtered at
CFC 60, with x forward, so that the crash gives a negative acceleration. The figure plots the channel
a_right_primary_m_s2 (PLOT) and the band from the least to the largest of the four channels.
- The area is found as the text says: add the strips a x 1 ms from t = 0 to the end of the record (201 strips).
  For the plotted channel the change of velocity is -18.323 m/s (-65.96 km/h); the trapezoid rule gives -18.321.
  The four channels give -17.912 to -18.398 m/s, that is 64.5 to 66.2 km/h, the spread of CITATION.md.
- The velocity v(t) = 15.858 m/s plus the running sum: it passes 0 at 0.074 s and ends at -2.465 m/s, so the car
  bounces back off the barrier at about 2.5 m/s. That is why the change of velocity is larger than the impact speed.
- The pulse is over by about 0.10 s: the area after 0.10 s is only +0.08 m/s for PLOT (+0.08 to +0.35 m/s for the
  four), and after 0.10 s no channel goes past 3 g. Read from the graph, Delta t = 0.10 s +- 0.01 s.
- Mean acceleration Delta v / Delta t = -183.2 m/s^2 = -18.67 g (from the printed -183.2 and g = 9.81), about 19 g, +- 2 g from the 10 % of Delta t. The
  four channels give 18.26 g to 18.75 g, a smaller spread. Estimate: 18 m/s / 0.1 s = 180 m/s^2, about 18 g.
- Peak of PLOT: -388.2 m/s^2 at 0.066 s, 39.6 g, about twice the mean; the four peaks are 39.6 g to 47.3 g.
PERSON (ex:imp-person, fig:imp-ex-person, fig:imp-pulse): a person of 70 kg in the car, positive direction forward,
stopped from v_initial = 15.858 m/s (the impact speed) to 0. p_initial = 1110.08 kg m/s, Delta p = -1110.08 kg m/s.
Mean net force F_avg = Delta p / Delta t = -11 100.8 N (about -11.1 kN) in 0.10 s (held by the belt) and -111 008 N
(about -111 kN) in 0.010 s (no belt, against the wheel). The weight m g = 686.7 N, so the force is 16.2 and 162 times
the weight. With a steady force the person moves (v_initial / 2) Delta t = 0.793 m and 0.0793 m while stopping.
Estimate: 70 kg x 16 m/s = 1120 kg m/s, / 0.1 s = 11 200 N. The static crush of the front of the car is 0.518 m.
PULSE shapes (fig:imp-pulse, the still of imp-pulse): F(t) = 2 F_avg sin^2(pi t / Delta t) for 0 <= t <= Delta t,
area F_avg Delta t = 1110.08 N s, peak 2 F_avg (as the Camry, whose peak is about twice its mean).
"""

import csv
import math
import os

try:
    import numpy as np

    from phb.figlib import style
except ImportError:  # python3 _s15_06b.py prints the numbers with no phb and no numpy
    np = style = None

G = 9.81  # \const{g}, m/s^2
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(ROOT, "data", "M1", "nhtsa-crash-pulse", "extract", "pulse.csv")
CHANNELS = ["a_left_primary_m_s2", "a_right_primary_m_s2", "a_left_redundant_m_s2", "a_right_redundant_m_s2"]
PLOT = "a_right_primary_m_s2"
COL_P = "accent"    # momentum: an arrow with a hollow head, as in _s15_06a.py; forces are then drawn in ink

# ---- the data ----
with open(DATA, newline="", encoding="utf-8") as fh:
    ROWS = list(csv.DictReader(fh))
T = [float(r["t_s"]) for r in ROWS]
A = {ch: [float(r[ch]) for r in ROWS] for ch in CHANNELS}
DT_STRIP = 0.001
assert len(T) == 211 and abs(T[0] + 0.010) < 1e-9 and abs(T[-1] - 0.200) < 1e-9
assert all(abs(T[i + 1] - T[i] - DT_STRIP) < 1e-9 for i in range(len(T) - 1))
I0 = T.index(min(t for t in T if t >= -1e-9))          # the row of t = 0

V0_KMH = 57.09
V0 = V0_KMH / 3.6


def area(ch, t1=1.0):
    """The sum of the strips a x 1 ms of channel ch from t = 0 to t1 (inclusive): the change of velocity."""
    return sum(a * DT_STRIP for t, a in zip(T[I0:], A[ch][I0:]) if t <= t1 + 1e-9)


def velocity(ch):
    """The velocity at each row from t = 0: the impact speed plus the running sum of the strips."""
    v, out = V0, []
    for a in A[ch][I0:]:
        v += a * DT_STRIP
        out.append(v)
    return T[I0:], out


DV = {ch: area(ch) for ch in CHANNELS}
DV_P = DV[PLOT]
DV_TRAP = sum((A[PLOT][i] + A[PLOT][i + 1]) / 2 * DT_STRIP for i in range(I0, len(T) - 1))
TV, VV = velocity(PLOT)
V_END = VV[-1]
T_STOP = next(t for t, v in zip(TV, VV) if v <= 0)
PEAK = {ch: min(A[ch][I0:]) for ch in CHANNELS}
T_PEAK = T[I0 + A[PLOT][I0:].index(PEAK[PLOT])]
LATE = {ch: area(ch) - area(ch, 0.100) for ch in CHANNELS}
LATE_MAX = max(abs(a) for ch in CHANNELS for t, a in zip(T, A[ch]) if t > 0.1005)
DT = 0.10            # read from the graph
DT_UNC = 0.01
A_AVG = DV_P / DT
A_AVG_G = A_AVG / G
A_AVG_G_PRINT = round(A_AVG, 1) / G      # the text divides the printed -183.2 by \const{g}
A_AVG_G_UNC = abs(A_AVG_G) * DT_UNC / DT
A_AVG_G_RANGE = sorted(abs(DV[ch]) / DT / G for ch in CHANNELS)
PEAK_G = sorted(abs(PEAK[ch]) / G for ch in CHANNELS)

assert f"{V0:.3f}" == "15.858" and f"{V0:.2f}" == "15.86"
assert f"{DV_P:.3f}" == "-18.323" and f"{DV_P * 3.6:.2f}" == "-65.96" and f"{DV_TRAP:.3f}" == "-18.321"
assert [f"{DV[ch]:.3f}" for ch in CHANNELS] == ["-17.912", "-18.323", "-18.398", "-18.223"]
kmh = sorted(-DV[ch] * 3.6 for ch in CHANNELS)
assert f"{kmh[0]:.1f}" == "64.5" and f"{kmh[-1]:.1f}" == "66.2"      # CITATION.md: 64.5 to 66.2 km/h
assert f"{V_END:.3f}" == "-2.465" and f"{abs(V_END):.1f}" == "2.5" and f"{T_STOP:.3f}" == "0.074"
assert -DV_P > V0                                                     # the bounce
assert f"{LATE[PLOT]:.2f}" == "0.08" and all(0.0 < LATE[ch] < 0.36 for ch in CHANNELS)
assert 2 * G < LATE_MAX < 3 * G
assert f"{A_AVG:.1f}" == "-183.2" and f"{A_AVG_G_PRINT:.2f}" == "-18.67" and round(-A_AVG_G) == 19
assert round(A_AVG_G_UNC) == 2
assert [f"{x:.2f}" for x in (A_AVG_G_RANGE[0], A_AVG_G_RANGE[-1])] == ["18.26", "18.75"]
assert f"{PEAK[PLOT]:.1f}" == "-388.2" and f"{T_PEAK:.3f}" == "0.066"
assert [f"{x:.1f}" for x in PEAK_G] == ["39.6", "40.6", "45.4", "47.3"]
assert round(PEAK_G[0] / -A_AVG_G, 1) == 2.1
assert abs(18 / 0.1 - 180) < 1e-9 and round(180 / 10) == 18                  # the estimate
CRUSH = 0.518                                                                 # test.json, static crush

# ---- the person ----
PM = 70.0
PV = V0
PP = PM * PV
PDP = 0.0 - PP
PDT1, PDT2 = 0.10, 0.010
PF1, PF2 = PDP / PDT1, PDP / PDT2
PW = PM * G
PX1, PX2 = PV / 2 * PDT1, PV / 2 * PDT2
assert f"{PP:.2f}" == "1110.08" and round(PP, -1) == 1110 and f"{PDP:.0f}" == "-1110"
assert f"{PF1:.1f}" == "-11100.8" and f"{PF1 / 1000:.1f}" == "-11.1"
assert f"{PF2:.0f}" == "-111008" and f"{PF2 / 1000:.0f}" == "-111"
assert f"{PW:.1f}" == "686.7" and f"{-PF1 / PW:.1f}" == "16.2" and f"{-PF2 / PW:.0f}" == "162"
assert f"{-PF1 / PM / G:.1f}" == "16.2"
assert f"{PX1:.2f}" == "0.79" and f"{100 * PX2:.1f}" == "7.9"
assert 70 * 16 == 1120 and abs(1120 / 0.1 - 11200) < 1e-9                   # the estimate
assert abs(PF1 * PDT1 - PF2 * PDT2) < 1e-9 and abs(PF1 * PDT1 - PDP) < 1e-9  # the same impulse


def pulse(fav, dt, t):
    """The pulse shape of fig:imp-pulse: 2 fav sin^2(pi t / dt) on 0 <= t <= dt, 0 outside; its area is fav dt."""
    return 2 * fav * math.sin(math.pi * t / dt) ** 2 if 0 <= t <= dt else 0.0


for _f, _d in ((-PF1, PDT1), (-PF2, PDT2)):
    _n = 4000
    _s = sum(pulse(_f, _d, (i + 0.5) * _d / _n) for i in range(_n)) * _d / _n
    assert abs(_s - PP) < 1e-6 and abs(pulse(_f, _d, _d / 2) - 2 * _f) < 1e-9


# ---- drawing helpers (need numpy and phb) ----
def momentum_arrow(c, p, q, color=COL_P, head=0.15):
    """A momentum: a solid shaft from p and a hollow head (a white triangle outlined in `color`) with its tip at q,
    drawn as mom_arrow of _s15_06a.py draws it."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / np.hypot(*d)
    n = np.array([-u[1], u[0]])
    b = q - head * u
    c.path([tuple(p), tuple(b)], color=color, width=style.CURVE)
    c.path([tuple(b + 0.45 * head * n), tuple(q), tuple(b - 0.45 * head * n)], color=color, width=style.VECTOR,
           closed=True, fill="white")


def positive(c, p, length=0.5, words="positive"):
    """The positive direction on a line: a thin arrow to the right from p, with the word above it (as positive of
    _s15_06a.py)."""
    c.path([p, (p[0] + length, p[1])], color="ink", width=style.AXIS, arrow="->")
    c.text((p[0] + length / 2, p[1]), words, pos="above", gap=3)


RIM = ((0.58, 0.62), (0.68, 0.96))     # the rim of the steering wheel of cabin(), seen edge on


def cabin(c, x0=-0.35, x1=1.3, floor=0.0):
    """The inside of a car seen from the side, facing right: the floor, a seat, the dashboard and the steering
    wheel with its rim RIM. The seat cushion is at y = 0.4 and its back leans from (0.02, 0.4) to (-0.18, 1.08)."""
    c.path([(x0, floor), (x1, floor)], color="ink", width=style.VECTOR)
    seat = [(-0.05, floor), (-0.05, 0.32), (0.42, 0.34), (0.42, 0.4), (0.02, 0.4), (-0.18, 1.08), (-0.27, 1.06),
            (-0.13, 0.3), (-0.13, floor)]
    c.path(seat, color="ink", width=style.CTRL, closed=True, fill="muted!25")
    dash = [(0.9, floor), (0.9, 0.5), (0.98, 0.82), (x1, 0.86), (x1, floor)]
    c.path(dash, color="ink", width=style.CTRL, closed=True, fill="muted!25")
    mid = ((RIM[0][0] + RIM[1][0]) / 2, (RIM[0][1] + RIM[1][1]) / 2)
    c.path([(0.94, 0.68), mid], color="ink", width=style.VECTOR)
    c.path(list(RIM), color="ink", width=1.6)


def seated(c, hip, tilt=-8.0, arms=True, r=0.085):
    """A seated stick person facing right, the hip at `hip`, the torso 0.5 long and tilted `tilt` degrees forward
    from upright (negative leans back). Gives back the chest point (0.3 up the torso) and the shoulder."""
    hip = np.asarray(hip, float)
    up = np.array([math.sin(math.radians(tilt)), math.cos(math.radians(tilt))])
    sh = hip + 0.5 * up
    head = sh + (r + 0.07) * up
    knee = hip + (0.42, 0.04)
    foot = knee + (0.1, -0.42)
    parts = [(hip, sh), (sh, head - r * up), (hip, knee), (knee, foot)]
    if arms:
        elbow = sh + (0.27, -0.2)
        parts += [(sh, elbow), (elbow, elbow + (0.32, 0.08))]
    for a, b in parts:
        c.path([tuple(a), tuple(b)], color="ink", width=1.4)
    c.circle(tuple(head), r, color="ink", width=1.2, fill="white")
    return tuple(hip + 0.3 * up), tuple(sh)


if __name__ == "__main__":
    print(f"v_initial = {V0:.4f} m/s")
    print("Delta v (1 ms strips), four channels:", ", ".join(f"{DV[ch]:.3f}" for ch in CHANNELS), "m/s")
    print(f"  in km/h: {kmh[0]:.2f} to {kmh[-1]:.2f}; plotted {PLOT}: {DV_P:.3f} m/s (trapezoid {DV_TRAP:.3f})")
    print(f"v at the end {V_END:.3f} m/s, v = 0 at {T_STOP:.3f} s, area after 0.10 s {LATE[PLOT]:.3f} m/s, "
          f"largest |a| after 0.10 s {LATE_MAX / G:.2f} g")
    print(f"a_avg = {A_AVG:.2f} m/s^2 = {A_AVG_G:.3f} g +- {A_AVG_G_UNC:.2f} g; four channels "
          f"{A_AVG_G_RANGE[0]:.2f} to {A_AVG_G_RANGE[-1]:.2f} g")
    print(f"peak {PEAK[PLOT]:.1f} m/s^2 at {T_PEAK:.3f} s = {PEAK_G[0]:.2f} g; four peaks",
          ", ".join(f"{x:.1f}" for x in PEAK_G), "g; peak / mean", f"{PEAK_G[0] / -A_AVG_G:.2f}")
    print(f"person: p = {PP:.2f} kg m/s, F = {PF1:.1f} N in {PDT1} s, {PF2:.1f} N in {PDT2} s; weight {PW:.1f} N; "
          f"ratios {-PF1 / PW:.2f}, {-PF2 / PW:.1f}; distances {PX1:.4f} m, {PX2:.5f} m")
