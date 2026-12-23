"""S14, Chapter 11, sections 4 and 5 (part W2): the numbers of 04-drg-cases-lab and 05-drg-misconceptions, shared by
the figures s14-11-lab-... and s14-11-mis-... of these sections. The lab readings are SIMULATED. Run this file to
print every number that the text gives; the asserts check the numbers as printed in the text. g is \\const{g}, 9.81 m/s^2.

LAB (lab:drg-paper-cases, SIMULATED): paper cupcake cases of 0.50 g each (a pack of 50 weighs 25 g on a kitchen
scale that reads to 1 g, so 0.50 g +- 0.02 g), and one drag factor b = 0.0050 kg/m for a stack of 1, 2, 3 or 4
nested cases (the stack keeps the outer size and shape of one case). The true terminal speeds v_t = sqrt(n m g / b):
0.990, 1.401, 1.716 and 1.981 m/s. Each stack is dropped five times from rest, with the bottom of the stack at the
1.50 m mark; a phone films at 60 frames per second, and Tracker reads the height y of the bottom of the stack above
the floor (axis up, origin on the floor) in every third frame, each 0.05 s from the release. Each drop has its own
terminal speed, v_t (1 + 0.02 z) with z normal (the stack tilts and wobbles a little), and each position a normal
scatter of 3 mm, rounded to 1 mm. numpy default_rng(1110). The model of the fall is quadratic drag, computed step by
step with steps of 0.0005 s (STEP below). The speed of a drop is minus the slope of the least-squares line through its
points below the 0.70 m mark (FIT_Y), printed to 0.01 m/s. For each stack: the mean of the five speeds and half
their range (sec:msr-how-sure). v_t^2 from the printed mean, with the uncertainty 2 v_t dv (from (v + dv)^2 and
(v - dv)^2). The best line through the origin of v_t^2 against m (least squares), and the steepest and least steep
lines through the origin and all the error bars; b = g / slope. Result: b = 0.0050 +- 0.0001 kg/m.

APPROACH: the distance of fall in which a stack reaches 99 percent of its terminal speed, computed step by step: about
0.2, 0.4, 0.6 and 0.8 m for 1 to 4 cases (the text gives one figure; the same at steps of 0.01 s and 0.005 s). At the
0.70 m mark (a fall of 0.80 m) the four-case stack is at 99 percent of its terminal speed.

MIS (05): the speed against time of one case and of four cases, step by step (fig:drg-mis-speeds); the drag at the
terminal speed of each stack (its weight n m g) against the measured mean speed (fig:drg-mis-linear), with the
curve b v^2 of the fit and the straight line through the origin and the point of one case.
"""
import math

import numpy as np

G = 9.81                 # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ the cases
M_CASE = 0.50e-3         # kg, one case
PACK_N, PACK_G, SCALE_G = 50, 25, 1     # cases in a pack, the reading of the scale (g), its last digit (g)
M_CASE_U = SCALE_G / PACK_N * 1e-3      # kg, 0.02 g
B = 0.0050               # kg/m, the drag factor of a stack (true value of the simulation)
NS = [1, 2, 3, 4]
MASS = [n * M_CASE for n in NS]
VT_TRUE = [math.sqrt(m * G / B) for m in MASS]

# ------------------------------------------------------------------------------------------------ the step model
STEP = 0.0005            # s, the step of the simulation


def fall(m, b, dt=STEP, t_end=2.0):
    """A fall from rest with the drag b v^2, step by step: in each step the acceleration (m g - b v^2) / m is taken as
    constant. Gives back the lists t, distance fallen s, and speed v at the end of each step."""
    t, s, v = [0.0], [0.0], [0.0]
    while t[-1] < t_end - 1e-12:
        a = (m * G - b * v[-1] ** 2) / m
        v1 = v[-1] + a * dt
        s.append(s[-1] + 0.5 * (v[-1] + v1) * dt)
        v.append(v1)
        t.append(t[-1] + dt)
    return t, s, v


def approach(m, b, frac=0.99, dt=0.001):
    """The distance fallen from rest when the speed first reaches frac of the terminal speed, step by step."""
    vt = math.sqrt(m * G / b)
    v = s = 0.0
    while v < frac * vt:
        a = (m * G - b * v * v) / m
        v1 = v + a * dt
        s += 0.5 * (v + v1) * dt
        v = v1
    return s


APPROACH = [approach(m, B) for m in MASS]


def speed_after(m, b, dist, dt=0.0005):
    """The speed after a fall of dist from rest, step by step."""
    v = s = 0.0
    while s < dist:
        a = (m * G - b * v * v) / m
        v1 = v + a * dt
        s += 0.5 * (v + v1) * dt
        v = v1
    return v


Y0 = 1.50                # m, the release mark
FIT_Y = 0.70             # m, the fit uses the points below this mark
FRAC4 = speed_after(MASS[3], B, Y0 - FIT_Y) / VT_TRUE[3]

# ------------------------------------------------------------------------------------------------ the lab (SIMULATED)
SEED = 1110
FPS, EVERY = 60, 3
DT = EVERY / FPS         # s, 0.05
POS_SD = 0.003           # m
SPEED_SD = 0.02          # the scatter of the terminal speed from drop to drop
N_DROP = 5


def drop(rng, m, vt):
    """One drop: the times and the heights y (m, rounded to 1 mm) of the frames that Tracker reads, while y > 0."""
    b = m * G / vt ** 2
    t, s, _ = fall(m, b)
    k = round(DT / STEP)
    ts, ys = [], []
    for i in range(0, len(t), k):
        y = Y0 - s[i]
        if y <= 0.0:
            break
        ts.append(round(t[i], 4))
        ys.append(round(y + rng.normal(0.0, POS_SD), 3))
    return ts, ys


def lsq(xs, ys):
    """The least-squares line y = p x + q: gives back (p, q)."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    xm, ym = x.mean(), y.mean()
    p = float(((x - xm) * (y - ym)).sum() / ((x - xm) ** 2).sum())
    return p, float(ym - p * xm)


def drop_speed(ts, ys):
    """The speed from the straight part: minus the slope of the line through the points below FIT_Y, and the line."""
    pts = [(t, y) for t, y in zip(ts, ys) if y < FIT_Y]
    p, q = lsq([t for t, _ in pts], [y for _, y in pts])
    return -p, q, len(pts)


_rng = np.random.default_rng(SEED)
DROPS = []               # DROPS[i][j] = (ts, ys) of drop j of stack i
for _m, _vt in zip(MASS, VT_TRUE):
    DROPS.append([drop(_rng, _m, _vt * (1 + SPEED_SD * _rng.normal())) for _ in range(N_DROP)])

SPEEDS = [[round(drop_speed(*d)[0], 2) for d in row] for row in DROPS]      # printed to 0.01 m/s
MEAN = [sum(r) / len(r) for r in SPEEDS]
HALF = [(max(r) - min(r)) / 2 for r in SPEEDS]
MEAN_P = [round(v, 3) for v in MEAN]                                         # printed to 0.001 m/s
VT2 = [v * v for v in MEAN_P]                                                # m^2/s^2, from the printed means
VT2_U = [2 * v * h for v, h in zip(MEAN_P, HALF)]

# the fit through the origin of v_t^2 against m (m in kg)
K = sum(m * y for m, y in zip(MASS, VT2)) / sum(m * m for m in MASS)
K_HI = min((y + u) / m for m, y, u in zip(MASS, VT2, VT2_U))
K_LO = max((y - u) / m for m, y, u in zip(MASS, VT2, VT2_U))
K_U = (K_HI - K_LO) / 2
B_FIT = G / K
B_HI, B_LO = G / K_LO, G / K_HI
B_U = (B_HI - B_LO) / 2

# one case alone (ex:drg-lab-one-case)
B_ONE = M_CASE * G / MEAN_P[0] ** 2

# the misconceptions (05)
MIS_T, _, MIS_V1 = fall(MASS[0], B, t_end=1.0)          # one case, from rest
_, _, MIS_V4 = fall(MASS[3], B, t_end=1.0)              # four cases
DRAG_MN = [m * G * 1e3 for m in MASS]                   # mN, the drag at terminal speed = the weight
LINE_MN = DRAG_MN[0] / MEAN_P[0]                         # mN per m/s, the line through the origin and one case


# ------------------------------------------------------------------------------------------------ drawing
def case(c, x, yb, w=0.28, h=0.13, n=1, fill="muted!35", color="ink"):
    """A paper case (or a stack of n nested cases) seen from the side, open side up: a cup narrower at the bottom,
    with the middle of its bottom at (x, yb), the top w wide and h high, and pleats on the side. A stack shows the
    rims of the n cases close above each other. Gives back the middle of the cup."""
    from phb.figlib import style
    wb = 0.62 * w
    c.path([(x - wb / 2, yb), (x + wb / 2, yb), (x + w / 2, yb + h), (x - w / 2, yb + h)], color=color,
           width=style.CTRL, closed=True, fill=fill)
    for k in range(1, 5):
        f = k / 5
        c.path([(x - wb / 2 + f * wb, yb), (x - w / 2 + f * w, yb + h)], color=color, width=style.GRID)
    for k in range(1, n):
        y = yb + h - k * 0.022
        r = wb / 2 + (w - wb) / 2 * (y - yb) / h
        c.path([(x - r, y), (x + r, y)], color=color, width=style.CTRL)
    return (x, yb + 0.5 * h)


# ------------------------------------------------------------------------------------------------ checks of the text
VT2_P = [round(y, 3) for y in VT2]
VT2_UP = [round(u, 3) for u in VT2_U]
assert SPEEDS == [[1.01, 1.00, 0.99, 1.00, 0.98], [1.43, 1.45, 1.40, 1.45, 1.37], [1.74, 1.73, 1.73, 1.73, 1.68],
                  [1.96, 1.93, 2.02, 1.97, 1.97]], SPEEDS
assert MEAN_P == [0.996, 1.420, 1.722, 1.970], MEAN_P
assert [round(h, 3) for h in HALF] == [0.015, 0.040, 0.030, 0.045], HALF
assert VT2_P == [0.992, 2.016, 2.965, 3.881], VT2_P
assert VT2_UP == [0.030, 0.114, 0.103, 0.177], VT2_UP
assert round(K) == 1963 and round(K_HI) == 2029 and round(K_LO) == 1924, (K, K_HI, K_LO)
_K_PRINTED = sum(m * y for m, y in zip(MASS, VT2_P)) / sum(m * m for m in MASS)
assert round(_K_PRINTED) == 1963, _K_PRINTED
assert f"{G / 1963:.6f}" == "0.004997" and f"{G / 2029:.6f}" == "0.004835" and f"{G / 1924:.6f}" == "0.005099"
assert f"{(G / 1924 - G / 2029) / 2:.4f}" == "0.0001" and f"{B_FIT:.4f}" == "0.0050"
assert f"{B_ONE:.5f}" == "0.00494" and f"{M_CASE * G:.3e}" == "4.905e-03"
assert f"{MEAN_P[3] / MEAN_P[0]:.2f}" == "1.98" and f"{4 * MEAN_P[0]:.2f}" == "3.98"
assert f"{FRAC4:.2f}" == "0.99", FRAC4
for _dt in (0.01, 0.005, 0.001):
    assert [f"{approach(m, B, dt=_dt):.1f}" for m in MASS] == ["0.2", "0.4", "0.6", "0.8"], _dt
# check block of 04: nine cases, and a case of 0.6 g falling at 1.10 m/s
assert f"{3 * MEAN_P[0]:.2f}" == "2.99" and f"{0.6e-3 * G / 1.10 ** 2:.4f}" == "0.0049"


if __name__ == "__main__":
    print(f"m = {M_CASE * 1e3:.2f} g +- {M_CASE_U * 1e3:.2f} g, b = {B} kg/m, m/b = {M_CASE / B:.3f} m")
    print("true v_t:", " ".join(f"{v:.4f}" for v in VT_TRUE))
    print("99% after:", " ".join(f"{a:.4f}" for a in APPROACH), f"; at the {FIT_Y} m mark, 4 cases {FRAC4:.4f}")
    for n, row, sp in zip(NS, DROPS, SPEEDS):
        for (ts, ys), s in zip(row, sp):
            v, q, k = drop_speed(ts, ys)
            print(f"n={n} pts {len(ts)} fit {k} t_end {ts[-1]:.2f} v {v:.4f} -> {s:.2f}  q {q:.3f}")
    for n, m, s, me, mp, h, y, u in zip(NS, MASS, SPEEDS, MEAN, MEAN_P, HALF, VT2, VT2_U):
        print(f"n={n} m={m * 1e3:.2f} g speeds {s} mean {me:.4f} -> {mp:.3f} half {h:.3f} v^2 {y:.4f} +- {u:.4f}")
    print(f"slope {K:.2f} (hi {K_HI:.2f}, lo {K_LO:.2f}, half {K_U:.2f}) m/(s^2 kg); true g/b = {G / B:.1f}")
    print(f"b fit {B_FIT:.6f} (from hi {B_LO:.6f}, from lo {B_HI:.6f}, half {B_U:.6f}) kg/m")
    print(f"b one case {B_ONE:.6f} kg/m")
    print("drag at v_t (mN):", " ".join(f"{d:.3f}" for d in DRAG_MN), f"; line {LINE_MN:.3f} mN per m/s")
    print(f"nine cases: 3 x {MEAN_P[0]} = {3 * MEAN_P[0]:.3f} m/s; 99% after {approach(9 * M_CASE, B):.2f} m")
    print(f"check Q4: b = {0.6e-3 * G / 1.10 ** 2:.6f} kg/m")
    print(f"skydiver 80 kg, b 0.25: {math.sqrt(80 * G / 0.25):.1f} m/s")
