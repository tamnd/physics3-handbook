"""S14, Chapter 7, sections 1 to 3 and the opening (part W1): the numbers and the drawing helpers shared by the
figures s14-07-... of the opening, sec:snd-pull-and-response, sec:snd-law and sec:snd-mass. Run this file to print
every number that the text gives.

CLASS (sec:snd-pull-and-response, SIMULATED readings): a dynamics cart with a force sensor on a level track, 0.500 kg
with the sensor, and bars of 0.250 kg each. A student pulls the hook of the sensor and keeps its reading steady; a
motion sensor reads the velocity every 0.1 s from rest until the cart has moved 1.0 m. Friction is left out. For each
run: force readings every 0.1 s, the target pull plus a normal wobble of 0.02 N, and the mean pull of the run printed
to 0.001 N; velocity readings (true acceleration = mean pull / mass) with a normal scatter of 0.02 m/s; the
acceleration is the slope of the line fitted to the velocity readings, printed to 0.01 m/s^2. Part A: the mass 0.500
kg and the pulls 0.10 to 0.50 N. Part B: the pull 0.40 N and the masses 0.50 to 1.50 kg. numpy default_rng(723).
The error bars of the plots are 0.02 m/s^2, about twice the standard error of a fitted slope.
CART (fig:snd-cart, the still of snd-cart, no scatter): 0.40 N on 0.50 kg, 0.80 N on 0.50 kg and 0.40 N on 1.00 kg:
0.80, 1.6 and 0.40 m/s^2.
PROPORTION (ex:snd-proportion): 0.60 m/s^2 with 0.30 N on 0.50 kg; then 0.45 N on 1.00 kg: 0.45 m/s^2.
CAR (ex:snd-car, made up): 1200 kg, the push of the road 3400 N forward, the drag of the air 400 N back: 3000 N,
2.5 m/s^2; from rest to 100 km/h (27.8 m/s) in 11.1 s.
NEWTON (fig:snd-newton): 1 N on 1 kg for 0, 1 and 2 s: 0, 1 and 2 m/s, at 0, 0.5 and 2.0 m.
ASTRONAUT (ex:snd-astronaut): the pull of the SLAMMD springs 23.3 N (nlsp2026); made-up mean accelerations 0.310 and,
later, 0.314 m/s^2: 75.2 kg and 74.2 kg, a loss of 1.0 kg. The range 90 to 240 lb and the accuracy 0.5 lb of the
device in kg.
"""

import math

import numpy as np

from phb.figlib import style

G = 9.81
LB = 0.45359237          # kg in one pound

# ------------------------------------------------------------------------------------------------ the class cart
CART_M, BAR_M = 0.500, 0.250
A_PULLS = [0.10, 0.20, 0.30, 0.40, 0.50]
B_PULL = 0.40
B_MASSES = [0.50, 0.75, 1.00, 1.25, 1.50]
F_WOBBLE, V_SD, DT, TRACK = 0.02, 0.02, 0.1, 1.0
SEED = 723
ERR = 0.02               # the error bar of each acceleration, m/s^2


def slope(xs, ys):
    """The slope of the least squares line through the points (xs, ys)."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    return float(((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum())


def simulate_class(seed=SEED):
    """The runs of parts A and B: for each a dict with the readings (t, F, v), the mean pull F and the fitted a."""
    rng = np.random.default_rng(seed)
    runs = []
    for target, m in [(f, CART_M) for f in A_PULLS] + [(B_PULL, m) for m in B_MASSES]:
        a_true = target / m
        n = int(math.sqrt(2 * TRACK / a_true) / DT + 1e-9)
        ts = [round(DT * k, 2) for k in range(1, n + 1)]
        fs = [round(float(f), 3) for f in target + rng.normal(0, F_WOBBLE, n)]
        fm = sum(fs) / n
        vs = [round(float(v), 3) for v in (fm / m) * np.array(ts) + rng.normal(0, V_SD, n)]
        runs.append({"m": m, "t": ts, "Fr": fs, "v": vs, "F": round(fm, 3), "a": round(slope(ts, vs), 2),
                     "a_full": slope(ts, vs)})
    return runs[:5], runs[5:]


RUNS_A, RUNS_B = simulate_class()
A_F = [r["F"] for r in RUNS_A]
A_A = [r["a"] for r in RUNS_A]
B_F = [r["F"] for r in RUNS_B]
B_A = [r["a"] for r in RUNS_B]
B_INV = [1 / m for m in B_MASSES]
ONE = RUNS_A[2]          # the run of fig:snd-one-run (0.30 N on 0.500 kg)


def fit(xs, ys):
    """Slope and intercept of the least squares line (equal weights)."""
    b = slope(xs, ys)
    return b, float(np.mean(ys) - b * np.mean(xs))


FIT_A = fit(A_F, A_A)            # a against F, part A
FIT_B = fit(B_INV, B_A)          # a against 1/m, part B
ONE_FIT = fit(ONE["t"], ONE["v"])

# the values printed in the tables and the text of sec:snd-pull-and-response
assert A_F == [0.101, 0.202, 0.295, 0.409, 0.498] and A_A == [0.20, 0.40, 0.60, 0.82, 0.98], (A_F, A_A)
assert [f"{a / f:.2f}" for f, a in zip(A_F, A_A)] == ["1.98", "1.98", "2.03", "2.00", "1.97"]
assert B_F == [0.394, 0.398, 0.404, 0.402, 0.396] and B_A == [0.80, 0.52, 0.40, 0.33, 0.26], (B_F, B_A)
assert [f"{m * a:.2f}" for m, a in zip(B_MASSES, B_A)] == ["0.40", "0.39", "0.40", "0.41", "0.39"]
assert f"{FIT_A[0]:.2f} {FIT_A[1]:.3f}" == "1.98 0.005", FIT_A
assert f"{ONE['F']:.3f} {ONE_FIT[0]:.2f} {ONE['F'] / CART_M:.3f}" == "0.295 0.60 0.590", (ONE, ONE_FIT)

# ------------------------------------------------------------------------------------------------ fixed values
CART_CASES = [(0.40, 0.50), (0.80, 0.50), (0.40, 1.00)]          # (pull N, mass kg) of fig:snd-cart
CART_ACC = [f / m for f, m in CART_CASES]
assert [round(a, 2) for a in CART_ACC] == [0.8, 1.6, 0.4]

PROP_A1, PROP_F1, PROP_M1, PROP_F2, PROP_M2 = 0.60, 0.30, 0.50, 0.45, 1.00
PROP_A2 = PROP_A1 * (PROP_F2 / PROP_F1) * (PROP_M1 / PROP_M2)
assert math.isclose(PROP_A2, 0.45) and math.isclose(PROP_A2, PROP_F2 / PROP_M2)
assert math.isclose(PROP_A1, PROP_F1 / PROP_M1)

CAR_M, CAR_PUSH, CAR_DRAG = 1200.0, 3400.0, 400.0
CAR_NET = CAR_PUSH - CAR_DRAG
CAR_A = CAR_NET / CAR_M
CAR_V = 100 / 3.6
CAR_T = CAR_V / CAR_A
assert CAR_NET == 3000.0 and CAR_A == 2.5
assert f"{CAR_V:.1f} {CAR_T:.1f} {27.8 / 2.5:.1f}" == "27.8 11.1 11.1", (CAR_V, CAR_T)
CAR_W = CAR_M * G
assert f"{CAR_W:.3g}" == "1.18e+04"

NEWTON_T = [0, 1, 2]
NEWTON_V = [1.0 * t for t in NEWTON_T]
NEWTON_X = [0.5 * 1.0 * t * t for t in NEWTON_T]
assert NEWTON_X == [0.0, 0.5, 2.0]

SLAMMD_F = 23.3                  # N, nlsp2026: 5.25 lb of force
assert abs(5.25 * LB * 9.80665 - SLAMMD_F) < 0.06      # the source rounds 23.35 N down
AST_A1, AST_A2 = 0.310, 0.314
AST_M1, AST_M2 = SLAMMD_F / AST_A1, SLAMMD_F / AST_A2
assert f"{AST_M1:.1f} {AST_M2:.1f} {AST_M1 - AST_M2:.1f}" == "75.2 74.2 1.0", (AST_M1, AST_M2)
assert f"{75.2 - 74.2:.1f}" == "1.0"
SL_LO, SL_HI, SL_ACC = 90 * LB, 240 * LB, 0.5 * LB
assert f"{SL_LO:.0f} {SL_HI:.0f} {SL_ACC:.2f}" == "41 109 0.23", (SL_LO, SL_HI, SL_ACC)


# ------------------------------------------------------------------------------------------------ drawing helpers
def band(c, p, q, w=0.035, color="accent"):
    """A stretched rubber band from p to q: a long thin loop (two lines and two round ends)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / np.hypot(*d)
    n = np.array([-u[1], u[0]])
    a = np.linspace(-math.pi / 2, math.pi / 2, 9)
    end_q = [q + w * (math.cos(t) * u + math.sin(t) * n) for t in a]
    end_p = [p + w * (-math.cos(t) * u - math.sin(t) * n) for t in a]
    c.path([tuple(z) for z in end_q + end_p], color=color, width=style.VECTOR, closed=True)


def phone(c, center, w=0.34, h=0.08):
    """A phone lying flat, seen from the side, its middle at center."""
    x, y = center
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.02, color="ink", width=style.CTRL, fill="ink!70")


def sensor(c, p, w=0.26, h=0.16):
    """A force sensor seen from the side, standing on the point p (the middle of its foot), with its hook to the
    right. Gives back the point of the hook."""
    x, y = p
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.02, color="ink", width=style.CTRL, fill="muted!45")
    hook = (x + w / 2 + 0.07, y + h / 2)
    c.path([(x + w / 2, y + h / 2), hook], color="ink", width=style.VECTOR)
    c.circle(hook, 0.025, color="ink", width=style.CTRL)
    return hook
