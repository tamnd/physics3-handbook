"""S14, Chapter 8, the problems and the solutions (part W3): the numbers of exercises.md and solutions.md, shared by
the figures s14-08-exr-... Every value is made up for the problems, except the force-plate readings of
exr:trd-walk-data (Fukuchi, Fukuchi and Duarte 2018, data/S14/walking-grf, real data), the masses of the Earth and
the Moon (the Earth as in ex:trd-apple; the Moon 7.346e22 kg from the NASA Moon fact sheet, williams2024) and the lab
readings of exr:trd-lab-swap, which are SIMULATED. Run this file to print every number that the problems and the
solutions give; each assert holds the printed digits.

CART (exr:trd-toy-cart, fig:trd-exr-toy-cart): a toy cart pulled at a steady speed with a level string; four forces.
SKATE (exr:trd-skateboard, fig:trd-exr-skateboard): a boy and his skateboard, 52 kg, push a wall with 78 N for
0.40 s; then a friend of 39 kg (with her board) gets the same push for the same time.
MOON (exr:trd-moon): the pull of the Earth on the Moon 1.98e20 N (G M_E M_M / r^2 at r = 3.844e8 m, williams2024);
the Moon 7.35e22 kg, the Earth 5.97e24 kg.
WRONG (exr:trd-wrong-fbd, fig:trd-exr-wrong-fbd): three diagrams with one error each, (a) a car at a steady speed
with the forward push longer than the backward drag, (b) a puck that slows down, with an extra arrow m a, (c) a
child at rest on a swing, with the push of the child on the seat drawn on the child.
STACK (exr:trd-stack, fig:trd-exr-stack): a book of 6.0 N on a box of 40 N on the floor; then a friend pulls the
book up with 4.0 N.
CRATES (exr:trd-crates, fig:trd-exr-crates): 4.0, 6.0 and 10.0 kg in a row on a smooth floor, a push of 40 N on the
4.0 kg crate; then the six orders of the crates.
SLEDS (exr:trd-sleds, fig:trd-exr-sleds): a front sled of 8.0 kg and a back sled of 12 kg on level snow, the
friction of the snow 4.0 N and 6.0 N, a pull of 60 N on the front rope; the rope between them breaks above 45 N.
ROPE (exr:trd-heavy-rope, fig:trd-exr-heavy-rope): a rope of 12 kg and 8.0 m on smooth ice pulled at its front end
with 30 N; the pull at the middle and at 2.0 m from the back end.
WALK (exr:trd-walk-data): the rows of t = 0.2000, 0.3000 and 0.4000 s of data/S14/walking-grf/extract/stance.csv,
the mass 74.3 kg and the weight 74.3 x 9.81 = 728.9 N of sec:trd-walking.
ROCKET (exr:trd-rocket, fig:trd-exr-rocket): a model rocket of 0.12 kg, weight 0.12 x 9.81 = 1.18 N, a thrust of
6.0 N just after it leaves the pad; the same rocket and thrust far from any planet.
SWAP (exr:trd-lab-swap, fig:trd-exr-lab-swap, SIMULATED): the second run of lab:trd-two-scales, six readings one
second apart in each order of the scales. The pull at the hooks is a made-up smooth curve, 30 + 8 sin(2 pi t / 7)
newtons; scale A reads it, scale B reads 1.05 times it (a scale that reads 5 % high); each reading adds a normal
scatter of 0.3 N and is rounded to 0.5 N, as in _s14_08b; numpy default_rng(818). In the second order the scales are
swapped and the curve starts 3 s later.
TUG (exr:trd-tug-of-war, fig:trd-exr-tug-of-war): team A of 300 kg and team B of 200 kg on a light level rope; the
ground pushes the feet of A with 1350 N toward the side of A and the feet of B with 1250 N toward the side of B.
TRUCK (exr:trd-crate-truck): a crate of 50 kg on the floor of a truck that speeds up at 1.5 m/s^2 and then brakes at
2.0 m/s^2, with no sliding.
JUMP (exr:trd-jump, an estimate): a jumper of 60 kg leaves the floor at 2.5 m/s after a push of 0.25 s.
CHK: the numbers of the answers to the check blocks of index.md and sections 1 to 6.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style

G = 9.81                 # m/s^2, \const{g}
GM_E, G_NEWTON = 3.986004e14, 6.67430e-11


def f(x, d):
    return f"{x:.{d}f}"


def e(x, d):
    return f"{x:.{d}e}"


# ------------------------------------------------------------------------------------------------ the third law
SKATE_M, SKATE_F, SKATE_T, FRIEND_M = 52.0, 78.0, 0.40, 39.0
SKATE_A = SKATE_F / SKATE_M
SKATE_V = SKATE_A * SKATE_T
FRIEND_A = SKATE_F / FRIEND_M
FRIEND_V = FRIEND_A * SKATE_T
assert (f(SKATE_A, 1), f(SKATE_V, 2), f(FRIEND_A, 1), f(FRIEND_V, 2)) == ("1.5", "0.60", "2.0", "0.80")
# the gap that opens while the two friends push apart: the arms must stay in touch for 0.40 s
SKATE_GAP = 0.5 * (SKATE_A + FRIEND_A) * SKATE_T ** 2
assert SKATE_GAP < 0.3

MOON_F, MOON_M, EARTH_M = 1.98e20, 7.35e22, 5.97e24
_MOON_F = G_NEWTON * (GM_E / G_NEWTON) * 7.346e22 / 3.844e8 ** 2
assert e(_MOON_F, 2) == "1.98e+20" and e(GM_E / G_NEWTON, 2) == "5.97e+24"
MOON_AM, MOON_AE = MOON_F / MOON_M, MOON_F / EARTH_M
MOON_RATIO = MOON_AM / MOON_AE
assert (e(MOON_AM, 2), e(MOON_AE, 2), f(MOON_RATIO, 1), f(EARTH_M / MOON_M, 1)) == \
    ("2.69e-03", "3.32e-05", "81.2", "81.2")
MOON_APPLE = 3.3e-25          # the acceleration of the Earth in ex:trd-apple, m/s^2
assert e(round(MOON_AE, 7) / MOON_APPLE, 1) == "1.0e+20"

# ------------------------------------------------------------------------------------------------ free-body diagrams
WRONG_CAR = (9.0, 6.0)        # the lengths (in arrows of the drawing, no newtons) of the forward push and the drag
STACK_BOOK, STACK_BOX, STACK_PULL = 6.0, 40.0, 4.0
STACK_FLOOR = STACK_BOOK + STACK_BOX
STACK_ON_BOOK2 = STACK_BOOK - STACK_PULL
STACK_FLOOR2 = STACK_BOX + STACK_ON_BOOK2
assert (STACK_FLOOR, STACK_ON_BOOK2, STACK_FLOOR2) == (46.0, 2.0, 42.0) and STACK_FLOOR - STACK_PULL == STACK_FLOOR2

# ------------------------------------------------------------------------------------------------ systems
CRATES_M, CRATES_PUSH = (4.0, 6.0, 10.0), 40.0
CRATES_A = CRATES_PUSH / sum(CRATES_M)
CRATES_12 = (CRATES_M[1] + CRATES_M[2]) * CRATES_A
CRATES_23 = CRATES_M[2] * CRATES_A
assert (CRATES_A, CRATES_12, CRATES_23) == (2.0, 32.0, 20.0)
assert CRATES_PUSH - CRATES_12 == CRATES_M[0] * CRATES_A == 8.0
assert CRATES_12 - CRATES_23 == CRATES_M[1] * CRATES_A == 12.0


def crate_pushes(order):
    """The push across the first and the second contact for the crates in this order, the push on the first."""
    a = CRATES_PUSH / sum(order)
    return ((order[1] + order[2]) * a, order[2] * a)


import itertools  # noqa: E402

CRATES_ORDERS = {o: crate_pushes(o) for o in itertools.permutations(CRATES_M)}
CRATES_BEST = min(CRATES_ORDERS, key=lambda o: (max(CRATES_ORDERS[o]), CRATES_ORDERS[o][1]))
assert CRATES_BEST == (10.0, 6.0, 4.0) and CRATES_ORDERS[CRATES_BEST] == (20.0, 8.0)
assert max(CRATES_ORDERS[(10.0, 4.0, 6.0)]) == 20.0                     # the other order with 10 kg in front
assert sorted({max(v) for v in CRATES_ORDERS.values()}) == [20.0, 28.0, 32.0]

SLED_M, SLED_FR, SLED_P, SLED_MAX = (8.0, 12.0), (4.0, 6.0), 60.0, 45.0
SLED_A = (SLED_P - sum(SLED_FR)) / sum(SLED_M)
SLED_T = SLED_FR[1] + SLED_M[1] * SLED_A
assert (SLED_A, SLED_T, SLED_P - SLED_FR[0] - SLED_T, SLED_M[0] * SLED_A) == (2.5, 36.0, 20.0, 20.0)
# the friction is 0.50 N for each kilogram on both sleds, so T = (12/20) P for every pull P
assert SLED_FR[0] / SLED_M[0] == SLED_FR[1] / SLED_M[1] == 0.5
SLED_PMAX = SLED_MAX * sum(SLED_M) / SLED_M[1]
assert math.isclose(SLED_PMAX, 75.0)
_a = (SLED_PMAX - sum(SLED_FR)) / sum(SLED_M)
assert (f(_a, 2), f(SLED_FR[1] + SLED_M[1] * _a, 1)) == ("3.25", "45.0")

ROPE_M, ROPE_L, ROPE_F = 12.0, 8.0, 30.0
ROPE_A = ROPE_F / ROPE_M
ROPE_MID = ROPE_F * (ROPE_L / 2) / ROPE_L
ROPE_2 = ROPE_F * 2.0 / ROPE_L
assert (ROPE_A, ROPE_MID, ROPE_2) == (2.5, 15.0, 7.5)
assert (ROPE_M * 2.0 / ROPE_L) * ROPE_A == ROPE_2                         # the 2.0 m piece, 3.0 kg, at 2.5 m/s^2

# ------------------------------------------------------------------------------------------------ walking (real data)
HERE = os.path.dirname(os.path.abspath(__file__))
STANCE = os.path.join(HERE, "..", "..", "data", "S14", "walking-grf", "extract", "stance.csv")
with open(STANCE, newline="") as fh:
    _rows = {r["t_s"]: r for r in csv.DictReader(fh)}
WALK_M = 74.3
WALK_W = WALK_M * G
assert f(WALK_W, 1) == "728.9"
WALK_T = ("0.2000", "0.3000", "0.4000")
WALK_FWD = [float(_rows[t]["forward_N"]) for t in WALK_T]
WALK_UP = [float(_rows[t]["up_N"]) for t in WALK_T]
assert WALK_FWD == [-53.9, -25.9, 10.4] and WALK_UP == [699.0, 562.4, 677.3]
WALK_AF = [x / WALK_M for x in WALK_FWD]
WALK_NETUP = [u - 728.9 for u in WALK_UP]
WALK_AU = [x / WALK_M for x in WALK_NETUP]
assert [f(x, 2) for x in WALK_AF] == ["-0.73", "-0.35", "0.14"], WALK_AF
assert [f(x, 1) for x in WALK_NETUP] == ["-29.9", "-166.5", "-51.6"]
assert [f(x, 2) for x in WALK_AU] == ["-0.40", "-2.24", "-0.69"], WALK_AU
# the same with the unrounded weight
assert [f((u - WALK_W) / WALK_M, 2) for u in WALK_UP] == ["-0.40", "-2.24", "-0.69"]
# the right foot lands on plate 2 at frame 531, 0.560 s after the left foot lands (frame 363)
assert f((531 - 363) / 300, 3) == "0.560"

ROCKET_M, ROCKET_T = 0.12, 6.0
ROCKET_W = ROCKET_M * G
assert f(ROCKET_W, 2) == "1.18"
ROCKET_A = (ROCKET_T - 1.18) / ROCKET_M
ROCKET_A0 = ROCKET_T / ROCKET_M
assert (f(ROCKET_T - 1.18, 2), f(ROCKET_A, 1), f(ROCKET_A0, 0), f(ROCKET_A / G, 1)) == ("4.82", "40.2", "50", "4.1")
assert f((ROCKET_T - ROCKET_W) / ROCKET_M, 0) == "40"

# ------------------------------------------------------------------------------------------------ the lab (SIMULATED)
SWAP_SEED, SWAP_GAIN, SWAP_NOISE, SWAP_STEP = 818, 1.05, 0.3, 0.5


def swap_pull(t, order):
    """The made-up pull at the hooks (N) at the time t (s) in the order 0 (A at your hand) or 1 (swapped)."""
    return 30.0 + 8.0 * math.sin(2 * math.pi * (t + 3 * order) / 7.0)


def _read(x):
    return round(x / SWAP_STEP) * SWAP_STEP


def simulate_swap():
    rng = np.random.default_rng(SWAP_SEED)
    out = []
    for order in (0, 1):
        true = [swap_pull(t, order) for t in range(1, 7)]
        a = [_read(x + SWAP_NOISE * rng.normal()) for x in true]
        b = [_read(SWAP_GAIN * x + SWAP_NOISE * rng.normal()) for x in true]
        out.append((a, b))
    return out


SWAP = simulate_swap()
assert SWAP[0] == ([36.5, 38.0, 33.5, 26.5, 22.5, 23.5], [38.0, 39.5, 35.5, 28.0, 23.0, 24.5])
assert SWAP[1] == ([27.0, 22.5, 23.5, 30.0, 36.5, 38.0], [28.0, 23.0, 25.0, 31.5, 38.0, 40.5])
SWAP_DIFF = [[bb - aa for aa, bb in zip(a, b)] for a, b in SWAP]
assert SWAP_DIFF == [[1.5, 1.5, 2.0, 1.5, 0.5, 1.0], [1.0, 0.5, 1.5, 1.5, 1.5, 2.5]]
SWAP_SUM = [(sum(a), sum(b)) for a, b in SWAP]
assert [sum(d) for d in SWAP_DIFF] == [8.0, 8.5]
assert SWAP_SUM == [(180.5, 188.5), (177.5, 186.0)]
SWAP_RATIO = [sb / sa for sa, sb in SWAP_SUM]
assert [f(x, 3) for x in SWAP_RATIO] == ["1.044", "1.048"]
SWAP_ALL = (188.5 + 186.0) / (180.5 + 177.5)
assert f(SWAP_ALL, 3) == "1.046" and f(100 * (SWAP_ALL - 1), 1) == "4.6"
SWAP_MEANDIFF = [sum(d) / 6 for d in SWAP_DIFF]
assert [f(x, 2) for x in SWAP_MEANDIFF] == ["1.33", "1.42"]
# the readings of B divided by 1.046: the mean difference from A
SWAP_CORR = [[bb / 1.046 - aa for aa, bb in zip(a, b)] for a, b in SWAP]
assert [f(sum(d) / 6, 2) for d in SWAP_CORR] == ["-0.05", "0.05"], [sum(d) / 6 for d in SWAP_CORR]
assert max(abs(x) for d in SWAP_CORR for x in d) < 0.9
# the friend's pull in the first order, as the readings would say: B larger by 1.33 N on average

# ------------------------------------------------------------------------------------------------ misconceptions
TUG_MA, TUG_MB, TUG_GA, TUG_GB = 300.0, 200.0, 1350.0, 1250.0
TUG_A = (TUG_GA - TUG_GB) / (TUG_MA + TUG_MB)
TUG_T = TUG_GB + TUG_MB * TUG_A
assert (f(TUG_A, 2), f(TUG_T, 0), f(TUG_GA - TUG_T, 0), f(TUG_MA * TUG_A, 0)) == ("0.20", "1290", "60", "60")

TRUCK_M, TRUCK_A1, TRUCK_A2 = 50.0, 1.5, 2.0
assert (TRUCK_M * TRUCK_A1, TRUCK_M * TRUCK_A2) == (75.0, 100.0)

JUMP_M, JUMP_V, JUMP_T = 60.0, 2.5, 0.25
JUMP_A = JUMP_V / JUMP_T
JUMP_NET = JUMP_M * JUMP_A
JUMP_W = JUMP_M * G
JUMP_PUSH = JUMP_NET + JUMP_W
JUMP_EARTH = JUMP_PUSH - JUMP_W               # the push of the feet down minus the pull of the jumper up
JUMP_AE = JUMP_EARTH / EARTH_M
assert (f(JUMP_A, 1), f(JUMP_NET, 0), f(JUMP_W, 0), f(JUMP_PUSH, 0), f(JUMP_PUSH / JUMP_W, 1)) == \
    ("10.0", "600", "589", "1189", "2.0")
assert (f(JUMP_EARTH, 0), e(JUMP_AE, 1)) == ("600", "1.0e-22")
# the range of fair choices: 40 to 90 kg, 2 to 3 m/s, 0.2 to 0.4 s: the push of the floor is 1.5 to 3.5 times the weight
_r = [(v / t + G) / G for v in (2.0, 3.0) for t in (0.2, 0.4)]
assert (f(min(_r), 1), f(max(_r), 1)) == ("1.5", "2.5")

# ------------------------------------------------------------------------------------------------ the check answers
CHK = {
    "ready": (30 - 20, 12 / 4.0, 6.0 / 2.0),
    "third-law": (19.6 / 5.97e24,),
    "systems": (15 / 5.0, 4.0 * 15 / 5.0),
    "walking": (0.1067, 0.1933, 0.4533, 0.5400),
    "scales": (2.5 * G,),
}
assert f(CHK["ready"][1], 1) == "3.0" and e(CHK["third-law"][0], 1) == "3.3e-24"
assert CHK["systems"] == (3.0, 12.0) and f(CHK["scales"][0], 1) == "24.5"
# the times at which the up push of the plate crosses the weight 728.9 N (left foot alone)
_t = [(float(r["t_s"]), float(r["up_N"])) for r in _rows.values()]
_cross = [t1 for (t0, u0), (t1, u1) in zip(_t, _t[1:]) if (u0 > WALK_W) != (u1 > WALK_W)]
assert [f(x, 2) for x in _cross] == ["0.11", "0.19", "0.45", "0.54"], _cross


# ------------------------------------------------------------------------------------------------ drawing helpers
def kid(c, foot, h=1.0, facing=1, arm=-60.0, lean=0.0, color="ink", back=True):
    """A stick person of height h with the middle of the feet at `foot`, facing right (facing=1) or left (-1).
    arm is the angle of the front arm in degrees (0 points forward), and lean moves the top of the body forward.
    With back=False the back arm is left out (it lies behind the front arm).
    Gives back the front hand and the two feet."""
    x, y = foot
    s = facing
    hr = 0.11 * h
    hip = np.array([x + s * 0.4 * lean, y + 0.48 * h])
    neck = np.array([x + s * lean, y + 0.78 * h])
    c.circle(tuple(neck + (s * 0.3 * lean * 0.1, hr + 0.02 * h)), hr, color=color, width=style.VECTOR, fill="white")
    c.path([tuple(hip), tuple(neck)], color=color, width=style.CURVE)
    feet = (np.array([x - 0.12 * h, y]), np.array([x + 0.12 * h, y]))
    for q in feet:
        c.path([tuple(hip), tuple(q)], color=color, width=style.CURVE)
    sh = neck - (0, 0.05 * h)
    a = math.radians(arm)
    hand = sh + 0.32 * h * np.array([s * math.cos(a), math.sin(a)])
    c.path([tuple(sh), tuple(hand)], color=color, width=style.CURVE)
    if back:
        c.path([tuple(sh), tuple(sh + (-s * 0.1 * h, -0.27 * h))], color=color, width=style.CURVE)
    return hand, feet


def crate(c, x0, y0, w, h, fill="muted!30"):
    """A wooden crate seen from the side, lower left corner at (x0, y0), with two boards across it. Gives back its
    middle."""
    c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="ink", width=style.VECTOR, closed=True,
           fill=fill)
    for yy in (y0 + h / 3, y0 + 2 * h / 3):
        c.path([(x0, yy), (x0 + w, yy)], color="muted", width=style.CONSTR)
    return np.array([x0 + w / 2, y0 + h / 2])


def sled(c, x0, y0, w=0.6, h=0.12, fill="muted!35"):
    """A sled seen from the side on the snow line y0, its back at x0: a flat box on two runners that curl up in
    front. Gives back the points of the front and the back of the box at the height of the rope."""
    yb = y0 + 0.05
    c.path([(x0, yb), (x0 + w, yb), (x0 + w, yb + h), (x0, yb + h)], color="ink", width=style.VECTOR, closed=True,
           fill=fill)
    t = np.radians(np.linspace(-90, 90, 13))
    c.path([(x0 - 0.02, y0), (x0 + w, y0)] + [(x0 + w + 0.05 * math.cos(u), y0 + 0.05 + 0.05 * math.sin(u))
                                              for u in t], color="ink", width=style.CTRL)
    for xx in (x0 + 0.15 * w, x0 + 0.85 * w):
        c.path([(xx, y0), (xx, yb)], color="ink", width=style.CTRL)
    return np.array([x0 + w, yb + h / 2]), np.array([x0, yb + h / 2])


def snow(c, x0, x1, y=0.0):
    """Level snow or ice: a line with light dots under it."""
    c.path([(x0, y), (x1, y)], color="ink", width=style.VECTOR)
    for k, xx in enumerate(np.arange(x0 + 0.05, x1, 0.12)):
        c.point((xx, y - 0.035 - 0.025 * (k % 2)), r=0.6, color="muted")


if __name__ == "__main__":
    print(f"skate: a {SKATE_A:.4f} v {SKATE_V:.4f}; friend a {FRIEND_A:.4f} v {FRIEND_V:.4f}; gap {SKATE_GAP:.3f} m")
    print(f"moon: F from G {_MOON_F:.4e} N; a_M {MOON_AM:.4e} a_E {MOON_AE:.4e} ratio {MOON_RATIO:.3f}"
          f" masses {EARTH_M / MOON_M:.3f}")
    print(f"stack: floor {STACK_FLOOR}, with the pull: on book {STACK_ON_BOOK2}, floor {STACK_FLOOR2}")
    print(f"crates: a {CRATES_A}, 1-2 {CRATES_12}, 2-3 {CRATES_23}; orders",
          {o: v for o, v in CRATES_ORDERS.items()})
    print(f"sleds: a {SLED_A}, T {SLED_T}, front check {SLED_P - SLED_FR[0] - SLED_T}; P max {SLED_PMAX:.3f}")
    print(f"rope: a {ROPE_A}, middle {ROPE_MID}, 2.0 m {ROPE_2}")
    print("walk: t", WALK_T, "fwd", WALK_FWD, "up", WALK_UP, "a fwd", [round(x, 4) for x in WALK_AF],
          "net up", [round(x, 2) for x in WALK_NETUP], "a up", [round(x, 4) for x in WALK_AU])
    print(f"rocket: w {ROCKET_W:.4f}, a {ROCKET_A:.3f} ({(ROCKET_T - ROCKET_W) / ROCKET_M:.3f}), a/g {ROCKET_A / G:.3f},"
          f" space {ROCKET_A0:.2f}")
    print("swap (simulated):", SWAP, "diff", SWAP_DIFF, "sums", SWAP_SUM, "ratios", [round(x, 4) for x in SWAP_RATIO],
          f"all {SWAP_ALL:.4f}", "mean diff", [round(x, 3) for x in SWAP_MEANDIFF],
          "corrected mean diff", [round(sum(d) / 6, 3) for d in SWAP_CORR])
    print(f"tug: a {TUG_A:.4f} T {TUG_T:.2f}; truck {TRUCK_M * TRUCK_A1} {TRUCK_M * TRUCK_A2}")
    print(f"jump: a {JUMP_A:.3f} net {JUMP_NET:.1f} w {JUMP_W:.2f} push {JUMP_PUSH:.2f} ratio {JUMP_PUSH / JUMP_W:.3f};"
          f" on the Earth {JUMP_EARTH:.1f} N, a_E {JUMP_AE:.3e}; range {min(_r):.2f} to {max(_r):.2f}")
    print("chk", CHK, "crossings", _cross)
