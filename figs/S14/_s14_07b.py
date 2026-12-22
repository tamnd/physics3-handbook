"""S14, Chapter 7, sections 4 to 7 (part W2): the numbers of 04-snd-method, 05-snd-changing-force, 06-snd-cart-lab
and 07-snd-misconceptions, shared by the figures s14-07-... of these sections. All the numbers are made up for the
text, except Bolt's split times (Graubner and Nixdorf 2011, data/S14/berlin-2009-100m) and the lab readings, which
are SIMULATED. Run this file to print every number that the text gives.

CAR (ex:snd-car): the car of ex:inr-car, 1300 kg, at 100 km/h with the drag of the air 320 N and the rolling
resistance 130 N; the driver presses the pedal and the forward push of the road becomes 1750 N: net 1300 N,
a = 1.00 m/s^2. From 100 to 110 km/h (2.778 m/s): 2.78 s. At 110 km/h the drag is about 320 (1.1)^2 = 387 N.
BOLT (ex:snd-bolt): 10 m from the push (0.146 s after the gun) to the 10 m mark (1.88 s): 1.734 s. A constant
acceleration from rest gives a = 2 x / t^2 = 6.652 m/s^2; with an assumed mass of 94 kg the net force is 625 N. From
the gun (1.88 s) it would be 5.659 m/s^2 and 532 N. The model speed at 10 m, a t = 11.5 m/s, is more than the mean
speed from 10 to 20 m, 10.0 m/s. The mean speed of each 10 m at the middle of its time, for fig:snd-bolt-speed.
SKATER (ex:snd-skater): 60 kg stops from 5.0 m/s in 2.0 s: a = -2.5 m/s^2, F_net = -150 N, over 5.0 m.
SLED (ex:snd-sled): 20 kg, the pull of the rope 60 N, the friction of the snow 20 N: net 40 N, a = 2.0 m/s^2; from
rest, after 3.0 s: 6.0 m/s, 9.0 m. If the rope goes slack: -1.0 m/s^2, it stops 6.0 s later.
FG (fig:snd-force-graph): a cart of 2.0 kg on a level floor with no friction; the push grows from 0 to 4.0 N in
2.0 s, stays at 4.0 N to 4.0 s, then stops. a: 0 to 2.0 m/s^2, 2.0, 0. v: 2.0 m/s at 2.0 s, 6.0 m/s from 4.0 s on.
STOP (fig:snd-push-stops): the same cart, a push of 3.0 N for 2.0 s against a friction of 1.0 N: net +2.0 N, a = +1.0
m/s^2, v = 2.0 m/s at 2.0 s; then net -1.0 N, a = -0.50 m/s^2, the cart stops at 6.0 s.
SKATE (ex:snd-push-area): a skateboarder of 50 kg at rest; the push of a friend grows from 0 to 150 N in 0.40 s, stays
at 150 N for 0.60 s, and falls to 0 in 0.40 s. a up to 3.0 m/s^2; areas 0.60 + 1.80 + 0.60 = 3.0 m/s.
LAB (lab:snd-band-cart, SIMULATED): the pull of the band 1.20 N; moving masses 0.812, 1.214 and 1.607 kg (cart, box,
phone, books); three runs each. The level of each run is F/m (1 + 0.04 z), z normal, and the phone trace has a normal
noise of 0.06 m/s^2 at 50 readings each second; the reading of a run is the mean of the trace from 0.6 s to 1.2 s,
to 0.01 m/s^2; numpy default_rng(707). The fit of a against 1/m through the origin, and the steepest and least steep
lines through the origin and all the error bars (half ranges). A bottle of 0.122 kg hangs on the band at the same
stretch: its weight is 1.197 N.
"""

import csv
import math
import os

import numpy as np

G = 9.81    # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ section 4
CAR_M, CAR_FWD, CAR_DRAG, CAR_ROLL = 1300.0, 1750.0, 320.0, 130.0
CAR_NET = CAR_FWD - CAR_DRAG - CAR_ROLL
CAR_A = CAR_NET / CAR_M
CAR_V1, CAR_V2 = 100.0, 110.0                     # km/h
CAR_DV = (CAR_V2 - CAR_V1) / 3.6
CAR_T = CAR_DV / CAR_A
CAR_DRAG2 = CAR_DRAG * (CAR_V2 / CAR_V1) ** 2
assert (CAR_NET, CAR_A) == (1300.0, 1.0)
assert f"{CAR_DV:.2f} {CAR_T:.2f} {CAR_T:.1f} {CAR_DRAG2:.0f}" == "2.78 2.78 2.8 387", (CAR_DV, CAR_T, CAR_DRAG2)

HERE = os.path.dirname(os.path.abspath(__file__))
SPLITS = os.path.join(HERE, "..", "..", "data", "S14", "berlin-2009-100m", "extract", "splits_10m.csv")
with open(SPLITS, newline="") as fh:
    _bolt = next(r for r in csv.DictReader(fh) if r["athlete"] == "Bolt")
BOLT_REACT = float(_bolt["reaction_s"])
BOLT_SPLITS = [float(_bolt[f"t{10 * k}_s"]) for k in range(1, 11)]
assert BOLT_REACT == 0.146 and BOLT_SPLITS[0] == 1.88 and BOLT_SPLITS[1] == 2.88 and BOLT_SPLITS[-1] == 9.58
BOLT_M = 94.0                                      # kg, an assumed value (the data set does not give it)
BOLT_X = 10.0
BOLT_T = BOLT_SPLITS[0] - BOLT_REACT
BOLT_A = 2 * BOLT_X / BOLT_T ** 2
BOLT_F = BOLT_M * BOLT_A
BOLT_A_GUN = 2 * BOLT_X / BOLT_SPLITS[0] ** 2
BOLT_F_GUN = BOLT_M * BOLT_A_GUN
BOLT_V10 = BOLT_A * BOLT_T                         # the speed at 10 m in the model
BOLT_MEAN2 = BOLT_X / (BOLT_SPLITS[1] - BOLT_SPLITS[0])
assert f"{BOLT_T:.3f} {BOLT_A:.3f} {BOLT_A:.2f} {BOLT_F:.1f} {BOLT_F:.0f}" == "1.734 6.652 6.65 625.3 625", \
    (BOLT_T, BOLT_A, BOLT_F)
assert f"{BOLT_A_GUN:.3f} {BOLT_A_GUN:.2f} {BOLT_F_GUN:.0f} {1 - BOLT_F_GUN / BOLT_F:.2f}" == "5.659 5.66 532 0.15"
assert f"{BOLT_V10:.2f} {BOLT_V10:.1f} {BOLT_MEAN2:.1f}" == "11.53 11.5 10.0", BOLT_V10
assert f"{94 * 6.65:.0f}" == "625"                 # the printed a gives the printed force
# the mean speed of each 10 m, at the middle of its time (from the gun), with its error from 0.02 s on each time
_tt = [BOLT_REACT] + BOLT_SPLITS
BOLT_MID = [(a + b) / 2 for a, b in zip(_tt, _tt[1:])]
BOLT_V = [10.0 / (b - a) for a, b in zip(_tt, _tt[1:])]
BOLT_EV = [v * (0.02 if k == 0 else 0.04) / (b - a) for k, (v, a, b) in enumerate(zip(BOLT_V, _tt, _tt[1:]))]
assert f"{BOLT_V[0]:.2f} {BOLT_V[1]:.2f} {BOLT_MID[0]:.3f}" == "5.77 10.00 1.013"

SKATER_M, SKATER_V0, SKATER_T = 60.0, 5.0, 2.0
SKATER_A = (0.0 - SKATER_V0) / SKATER_T
SKATER_F = SKATER_M * SKATER_A
SKATER_X = 0.5 * (SKATER_V0 + 0.0) * SKATER_T
assert (SKATER_A, SKATER_F, SKATER_X) == (-2.5, -150.0, 5.0)

SLED_M, SLED_PULL, SLED_FRIC, SLED_T = 20.0, 60.0, 20.0, 3.0
SLED_NET = SLED_PULL - SLED_FRIC
SLED_A = SLED_NET / SLED_M
SLED_V = SLED_A * SLED_T
SLED_X = 0.5 * SLED_A * SLED_T ** 2
SLED_A2 = -SLED_FRIC / SLED_M
SLED_T2 = -SLED_V / SLED_A2
assert (SLED_NET, SLED_A, SLED_V, SLED_X, SLED_A2, SLED_T2) == (40.0, 2.0, 6.0, 9.0, -1.0, 6.0)

# ------------------------------------------------------------------------------------------------ section 5
FG_M = 2.0


def fg_force(t):
    """The push on the cart of fig:snd-force-graph, in newtons, at the time t in seconds."""
    return 2.0 * t if t < 2.0 else (4.0 if t < 4.0 else 0.0)


def fg_speed(t):
    """The velocity of the cart, the area under its acceleration-time graph from 0 to t."""
    if t <= 2.0:
        return 0.5 * t * t                        # a = t / 1 s^2 here, so the area is t^2 / 2
    return 2.0 + 2.0 * (min(t, 4.0) - 2.0)


assert fg_force(1.0) / FG_M == 1.0 and fg_force(3.0) / FG_M == 2.0
assert (fg_speed(2.0), fg_speed(4.0), fg_speed(6.0)) == (2.0, 6.0, 6.0)

STOP_M, STOP_PUSH, STOP_FRIC, STOP_T = 2.0, 3.0, 1.0, 2.0
STOP_NET1 = STOP_PUSH - STOP_FRIC
STOP_A1 = STOP_NET1 / STOP_M
STOP_V = STOP_A1 * STOP_T
STOP_A2 = -STOP_FRIC / STOP_M
STOP_END = STOP_T + STOP_V / -STOP_A2
assert (STOP_NET1, STOP_A1, STOP_V, STOP_A2, STOP_END) == (2.0, 1.0, 2.0, -0.5, 6.0)

SKATE_M, SKATE_F = 50.0, 150.0
SKATE_UP, SKATE_HOLD, SKATE_DOWN = 0.40, 0.60, 0.40
SKATE_A = SKATE_F / SKATE_M
SKATE_AREAS = [0.5 * SKATE_UP * SKATE_A, SKATE_HOLD * SKATE_A, 0.5 * SKATE_DOWN * SKATE_A]
SKATE_V = sum(SKATE_AREAS)
SKATE_FULL = SKATE_UP / 2 + SKATE_HOLD + SKATE_DOWN / 2        # the same area as the full push for this time
assert f"{SKATE_A:.1f} " + " ".join(f"{x:.2f}" for x in SKATE_AREAS) + f" {SKATE_V:.2f} {SKATE_FULL:.2f}" == \
    "3.0 0.60 1.80 0.60 3.00 1.00"


def skate_force(t):
    """The push of the friend in ex:snd-push-area, in newtons."""
    t1, t2, t3 = SKATE_UP, SKATE_UP + SKATE_HOLD, SKATE_UP + SKATE_HOLD + SKATE_DOWN
    if t <= 0 or t >= t3:
        return 0.0
    if t < t1:
        return SKATE_F * t / t1
    if t < t2:
        return SKATE_F
    return SKATE_F * (t3 - t) / SKATE_DOWN


# ------------------------------------------------------------------------------------------------ section 6 (SIMULATED)
LAB_F = 1.20
LAB_MASS = [0.812, 1.214, 1.607]
LAB_SCATTER, LAB_NOISE, LAB_RATE, LAB_SEED = 0.04, 0.06, 50, 707
LAB_T0, LAB_RISE, LAB_STOP, LAB_END = 0.30, 0.10, 1.40, 2.0      # the pull starts, the band is up, the cushion, end
LAB_W0, LAB_W1 = 0.6, 1.2                                          # the window the reader averages
LAB_T = np.arange(0, round(LAB_END * LAB_RATE) + 1) / LAB_RATE


def lab_trace(level, rng):
    """The phone reading along the board in one run: zero, the pull at a steady level, the stop on the cushion."""
    a = np.zeros_like(LAB_T)
    for i, t in enumerate(LAB_T):
        if LAB_T0 <= t < LAB_T0 + LAB_RISE:
            a[i] = level * (t - LAB_T0) / LAB_RISE
        elif LAB_T0 + LAB_RISE <= t < LAB_STOP:
            a[i] = level
        elif LAB_STOP <= t < LAB_STOP + 0.12:
            a[i] = -4.0 * math.sin(math.pi * (t - LAB_STOP) / 0.12)
    return a + rng.normal(0.0, LAB_NOISE, a.size)


def simulate_lab():
    rng = np.random.default_rng(LAB_SEED)
    traces, reads = [], []
    for m in LAB_MASS:
        row, rtr = [], []
        for _ in range(3):
            level = LAB_F / m * (1 + LAB_SCATTER * rng.normal())
            tr = lab_trace(level, rng)
            win = (LAB_T >= LAB_W0 - 1e-9) & (LAB_T <= LAB_W1 + 1e-9)
            row.append(round(float(tr[win].mean()), 2))
            rtr.append(tr)
        reads.append(row)
        traces.append(rtr)
    return traces, reads


LAB_TRACES, LAB_READ = simulate_lab()
LAB_INV = [1 / m for m in LAB_MASS]
LAB_MEAN = [sum(r) / 3 for r in LAB_READ]
LAB_HALF = [(max(r) - min(r)) / 2 for r in LAB_READ]
LAB_K = sum(x * y for x, y in zip(LAB_INV, LAB_MEAN)) / sum(x * x for x in LAB_INV)
LAB_HI = min((y + e) / x for x, y, e in zip(LAB_INV, LAB_MEAN, LAB_HALF))
LAB_LO = max((y - e) / x for x, y, e in zip(LAB_INV, LAB_MEAN, LAB_HALF))
LAB_U = (LAB_HI - LAB_LO) / 2
LAB_BOTTLE = 0.122
LAB_BOTTLE_W = LAB_BOTTLE * G
LAB_SHOW = (0, 0)                                  # the trace drawn in fig:snd-lab-trace: the lightest mass, run 1
assert f"{LAB_BOTTLE_W:.3f} {LAB_BOTTLE_W:.2f}" == "1.197 1.20"
assert LAB_READ == [[1.48, 1.41, 1.44], [0.93, 0.98, 0.98], [0.77, 0.75, 0.73]]

if __name__ == "__main__":
    print(f"car: net {CAR_NET:.0f} N, a {CAR_A} m/s^2, dv {CAR_DV:.3f} m/s, t {CAR_T:.3f} s, drag at 110 {CAR_DRAG2:.1f}")
    print(f"bolt: t {BOLT_T:.3f} s, a {BOLT_A:.4f}, F {BOLT_F:.1f} N; from gun a {BOLT_A_GUN:.4f}, F {BOLT_F_GUN:.1f}"
          f" ({100 * (1 - BOLT_F_GUN / BOLT_F):.1f} % less); v10 {BOLT_V10:.2f}, mean 10-20 m {BOLT_MEAN2:.2f}")
    print("bolt mean speeds:", " ".join(f"{t:.3f}:{v:.2f}+-{e:.2f}" for t, v, e in zip(BOLT_MID, BOLT_V, BOLT_EV)))
    print(f"skater a {SKATER_A} F {SKATER_F} x {SKATER_X}; sled net {SLED_NET} a {SLED_A} v {SLED_V} x {SLED_X}"
          f" a2 {SLED_A2} t2 {SLED_T2}")
    print(f"stop: a1 {STOP_A1} v {STOP_V} a2 {STOP_A2} end {STOP_END}; skate a {SKATE_A} areas {SKATE_AREAS} v {SKATE_V}")
    print("lab readings:", LAB_READ)
    print("lab 1/m:", [f"{x:.3f}" for x in LAB_INV], "means:", [f"{x:.4f}" for x in LAB_MEAN],
          "half:", [f"{x:.3f}" for x in LAB_HALF])
    print(f"lab fit k {LAB_K:.4f} hi {LAB_HI:.4f} lo {LAB_LO:.4f} u {LAB_U:.4f}; bottle {LAB_BOTTLE_W:.4f} N")
    for m, mean in zip(LAB_MASS, LAB_MEAN):
        print(f"  m {m}: m a = {m * mean:.4f} N, F/m = {LAB_F / m:.4f}")
    print(f"lab: mass ratio {LAB_MASS[2] / LAB_MASS[0]:.3f}, a ratio {LAB_MEAN[2] / LAB_MEAN[0]:.3f}, "
          f"phone 0.2/{LAB_MASS[0]} = {0.2 / LAB_MASS[0]:.3f}, chk 1.20/0.60 = {1.20 / 0.60:.2f}")


# ------------------------------------------------------------------------------------------------ drawing helpers
def sled_side(c, x0, y0, w=0.7, h=0.22):
    """A sled seen from the side, facing right: a box-like body on a runner that curls up at the front. (x0, y0) is
    the back end of the runner on the ground. Gives back the middle of the body."""
    from phb.figlib import style
    r = 0.06                                         # the height of the body above the runner
    c.path([(x0, y0), (x0 + w, y0), (x0 + w + 0.06, y0 + 0.02), (x0 + w + 0.1, y0 + 0.07),
            (x0 + w + 0.08, y0 + 0.11)], color="ink", width=style.VECTOR)
    for s in (0.2, 0.8):
        c.path([(x0 + s * w, y0), (x0 + s * w, y0 + r)], color="ink", width=style.CTRL)
    c.rounded_rect(x0, y0 + r, x0 + w, y0 + r + h, 0.03, color="ink", width=style.VECTOR, fill="muted!30")
    return (x0 + w / 2, y0 + r + h / 2)
