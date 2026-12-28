"""S15, Chapter 7 (Conservation of momentum), part W5: the numbers of the lab sec:mom-cars-lab (lab:mom-cars,
fig:mom-cars-setup, fig:mom-cars-plot, tbl:mom-cars-marks, tbl:mom-cars-results, ex:mom-cars-sticky). The numbers
need no phb and no numpy, so `python3 _s15_07e.py` prints every number that the text gives. g is \\const{g},
9.81 m/s^2. All lab readings are simulated, from the model below.

CARS: two toy cars weighed on a kitchen scale that reads to 1 g, with the Velcro strips on: m1 = 0.182 kg and
m2 = 0.104 kg (uncertain by 0.5 g, about 0.3 % and 0.5 %, far below the rest). Car 1 has the hook strip on its
front and car 2 the loop strip on its back; for the bouncy run car 2 is turned round, so the hooks meet bare
plastic and the masses stay the same. Car 2 stands at rest; car 1 runs into it from the left, positive to the
right. Rolling friction slows car 1 by A1 = 0.20 m/s^2 and car 2 by A2 = 0.25 m/s^2 (rolling-resistance
coefficients 0.020 and 0.025; the coasting toy car of S14 sec:inr-coasting-lab slowed by about 0.1 m/s^2); the
joined pair slows by the mass-weighted mean.

VIDEO: 240 frames per second, so a frame time of 1/240 s. The first touch falls between frames: at frame 120.4 in
the bouncy run and 120.6 in the sticky run. The model takes the exchange of velocity as instant at that time (the
real contact lasts a few ms, and the windows below keep two frames clear of it). Tracker reads the mark on the roof
of each car at frames 108 and 118 (before) and 124 and 134 (after), ten frame steps or 0.0417 s apart. Each reading
is the true position plus a Gaussian scatter of 0.4 mm, rounded to the whole mm, with the seed LAB_SEED; every
reading lies within 1 mm of the true position (asserted). The reading uncertainty is 1 mm, so a difference of two
marks is uncertain by sqrt(2) x 1 mm (as in the lab of S15 Chapter 4, sec:cen-track-lab) and a speed by
sqrt(2) x 1 mm / 0.0417 s = 0.034 m/s. The uncertainties of a sum add (the rule of both readings, S14
sec:msr-how-sure), so dp = (m1 + m2) dv after the hit and dK = (m1 |v1| + m2 |v2|) dv (from dK = m v dv).

RUNS: bouncy, car 1 at 0.95 m/s just before the touch, e = 0.60; sticky, car 1 at 0.75 m/s.

FRICTION: in the ten frames of a window friction changes a speed by A x 0.0417 s, at most 0.0104 m/s, under a third
of dv; the speed from a window is the speed at its middle, off from the speed at the touch by 0.006 to 0.009 m/s.
In momentum the bias is under a quarter of the combined uncertainty. During the contact of 10 ms friction gives an
impulse of 0.0006 kg m/s, 0.5 % of the momentum.

BALL (step 9): phyphox, experiment "Inelastic Collision" (staacks2018, phyphox-inelastic-collision), times the
clicks of the bounces; e is the ratio of the first two times between clicks, with no air drag. The model: a ball dropped from 1.00 m, its e changes from drop to drop by a Gaussian
0.01 (spin, the spot of the floor), the app finds each click to a Gaussian 0.5 ms, and the app value
e = (t2 - t1) / (t1 - t0) is rounded to 0.01. Five drops of a tennis ball (true e 0.75, as in W2's ex:mom-tennis-e)
and five of a rubber bouncy ball (true e 0.85), seeds BALL_SEED and BALL_SEED + 100.
"""

import math
import random

G = 9.81
FPS = 240
DT = 1 / FPS
M1, M2 = 0.182, 0.104
A1, A2 = 0.20, 0.25
A12 = (M1 * A1 + M2 * A2) / (M1 + M2)
X1C, X2C = 300.0, 430.0                         # mm, the marks at the first touch
FRAMES = (108, 118, 124, 134)
STEPS = FRAMES[1] - FRAMES[0]
T_WIN = STEPS * DT                              # 10 frame steps
SIG, RES = 0.4, 1.0                             # mm, the scatter of the model and the reading uncertainty
LAB_SEED = 29
RUNS = {"bouncy": (0.95, 0.60, 120.4), "sticky": (0.75, None, 120.6)}

assert f"{DT * 1000:.2f}" == "4.17" and f"{T_WIN:.4f}" == "0.0417" and f"{A12:.3f}" == "0.218"


def after(v1, e):
    """The velocities after the touch, car 2 at rest before; e = None for the sticky run."""
    if e is None:
        u = M1 * v1 / (M1 + M2)
        return u, u
    return v1 * (M1 - e * M2) / (M1 + M2), (1 + e) * M1 * v1 / (M1 + M2)


def true_marks(v1, e, tc):
    """The true positions (mm) of the two marks at the four frames."""
    u1, u2 = after(v1, e)
    b1, b2 = (A12, A12) if e is None else (A1, A2)
    x1, x2 = [], []
    for n in FRAMES:
        t = (n - tc) * DT
        if t < 0:
            x1.append(X1C + 1000 * (v1 * t - A1 * t * t / 2))
            x2.append(X2C)
        else:
            x1.append(X1C + 1000 * (u1 * t - b1 * t * t / 2))
            x2.append(X2C + 1000 * (u2 * t - b2 * t * t / 2))
    return x1, x2


_r = random.Random(LAB_SEED)
TRUE, MARKS = {}, {}
for _k, (_v, _e, _tc) in RUNS.items():
    TRUE[_k] = true_marks(_v, _e, _tc)
    MARKS[_k] = tuple([round(x + _r.gauss(0, SIG)) for x in xs] for xs in TRUE[_k])
    assert max(abs(r - x) for rs, xs in zip(MARKS[_k], TRUE[_k]) for r, x in zip(rs, xs)) <= RES

assert MARKS["bouncy"] == ([250, 290, 306, 322], [430, 430, 444, 485])      # tbl:mom-cars-marks
assert MARKS["sticky"] == ([261, 292, 307, 327], [430, 430, 436, 456])

DV = math.sqrt(2) * RES / 1000 / T_WIN
assert f"{DV:.3f}" == "0.034"


def speeds(m):
    """v1, v2 before and v1', v2' after, from the marks (m/s)."""
    (a, b, c, d), (p, q, r, s) = m
    return tuple((y - x) / 1000 / T_WIN for x, y in ((a, b), (p, q), (c, d), (r, s)))


def results(m):
    v1, v2, u1, u2 = speeds(m)
    p, pp = M1 * v1 + M2 * v2, M1 * u1 + M2 * u2
    dp, dpp = (M1 + M2 * (v2 != 0)) * DV, (M1 + M2) * DV
    k, kk = (M1 * v1 ** 2 + M2 * v2 ** 2) / 2, (M1 * u1 ** 2 + M2 * u2 ** 2) / 2
    dk, dkk = (M1 * abs(v1) + M2 * abs(v2)) * DV, (M1 * abs(u1) + M2 * abs(u2)) * DV
    return dict(v=(v1, v2, u1, u2), p=(p, dp, pp, dpp), k=(1000 * k, 1000 * dk, 1000 * kk, 1000 * dkk))


R = {k: results(MARKS[k]) for k in RUNS}
B, S = R["bouncy"], R["sticky"]
# tbl:mom-cars-results, as printed
assert [f"{v:.3f}" for v in B["v"]] == ["0.960", "0.000", "0.384", "0.984"]
assert [f"{v:.3f}" for v in S["v"]] == ["0.744", "0.000", "0.480", "0.480"]
assert [f"{x:.3f}" for x in B["p"]] == ["0.175", "0.006", "0.172", "0.010"]
assert [f"{x:.3f}" for x in S["p"]] == ["0.135", "0.006", "0.137", "0.010"]
assert [f"{x:.0f}" for x in B["k"]] == ["84", "6", "64", "6"]
assert [f"{x:.0f}" for x in S["k"]] == ["50", "5", "33", "5"]
for _d in (B, S):
    _p, _dp, _pp, _dpp = _d["p"]
    _k, _dk, _kk, _dkk = _d["k"]
    assert abs(_p - _pp) < _dp + _dpp                  # momentum: the ranges overlap
    assert _k - _dk > _kk + _dkk                       # energy: the ranges do not overlap
# the joined cars move together: both marks give the same speed
assert MARKS["sticky"][1][3] - MARKS["sticky"][1][2] == MARKS["sticky"][0][3] - MARKS["sticky"][0][2]

# ex:mom-cars-sticky: the marks 261, 292, 307, 327 mm
EX_D1, EX_D2 = 292 - 261, 327 - 307
assert (EX_D1, EX_D2) == (31, 20)
EX_V1, EX_U = EX_D1 / 1000 / T_WIN, EX_D2 / 1000 / T_WIN
EX_P, EX_PP = M1 * EX_V1, (M1 + M2) * EX_U
EX_K, EX_KK = M1 * EX_V1 ** 2 / 2, (M1 + M2) * EX_U ** 2 / 2
assert f"{EX_V1:.3f}" == "0.744" and f"{EX_U:.3f}" == "0.480"
assert f"{EX_P:.3f}" == "0.135" and f"{EX_PP:.3f}" == "0.137"
assert f"{EX_K * 1000:.1f}" == "50.4" and f"{EX_KK * 1000:.1f}" == "32.9"
assert f"{M1 * DV:.4f}" == "0.0062" and f"{(M1 + M2) * DV:.4f}" == "0.0097"
assert f"{M1 * EX_V1 * DV * 1000:.1f}" == "4.6" and f"{(M1 + M2) * EX_U * DV * 1000:.1f}" == "4.7"
EX_KEPT = EX_KK / EX_K                                   # measured share kept
TH_KEPT = M1 / (M1 + M2)                                 # sec:mom-sticky, target at rest
assert f"{EX_KEPT:.2f}" == "0.65" and f"{TH_KEPT:.2f}" == "0.64"
assert f"{(EX_K - EX_KK) * 1000:.1f}" == "17.4" and f"{50.4 - 32.9:.1f}" == "17.5"   # from the printed values
assert f"{32.9 / 50.4:.2f}" == "0.65"

# the bouncy run: K lost and e of the cars (eq:mom-restitution, e = (v2' - v1') / (v1 - v2))
B_LOST = B["k"][0] - B["k"][2]
assert f"{B_LOST:.0f}" == "20" and f"{B_LOST / B['k'][0] * 100:.0f}" == "24"
E_CARS = (B["v"][3] - B["v"][2]) / B["v"][0]
DE_CARS = 2 * DV / B["v"][0] + E_CARS * DV / B["v"][0]
assert f"{E_CARS:.3f}" == "0.625" and f"{DE_CARS:.3f}" == "0.093"          # e = 0.6 +- 0.1

# friction against the reading uncertainty
FR_DV = max(A1, A2) * T_WIN
assert f"{FR_DV:.4f}" == "0.0104" and FR_DV / DV < 1 / 3
_b1 = A1 * (RUNS["bouncy"][2] - (FRAMES[0] + FRAMES[1]) / 2) * DT          # the window speeds against the touch
_a1 = A1 * ((FRAMES[2] + FRAMES[3]) / 2 - RUNS["bouncy"][2]) * DT
_a2 = A2 * ((FRAMES[2] + FRAMES[3]) / 2 - RUNS["bouncy"][2]) * DT
assert f"{_b1:.4f}" == "0.0062" and f"{_a1:.4f}" == "0.0072" and f"{_a2:.4f}" == "0.0090"
FR_DP = M1 * _b1 + M1 * _a1 + M2 * _a2
assert FR_DP < (M1 * DV + (M1 + M2) * DV) / 4
FR_J = (M1 + M2) * A12 * 0.010
assert f"{FR_J:.4f}" == "0.0006"
# the true values of the model, for comparison
assert [f"{x:.3f}" for x in after(0.95, 0.60)] == ["0.397", "0.967"]
assert f"{after(0.75, None)[0]:.3f}" == "0.477"

# ---- the ball, phyphox
BALL_SEED, BALL_H0 = 3, 1.00


def drops(seed, e0, n=5, se=0.01, st=0.0005):
    r = random.Random(seed)
    v0 = math.sqrt(2 * G * BALL_H0)
    out = []
    for _ in range(n):
        e = r.gauss(e0, se)
        c = [x + r.gauss(0, st) for x in (0.0, 2 * e * v0 / G, 2 * e * v0 / G + 2 * e * e * v0 / G)]
        out.append(round((c[2] - c[1]) / (c[1] - c[0]), 2))
    return out


BALL_TENNIS, BALL_RUBBER = drops(BALL_SEED, 0.75), drops(BALL_SEED + 100, 0.85)
assert BALL_TENNIS == [0.75, 0.74, 0.75, 0.76, 0.74] and BALL_RUBBER == [0.86, 0.85, 0.83, 0.86, 0.85]
BT_MEAN, BR_MEAN = sum(BALL_TENNIS) / 5, sum(BALL_RUBBER) / 5
BT_HALF = (max(BALL_TENNIS) - min(BALL_TENNIS)) / 2
BR_HALF = (max(BALL_RUBBER) - min(BALL_RUBBER)) / 2
assert f"{sum(BALL_TENNIS):.2f}" == "3.74" and f"{sum(BALL_RUBBER):.2f}" == "4.25"
assert f"{BT_MEAN:.3f}" == "0.748" and f"{BR_MEAN:.3f}" == "0.850"
assert f"{BT_HALF:.3f}" == "0.010" and f"{BR_HALF:.3f}" == "0.015"          # 0.75 +- 0.01, 0.85 +- 0.02
BT_KEPT = BT_MEAN ** 2                                    # share of K kept in one bounce
assert f"{BT_KEPT:.2f}" == "0.56" and f"{0.85 ** 2:.2f}" == "0.72"

# ---- chk:mom-cars-lab
CHK = {
    1: (0.960 / 30 * 1000, A1 * 10 / 30),          # at 30 fps: 32 mm between frames, ten steps take 1/3 s
    2: (0.175 - 0.172, 0.006 + 0.010),             # the change of p in the bouncy run against the uncertainties
    3: (math.sqrt(2) * RES / 1000 / (20 * DT), max(A1, A2) * 20 * DT),   # twenty steps: dv halves, friction doubles
    4: (sum(BALL_RUBBER) / 5, (max(BALL_RUBBER) - min(BALL_RUBBER)) / 2),
    5: (0.960 * 30 / FPS, (30 / FPS) ** 2),        # Tracker left at 30 fps: speeds 8 times too small, K 64 times
}
assert f"{CHK[1][0]:.0f}" == "32" and f"{CHK[1][1]:.3f}" == "0.067"
assert f"{CHK[2][0]:.3f}" == "0.003" and f"{CHK[2][1]:.3f}" == "0.016"
assert f"{CHK[3][0]:.3f}" == "0.017" and f"{CHK[3][1]:.3f}" == "0.021" and CHK[3][1] > CHK[3][0]
assert f"{CHK[4][0]:.2f}" == "0.85" and f"{CHK[4][1]:.3f}" == "0.015"
assert f"{CHK[5][0]:.3f}" == "0.120" and f"{1 / CHK[5][1]:.0f}" == "64"


if __name__ == "__main__":
    print(f"dt {DT * 1000:.3f} ms, window {T_WIN:.4f} s, dv {DV:.4f} m/s, a12 {A12:.3f}")
    for k in RUNS:
        print(k, "true", [[round(x, 2) for x in xs] for xs in TRUE[k]], "marks", MARKS[k])
        print("  v", [round(v, 3) for v in R[k]["v"]], "p", [round(x, 4) for x in R[k]["p"]],
              "K mJ", [round(x, 2) for x in R[k]["k"]])
    print(f"sticky example: v1 {EX_V1:.4f}, v' {EX_U:.4f}, p {EX_P:.4f} -> {EX_PP:.4f}, "
          f"K {EX_K * 1000:.2f} -> {EX_KK * 1000:.2f} mJ, kept {EX_KEPT:.3f} (theory {TH_KEPT:.3f})")
    print(f"bouncy: K lost {B_LOST:.2f} mJ, e of the cars {E_CARS:.3f} +- {DE_CARS:.3f}")
    print(f"friction: dv in a window {FR_DV:.4f} m/s ({FR_DV / DV:.2f} of dv), bias of p {FR_DP:.4f} kg m/s, "
          f"impulse in 10 ms {FR_J:.5f}")
    print(f"ball: tennis {BALL_TENNIS} mean {BT_MEAN:.3f} half {BT_HALF:.3f}; rubber {BALL_RUBBER} "
          f"mean {BR_MEAN:.3f} half {BR_HALF:.3f}")
    print("chk:mom-cars-lab", {k: tuple(round(x, 4) for x in v) for k, v in CHK.items()})
