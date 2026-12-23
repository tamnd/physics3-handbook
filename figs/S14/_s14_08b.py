"""S14, Chapter 8, sections 5 to 7 (part W2): the numbers of 05-trd-walking, 06-trd-scales-lab and
07-trd-misconceptions, shared by the figures s14-08-... of these sections, and the drawing helpers of these figures.
Run this file to print every number that the text gives.

WALK (sec:trd-walking, ex:trd-walker): one stance of the left foot of subject 1 of Fukuchi, Fukuchi and Duarte (2018),
overground trial 2 at the comfortable speed 1.21 m/s, on force plate 1 (data/S14/walking-grf, real data). The extract
gives the push of the plate on the foot at 300 Hz: forward, up and sideways, against the time from the first frame on
the plate. The walker has a mass of 74.3 kg; its weight is m g = 728.9 N with g = 9.81 m/s^2. The foot is on the plate
for 0.673 s; the right foot lands on plate 2 at 0.560 s. The areas of the backward and the forward parts of the
forward force (trapezoid rule) divided by the mass give the change of velocity that each part gives the walker.
At t = 0.500 s (only the left foot on the ground) the push of the ground is 84.6 N forward and 749.3 N up.

LAB (lab:trd-two-scales, SIMULATED): two spring scales of range 50 N hooked together, filmed, read from the video every
0.5 s to the nearest 0.5 N. Three runs: (1) scale B on a door handle, the reader pulls scale A; (2) the reader and a
friend pull against each other and stand still; (3) the reader walks and pulls the friend along. The pull at the hooks
is a smooth made-up curve for each run, the same for both scales (the third law); each reading adds a normal scatter
of 0.3 N (the needle shakes, the frame blurs) and is rounded to 0.5 N. numpy default_rng(808). For each run: the slope
of the line through the origin that fits the readings of B against those of A, and the mean and the range of B - A.

CRASH (mis:trd-bigger-pushes, fig:trd-mis-crash, a MODEL, not a measurement): cart A of 1.0 kg at 0.50 m/s runs into
cart B of 0.25 kg at rest. A light spring bumper, no losses: while they touch, the force between them is a half
sine of 0.050 s, from 10 ms to 60 ms. The area is 2 m v0 with the reduced mass m = 0.20 kg: 0.20 N s, so the largest
force is pi 0.20 / (2 0.050) = 6.3 N. A slows from 0.50 to 0.30 m/s, B speeds up from 0 to 0.80 m/s.
BOOK (mis:trd-weight-normal-pair, fig:trd-mis-book): a book of weight 10 N on a table: the push of the table is 10 N;
a hand presses down with 15 N: 25 N; the table is gone: 0 N. The weight stays 10 N.
"""

import csv
import math
import os

import numpy as np

G = 9.81    # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ section 5 (real data)
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "S14", "walking-grf", "extract")
with open(os.path.join(DATA, "stance.csv"), newline="") as fh:
    _rows = list(csv.DictReader(fh))
WALK_T = np.array([float(r["t_s"]) for r in _rows])
WALK_FWD = np.array([float(r["forward_N"]) for r in _rows])
WALK_UP = np.array([float(r["up_N"]) for r in _rows])
WALK_SIDE = np.array([float(r["side_N"]) for r in _rows])
with open(os.path.join(DATA, "walker.csv"), newline="") as fh:
    _w = next(csv.DictReader(fh))
WALK_M = float(_w["mass_kg"])
WALK_SPEED = float(_w["speed_m_s"])
WALK_RATE = float(_w["rate_Hz"])
WALK_ON = (int(_w["last_frame_on_plate"]) - int(_w["first_frame_on_plate"])) / WALK_RATE
WALK_OTHER = (int(_w["right_foot_lands_frame"]) - int(_w["first_frame_on_plate"])) / WALK_RATE
WALK_W = WALK_M * G
assert (WALK_M, WALK_SPEED, WALK_RATE) == (74.3, 1.21, 300.0)
assert f"{WALK_ON:.3f} {WALK_OTHER:.3f} {WALK_W:.1f}" == "0.673 0.560 728.9", (WALK_ON, WALK_OTHER, WALK_W)


def _peak(f, t0=-1.0, t1=9.0, sign=1):
    k = [i for i in range(len(WALK_T)) if t0 <= WALK_T[i] <= t1]
    i = max(k, key=lambda j: sign * f[j])
    return float(WALK_T[i]), float(f[i])


WALK_UP1 = _peak(WALK_UP, 0.0, 0.25)              # the first hump of the up force
WALK_VALLEY = _peak(WALK_UP, 0.2, 0.4, sign=-1)   # the dip between the humps
WALK_UP2 = _peak(WALK_UP, 0.4, 0.6)               # the second hump
WALK_BACK = _peak(WALK_FWD, 0.0, 0.3, sign=-1)    # the largest backward force
WALK_FMAX = _peak(WALK_FWD, 0.3, 0.7)             # the largest forward force
_i = next(i for i in range(len(WALK_T)) if WALK_T[i] > 0.1 and WALK_FWD[i] < 0 <= WALK_FWD[i + 1])
WALK_CROSS = float(WALK_T[_i + 1])                # the forward force turns from backward to forward
_dt = np.diff(WALK_T)
WALK_AREA_BACK = float(np.sum(_dt * (np.minimum(WALK_FWD[:-1], 0) + np.minimum(WALK_FWD[1:], 0)) / 2))
WALK_AREA_FWD = float(np.sum(_dt * (np.maximum(WALK_FWD[:-1], 0) + np.maximum(WALK_FWD[1:], 0)) / 2))
WALK_DV_BACK = WALK_AREA_BACK / WALK_M
WALK_DV_FWD = WALK_AREA_FWD / WALK_M
assert f"{WALK_UP1[0]:.2f} {WALK_UP1[1]:.0f} {WALK_VALLEY[0]:.2f} {WALK_VALLEY[1]:.0f} {WALK_UP2[0]:.2f} " \
       f"{WALK_UP2[1]:.0f}" == "0.14 833 0.30 562 0.50 754", (WALK_UP1, WALK_VALLEY, WALK_UP2)
assert f"{WALK_BACK[0]:.2f} {WALK_BACK[1]:.0f} {WALK_FMAX[0]:.2f} {WALK_FMAX[1]:.0f} {WALK_CROSS:.2f}" == \
    "0.08 -133 0.59 146 0.38", (WALK_BACK, WALK_FMAX, WALK_CROSS)
assert f"{WALK_AREA_BACK:.2f} {WALK_AREA_FWD:.2f} {WALK_DV_BACK:.3f} {WALK_DV_FWD:.3f}" == \
    "-22.12 22.01 -0.298 0.296", (WALK_AREA_BACK, WALK_AREA_FWD)
assert f"{-22.12 / 74.3:.3f} {22.01 / 74.3:.3f}" == "-0.298 0.296"          # from the printed areas

# ex:trd-walker: the instant 0.500 s after the left foot lands, before the right foot lands
EX_T = 0.5
_k = int(np.argmin(abs(WALK_T - EX_T)))
EX_FWD, EX_UP, EX_SIDE = float(WALK_FWD[_k]), float(WALK_UP[_k]), float(WALK_SIDE[_k])
EX_W = round(WALK_W, 1)                           # the printed weight, 728.9 N
EX_NET_UP = EX_UP - EX_W
EX_A_FWD = EX_FWD / WALK_M
EX_A_UP = EX_NET_UP / WALK_M
assert abs(WALK_T[_k] - EX_T) < 1e-9 and EX_T < WALK_OTHER
assert (EX_FWD, EX_UP, EX_SIDE) == (84.6, 749.3, 30.1)
assert f"{EX_NET_UP:.1f} {EX_A_FWD:.2f} {EX_A_UP:.2f} {EX_FWD / EX_W:.3f} {EX_SIDE / WALK_M:.2f}" == \
    "20.4 1.14 0.27 0.116 0.41", (EX_NET_UP, EX_A_FWD, EX_A_UP)


# ------------------------------------------------------------------------------------------------ section 6 (SIMULATED)
LAB_SEED, LAB_NOISE, LAB_STEP, LAB_DT = 808, 0.3, 0.5, 0.5
LAB_RUNS = ("door handle", "standing", "walking")
LAB_TIMES = [np.arange(0, 12.0 + 1e-9, LAB_DT), np.arange(0, 12.0 + 1e-9, LAB_DT), np.arange(0, 12.0 + 1e-9, LAB_DT)]


def lab_pull(run, t):
    """The pull at the hooks (N) in run 0, 1 or 2 at the time t (s): made-up smooth curves."""
    if run == 0:      # the reader pulls slowly up to about 40 N, holds, and lets go slowly
        return 40.0 * math.sin(math.pi * min(max(t - 1.0, 0.0), 10.0) / 10.0) ** 2
    if run == 1:      # a tug of war at rest: the pull rises and wobbles
        return (1 - math.exp(-t / 1.2)) * (22.0 + 8.0 * math.sin(1.3 * t) + 4.0 * math.sin(3.1 * t + 0.5))
    # walking: the reader starts, the friend resists, then follows, then the reader stops
    return (1 - math.exp(-t / 0.8)) * (18.0 + 12.0 * math.sin(0.9 * t - 0.3) ** 2 + 5.0 * math.sin(2.6 * t)) \
        * (1 if t < 11.0 else max(0.0, 1 - (t - 11.0)))


def _read(x):
    v = round(x / LAB_STEP) * LAB_STEP
    return max(v, 0.0) + 0.0


def simulate_lab():
    rng = np.random.default_rng(LAB_SEED)
    runs = []
    for k, ts in enumerate(LAB_TIMES):
        f = np.array([lab_pull(k, t) for t in ts])
        a = np.array([_read(x + rng.normal(0.0, LAB_NOISE)) for x in f])
        b = np.array([_read(x + rng.normal(0.0, LAB_NOISE)) for x in f])
        runs.append((ts, f, a, b))
    return runs


LAB = simulate_lab()


def lab_stats(a, b):
    """The slope of the line through the origin that fits b against a, and the mean, the least and the largest b - a."""
    k = float(np.sum(a * b) / np.sum(a * a))
    d = b - a
    return k, float(d.mean()), float(d.min()), float(d.max())


LAB_STATS = [lab_stats(a, b) for (_, _, a, b) in LAB]
_all_a = np.concatenate([r[2] for r in LAB])
_all_b = np.concatenate([r[3] for r in LAB])
LAB_ALL = lab_stats(_all_a, _all_b)
LAB_N = len(_all_a)
LAB_MAXREAD = float(max(_all_a.max(), _all_b.max()))
assert [len(r[2]) for r in LAB] == [25, 25, 25] and LAB_N == 75 and LAB_MAXREAD == 40.0
assert " ".join(f"{s[0]:.3f} {s[1]:+.2f} {s[2]:+.1f} {s[3]:+.1f}" for s in LAB_STATS) == \
    "0.990 -0.04 -1.5 +1.0 1.002 +0.06 -0.5 +1.0 0.994 -0.02 -1.0 +1.0", LAB_STATS
assert f"{LAB_ALL[0]:.3f} {LAB_ALL[1]:.2f} {LAB_ALL[2]:+.1f} {LAB_ALL[3]:+.1f}" == "0.995 0.00 -1.5 +1.0", LAB_ALL
# the table of run 3 at whole seconds (the readings of A and B and their difference)
LAB_TAB = [(float(t), float(a), float(b)) for t, a, b in zip(LAB[2][0][::2], LAB[2][2][::2], LAB[2][3][::2])]
assert " ".join(f"{a:g}/{b:g}" for _, a, b in LAB_TAB) == \
    "0/0.5 18/17.5 24/24 28.5/28 14/14.5 29.5/29.5 28.5/28.5 16/16 27/26 25/25 27/27 17/17 0/1", LAB_TAB
assert sum(b - a for _, a, b in LAB_TAB) == 0.0


# ------------------------------------------------------------------------------------------------ section 7 (a model)
CR_MA, CR_MB, CR_V0 = 1.0, 0.25, 0.50          # kg, kg, m/s
CR_T0, CR_T = 0.010, 0.050                     # s: the bumpers touch from CR_T0 for CR_T
CR_MU = CR_MA * CR_MB / (CR_MA + CR_MB)        # the reduced mass
CR_J = 2 * CR_MU * CR_V0                       # the area of each force graph (N s)
CR_FMAX = math.pi * CR_J / (2 * CR_T)
CR_DVA, CR_DVB = -CR_J / CR_MA, CR_J / CR_MB


def crash_force(t):
    """The push of cart A on cart B (N) at the time t (s); the push of B on A is the same with a minus sign."""
    return CR_FMAX * math.sin(math.pi * (t - CR_T0) / CR_T) if CR_T0 <= t <= CR_T0 + CR_T else 0.0


def crash_area(t):
    """The area under the graph of crash_force from 0 to t (N s)."""
    x = min(max(t - CR_T0, 0.0), CR_T)
    return CR_FMAX * CR_T / math.pi * (1 - math.cos(math.pi * x / CR_T))


assert f"{CR_MU:.2f} {CR_J:.2f} {CR_FMAX:.2f} {CR_DVA:.2f} {CR_DVB:.2f}" == "0.20 0.20 6.28 -0.20 0.80"
assert f"{CR_V0 + CR_DVA:.2f} {CR_DVB:.2f} {crash_area(1.0):.3f}" == "0.30 0.80 0.200"
assert abs(CR_MA * CR_V0 - (CR_MA * (CR_V0 + CR_DVA) + CR_MB * CR_DVB)) < 1e-12        # the momentum stays the same
assert abs(0.5 * CR_MA * CR_V0 ** 2 - 0.5 * CR_MA * (CR_V0 + CR_DVA) ** 2 - 0.5 * CR_MB * CR_DVB ** 2) < 1e-12  # no losses
assert f"{1.0 * 0.20:.2f} {0.25 * 0.80:.2f}" == "0.20 0.20"     # the products m dv of the text
# the book of fig:trd-mis-book: weight, push of the hand, push of the table (N)
BOOK = [(10.0, 0.0, 10.0), (10.0, 15.0, 25.0), (10.0, 0.0, 0.0)]
assert all(w + h == t for w, h, t in BOOK[:2])


if __name__ == "__main__":
    print(f"walk: m {WALK_M} kg, W {WALK_W:.3f} N, speed {WALK_SPEED} m/s, on plate {WALK_ON:.4f} s, "
          f"right foot lands {WALK_OTHER:.4f} s")
    print(f"  up humps {WALK_UP1} {WALK_UP2}, valley {WALK_VALLEY}; up1/W {WALK_UP1[1] / WALK_W:.3f}")
    print(f"  back {WALK_BACK}, forward max {WALK_FMAX}, crossing {WALK_CROSS:.4f}")
    print(f"  areas back {WALK_AREA_BACK:.4f} fwd {WALK_AREA_FWD:.4f}; dv {WALK_DV_BACK:.4f} {WALK_DV_FWD:.4f} "
          f"sum {WALK_DV_BACK + WALK_DV_FWD:.4f}")
    print(f"  example t {EX_T}: fwd {EX_FWD} up {EX_UP} side {EX_SIDE}; W {EX_W}; net up {EX_NET_UP:.2f}; "
          f"a fwd {EX_A_FWD:.4f} a up {EX_A_UP:.4f}; fwd/W {EX_FWD / EX_W:.4f}; a side {EX_SIDE / WALK_M:.3f}")
    for k, (ts, f, a, b) in enumerate(LAB):
        s = LAB_STATS[k]
        print(f"lab run {k + 1} ({LAB_RUNS[k]}): n {len(a)}, max {max(a.max(), b.max())}, slope {s[0]:.4f}, "
              f"mean diff {s[1]:.3f}, min {s[2]}, max {s[3]}")
        print("   t:", " ".join(f"{x:g}" for x in ts))
        print("   A:", " ".join(f"{x:g}" for x in a))
        print("   B:", " ".join(f"{x:g}" for x in b))
    print(f"lab all: n {LAB_N}, slope {LAB_ALL[0]:.4f}, mean diff {LAB_ALL[1]:.3f}, range {LAB_ALL[2]} {LAB_ALL[3]}; "
          f"max reading {LAB_MAXREAD}")
    print(f"crash: mu {CR_MU:.3f} J {CR_J:.3f} Fmax {CR_FMAX:.3f} dvA {CR_DVA:.3f} dvB {CR_DVB:.3f}")


# ------------------------------------------------------------------------------------------------ drawing helpers
def spring_scale(c, p, q, w=0.12, dial=True):
    """A spring scale (a luggage scale) that lies along the line from p (its ring) to q (its hook): a ring, a body
    with a round dial and a pointer, and a hook that curls round a point 0.03 past q. Gives back the middle of the
    curl of the hook. Draw it at least 0.3 long."""
    from phb.figlib import style
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]])
    r = 0.035                                            # the ring
    c.circle(tuple(p + r * u), r, color="ink", width=style.CTRL)
    b0, b1 = p + (2 * r + 0.02) * u, q - 0.05 * u        # the body
    c.path([tuple(p + 2 * r * u), tuple(b0)], color="ink", width=style.CTRL)
    pts = [b0 + w / 2 * n, b1 + w / 2 * n, b1 - w / 2 * n, b0 - w / 2 * n]
    c.path([tuple(x) for x in pts], color="ink", width=style.VECTOR, closed=True, fill="muted!25")
    if dial:
        m = (b0 + b1) / 2
        c.circle(tuple(m), 0.38 * w, color="ink", width=style.CTRL, fill="white")
        c.path([tuple(m), tuple(m + 0.3 * w * (0.6 * u + 0.8 * n))], color="accent", width=style.CTRL)
    c.path([tuple(b1), tuple(q)], color="ink", width=style.CTRL)   # the hook: a short stem and a curl
    hc = q + 0.03 * u
    t = np.radians(np.linspace(0, 300, 30))
    c.path([tuple(hc - 0.03 * (math.cos(x) * u + math.sin(x) * n)) for x in t], color="ink", width=style.CTRL)
    return hc


def shoe(c, heel, toe, h=0.09, fill="muted!30"):
    """A shoe seen from the side, with the sole on the line from the heel to the toe (the toe on the right)."""
    from phb.figlib import style
    heel, toe = np.asarray(heel, float), np.asarray(toe, float)
    u = (toe - heel) / np.hypot(*(toe - heel))
    n = np.array([-u[1], u[0]])
    L = float(np.hypot(*(toe - heel)))
    pts = [heel, toe, toe + 0.6 * h * n - 0.05 * L * u, heel + 0.55 * L * u + 0.9 * h * n, heel + 0.3 * L * u + 2.2 * h * n,
           heel + 0.02 * L * u + 2.2 * h * n, heel + 0.8 * h * n]
    c.path(pts, color="ink", width=style.VECTOR, closed=True, fill=fill)


def rocket(c, tail, L=1.0, r=0.12, fill="muted!30"):
    """A rocket that points to the right, with its tail (the nozzle) at `tail`. Gives back the tip of its nose."""
    from phb.figlib import style
    x, y = tail
    nose = 0.28 * L
    body = [(x + 0.06, y - r), (x + L - nose, y - r), (x + L, y), (x + L - nose, y + r), (x + 0.06, y + r)]
    c.path(body, color="ink", width=style.VECTOR, closed=True, fill=fill)
    c.path([(x + 0.06, y - 0.6 * r), (x - 0.06, y - 0.8 * r), (x - 0.06, y + 0.8 * r), (x + 0.06, y + 0.6 * r)],
           color="ink", width=style.VECTOR, closed=True, fill="white")
    for s in (1, -1):                                   # two fins
        c.path([(x + 0.1, y + s * r), (x + 0.02, y + s * 2.0 * r), (x + 0.3, y + s * r)], color="ink",
               width=style.VECTOR, closed=True, fill=fill)
    return np.array([x + L, y])


def gas_cloud(c, p, L=0.8, r=0.13):
    """Puffs of gas that leave a nozzle at p and spread to the left over the length L."""
    from phb.figlib import style
    x, y = p
    for dx, dy, rr in [(0.12, 0.0, 0.55), (0.3, 0.07, 0.75), (0.32, -0.08, 0.7), (0.55, 0.02, 0.95), (0.6, -0.15, 0.8),
                       (0.62, 0.17, 0.8), (0.85, 0.08, 0.9), (0.88, -0.1, 0.9)]:
        c.circle((x - dx * L, y + dy), rr * r, color="muted", width=style.CTRL, fill="muted!12")
