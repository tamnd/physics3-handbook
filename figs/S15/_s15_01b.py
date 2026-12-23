"""S15, Chapter 1, sections 4 to 7 (part W2): the numbers and the drawing helpers shared by the figures s15-01-... of
sec:fan-pulling-at-an-angle, sec:fan-launch-angle, sec:fan-tilt-lab and sec:fan-misconceptions. Run this file to print
every number that the text gives; the asserts check the numbers as the text prints them. g is \\const{g}, 9.81 m/s^2.
All bodies, pulls and throws are made-up cases. The lab readings are SIMULATED.

SLEDGE (ex:fan-sledge, fig:fan-sledge-fbd, fig:fan-sledge-net): a sledge of 25 kg (with its load) slides on level
snow with mu_k = 0.10, pulled by a rope with a pull of 120 N at the angle theta above the snow. F_g = 245.25 N. The
rope lifts with F sin theta, so F_N = F_g - F sin theta, the friction is mu_k F_N, and the net forward force is
F cos theta - mu_k (F_g - F sin theta). At 0, 15, 30 and 45 degrees: 95.475, 94.492, 85.398 and 68.813 N. The finer
table at 0, 2, 4, ..., 12 degrees has its largest value at 6 degrees, 96.072 N; the best angle is atan(0.10) =
5.711 degrees, with 96.074 N, 0.599 N more than at 0 degrees. At 30 degrees: F_x = 103.92 N, F_y = 60.00 N,
F_N = 185.25 N, friction 18.525 N.

KICK (ex:fan-kick, fig:fan-ex-kick): a ball kicked from level ground at 20 m/s and 30 degrees, no air:
v_0x = 17.321 m/s, v_0y = 10.000 m/s, t = 2 v_0y / g = 2.0387 s, H = v_0y^2 / (2 g) = 5.0968 m,
R = v_0x t = 35.312 m = v_0^2 sin 60 / g. At 60 degrees: t = 3.5312 s, H = 15.291 m, R = 35.312 m, H three times
as large. PATHS (fig:fan-paths): 15, 30, 45, 60 and 75 degrees at 20 m/s: ranges 20.387, 35.312, 40.775, 35.312 and
20.387 m.

GALILEO (fig:fan-galileo): the table of data/S15/galileo-1638-range-table against 10000 sin 2 theta, rounded: 28 of
the 45 rows are the same, and the largest difference is 3, at 68 (and 22) degrees, 0.04 percent. The largest
difference as a fraction is 0.12 percent, at 87 (and 3) degrees: 1044 against 1045.28.

SHOT (sec:fan-launch-angle, real throws): a shot leaves the hand 2.0 m above level ground at 14 m/s, no air. The
range x where y = 0: at 35, 40, 42, 45 and 50 degrees, 21.29, 21.83, 21.89, 21.81 and 21.23 m. The best angle, from
a scan in steps of 0.1 degree, is 42.4 degrees.

DRAG (fig:fan-drag): a SKETCH of the shape only: the path of a light ball at 20 m/s and 45 degrees with the drag
b v^2 for a terminal speed of 20 m/s, step by step, against the path with no air (range 40.775 m). The text gives no
number from it.

LAB (lab:fan-tilt, fig:fan-lab-plot, SIMULATED): a board whose lower end rests on the floor, with a mark L = 1.000 m
from that end; a stack of books under the mark raises it to the height h. A phone lies on the board, screen up, with
its long side along the board, and reads "Acceleration with g" in phyphox. The true heights 0 (the board flat on the
floor), 0.080, 0.157, 0.236, 0.312 and 0.391 m; each height is measured with a normal scatter of 1 mm and rounded to
1 mm. The reading along the board is g h / L plus an offset of 0.03 m/s^2 plus a normal scatter of 0.04 m/s^2; the
reading across the board is g sqrt(1 - (h/L)^2) plus a normal scatter of 0.04 m/s^2; both are rounded to 0.01 m/s^2.
numpy default_rng(1505). The readings are LAB_H, LAB_ALONG and LAB_ACROSS below. Each reading gets an error bar of
0.05 m/s^2. The least squares line of the reading along the board against h/L (unweighted) gives the slope g and the
intercept; the steepest and the least steep lines that pass through all the error bars give the range of g.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style
from phb.figlib import physics as ph

G = 9.81


def cosd(t):
    return math.cos(math.radians(t))


def sind(t):
    return math.sin(math.radians(t))


def unit(t):
    """The unit vector at t degrees from the x axis."""
    return np.array([cosd(t), sind(t)])


# ------------------------------------------------------------------------------------------------ SLEDGE
SL_M, SL_MU, SL_F = 25.0, 0.10, 120.0
SL_FG = SL_M * G
SL_ANGLES = (0, 15, 30, 45)
SL_FINE = tuple(range(0, 13, 2))


def sledge(t, F=SL_F):
    """The pull of F at t degrees on the sledge: the forward and the upward components, the normal force, the
    friction and the net forward force, in newtons."""
    fx, fy = F * cosd(t), F * sind(t)
    fn = SL_FG - fy
    ff = SL_MU * fn
    return fx, fy, fn, ff, fx - ff


SL_NET = [sledge(t)[4] for t in SL_ANGLES]
SL_NET_FINE = [sledge(t)[4] for t in SL_FINE]
SL_BEST = math.degrees(math.atan(SL_MU))
SL_NET_BEST = sledge(SL_BEST)[4]
assert abs(SL_FG - 245.25) < 1e-9
assert [f"{x:.1f}" for x in SL_NET] == ["95.5", "94.5", "85.4", "68.8"]
assert max(SL_NET_FINE) == sledge(6)[4] and f"{sledge(6)[4]:.1f}" == "96.1"
assert f"{SL_BEST:.2f}" == "5.71" and f"{SL_NET_BEST:.1f}" == "96.1"
assert f"{SL_NET_BEST - SL_NET[0]:.1f}" == "0.6"
assert all(sledge(t)[2] > 0 for t in range(0, 90))          # the sledge stays on the snow

# ------------------------------------------------------------------------------------------------ KICK and PATHS
KICK_V0, KICK_T = 20.0, 30.0
PATH_ANGLES = (15, 30, 45, 60, 75)


def launch(v0, t):
    """A launch from level ground at v0 and t degrees, no air: v_0x, v_0y, the time of flight, the greatest height
    and the range."""
    vx, vy = v0 * cosd(t), v0 * sind(t)
    tf = 2 * vy / G
    return vx, vy, tf, vy * vy / (2 * G), vx * tf


def path(v0, t, n=161):
    """The points (x, y) of the path of a launch from the origin on level ground, no air."""
    return ph.projectile(v0, t, 0.0, g=G, n=n)


KICK = launch(KICK_V0, KICK_T)
KICK60 = launch(KICK_V0, 60.0)
assert [f"{x:.2f}" for x in KICK] == ["17.32", "10.00", "2.04", "5.10", "35.31"]
assert abs(KICK[4] - KICK_V0 ** 2 * sind(2 * KICK_T) / G) < 1e-9 and abs(KICK60[4] - KICK[4]) < 1e-9
assert f"{KICK60[2]:.2f}" == "3.53" and f"{KICK60[3]:.1f}" == "15.3" and abs(KICK60[3] / KICK[3] - 3) < 1e-9
assert [f"{launch(KICK_V0, t)[4]:.1f}" for t in PATH_ANGLES] == ["20.4", "35.3", "40.8", "35.3", "20.4"]

# ------------------------------------------------------------------------------------------------ GALILEO
_HERE = os.path.dirname(os.path.abspath(__file__))
GAL_CSV = os.path.join(_HERE, "..", "..", "data", "S15", "galileo-1638-range-table", "extract", "range_table.csv")


def galileo():
    """The rows of Galileo's table: (angle, other angle, amplitude), from 45 to 89 degrees."""
    with open(GAL_CSV, newline="", encoding="utf-8") as fh:
        return [(int(r["elevation_deg"]), int(r["other_elevation_deg"]), int(r["amplitude"]))
                for r in csv.DictReader(fh)]


GAL = galileo()
GAL_DIFF = [a - round(10000 * sind(2 * t)) for t, _, a in GAL]
assert len(GAL) == 45 and GAL_DIFF.count(0) == 28 and max(abs(d) for d in GAL_DIFF) == 3
assert GAL[GAL_DIFF.index(-3)][0] == 68
GAL_REL = max(abs(a - 10000 * sind(2 * t)) / (10000 * sind(2 * t)) for t, _, a in GAL)
assert f"{100 * GAL_REL:.2f}" == "0.12"

# ------------------------------------------------------------------------------------------------ SHOT
SHOT_V0, SHOT_H = 14.0, 2.0


def shot_range(v0, h, t):
    """The range of a launch from the height h above level ground, no air: x where y comes back to 0."""
    vx, vy = v0 * cosd(t), v0 * sind(t)
    return vx * (vy + math.sqrt(vy * vy + 2 * G * h)) / G


SHOT_ANGLES = (35, 40, 42, 45, 50)
SHOT_R = [shot_range(SHOT_V0, SHOT_H, t) for t in SHOT_ANGLES]
SHOT_BEST = max(range(300, 600), key=lambda k: shot_range(SHOT_V0, SHOT_H, k / 10)) / 10
assert [f"{r:.1f}" for r in SHOT_R] == ["21.3", "21.8", "21.9", "21.8", "21.2"]
assert SHOT_BEST == 42.4

# ------------------------------------------------------------------------------------------------ DRAG (a sketch)
DRAG_V0, DRAG_T, DRAG_VT = 20.0, 45.0, 20.0


def drag_path(v0=DRAG_V0, t=DRAG_T, vt=DRAG_VT, dt=0.001):
    """The path with the drag b v^2 (b/m = g / vt^2) against the velocity, step by step, to the ground."""
    k = G / vt ** 2
    x, y, vx, vy = 0.0, 0.0, v0 * cosd(t), v0 * sind(t)
    pts = [(x, y)]
    while True:
        v = math.hypot(vx, vy)
        ax, ay = -k * v * vx, -G - k * v * vy
        vx1, vy1 = vx + ax * dt, vy + ay * dt
        x1, y1 = x + 0.5 * (vx + vx1) * dt, y + 0.5 * (vy + vy1) * dt
        if y1 < 0:
            f = y / (y - y1)
            pts.append((x + f * (x1 - x), 0.0))
            return np.array(pts)
        x, y, vx, vy = x1, y1, vx1, vy1
        pts.append((x, y))


DRAG_PATH = drag_path()
assert DRAG_PATH[-1][0] < 0.7 * launch(DRAG_V0, DRAG_T)[4]

# ------------------------------------------------------------------------------------------------ LAB (SIMULATED)
LAB_SEED = 1505
LAB_L = 1.000
LAB_H_TRUE = (0.0, 0.080, 0.157, 0.236, 0.312, 0.391)
LAB_OFFSET, LAB_SCATTER, LAB_H_SCATTER = 0.03, 0.04, 0.001
LAB_ERR = 0.05


def _simulate():
    rng = np.random.default_rng(LAB_SEED)
    hm = [0.0] + [round(h + rng.normal(0, LAB_H_SCATTER), 3) for h in LAB_H_TRUE[1:]]
    al = [round(G * h / LAB_L + LAB_OFFSET + rng.normal(0, LAB_SCATTER), 2) for h in LAB_H_TRUE]
    ac = [round(G * math.sqrt(1 - (h / LAB_L) ** 2) + rng.normal(0, LAB_SCATTER), 2) for h in LAB_H_TRUE]
    return hm, al, ac


LAB_H, LAB_ALONG, LAB_ACROSS = _simulate()
LAB_X = [h / LAB_L for h in LAB_H]
LAB_FIT = ph.linear_fit(LAB_X, LAB_ALONG)
LAB_PYTH = [math.hypot(a, b) for a, b in zip(LAB_ALONG, LAB_ACROSS, strict=True)]
LAB_ANGLE = [math.degrees(math.asin(x)) for x in LAB_X]


def _steep_lines(xs, ys, e, lo=8.0, hi=12.0, step=0.0005):
    """The least steep and the steepest lines y = s x + c that pass through all the error bars y +- e: for each
    slope s on a grid, a line fits when the largest y - e - s x is at most the smallest y + e - s x. Gives back
    ((s_min, c), (s_max, c)), each with the intercept in the middle of its allowed range."""
    ok = []
    for k in range(int(round((hi - lo) / step)) + 1):
        s = lo + k * step
        a = max(y - e - s * x for x, y in zip(xs, ys, strict=True))
        b = min(y + e - s * x for x, y in zip(xs, ys, strict=True))
        if a <= b:
            ok.append((s, (a + b) / 2))
    return ok[0], ok[-1]


LAB_LOW, LAB_HIGH = _steep_lines(LAB_X, LAB_ALONG, LAB_ERR)

if __name__ == "__main__":
    print(f"sledge: F_g {SL_FG:.3f} N")
    for t in SL_ANGLES:
        fx, fy, fn, ff, net = sledge(t)
        print(f"  {t:2d} deg: F_x {fx:.3f} N, F_y {fy:.3f} N, F_N {fn:.3f} N, friction {ff:.3f} N, net {net:.3f} N, "
              f"a {net / SL_M:.3f} m/s^2")
    print("  finer:", ", ".join(f"{t} deg {n:.3f}" for t, n in zip(SL_FINE, SL_NET_FINE, strict=True)))
    print(f"  best atan(mu_k) {SL_BEST:.3f} deg, net {SL_NET_BEST:.3f} N, gain on 0 deg {SL_NET_BEST - SL_NET[0]:.3f} N")
    for t in (KICK_T, 60.0, 45.0):
        vx, vy, tf, H, R = launch(KICK_V0, t)
        print(f"kick {t:.0f} deg: v_0x {vx:.4f}, v_0y {vy:.4f} m/s, t {tf:.4f} s, H {H:.4f} m, R {R:.4f} m, "
              f"v0^2 sin2t/g {KICK_V0 ** 2 * sind(2 * t) / G:.4f} m")
    print("paths:", ", ".join(f"{t} deg {launch(KICK_V0, t)[4]:.3f} m" for t in PATH_ANGLES))
    print(f"galileo: {GAL_DIFF.count(0)} of {len(GAL)} the same, largest {max(GAL_DIFF, key=abs)} at "
          f"{GAL[GAL_DIFF.index(max(GAL_DIFF, key=abs))][0]} deg, largest fraction {100 * GAL_REL:.3f} %")
    print("  differences:", {t: d for (t, _, _), d in zip(GAL, GAL_DIFF, strict=True) if d})
    print("shot:", ", ".join(f"{t} deg {r:.3f} m" for t, r in zip(SHOT_ANGLES, SHOT_R, strict=True)),
          f"best {SHOT_BEST} deg")
    print(f"drag sketch: range {DRAG_PATH[-1][0]:.2f} m against {launch(DRAG_V0, DRAG_T)[4]:.2f} m, "
          f"top {DRAG_PATH[:, 1].max():.2f} m")
    print("lab (SIMULATED):")
    for h, x, t, a, b, p in zip(LAB_H, LAB_X, LAB_ANGLE, LAB_ALONG, LAB_ACROSS, LAB_PYTH, strict=True):
        print(f"  h {h:.3f} m, h/L {x:.3f}, angle {t:.2f} deg, along {a:.2f}, across {b:.2f}, "
              f"sqrt(sum of squares) {p:.3f} m/s^2; along/(h/L) {a / x if x else float('nan'):.3f}")
    print(f"  fit: slope {LAB_FIT.slope:.4f} +- {LAB_FIT.slope_err:.4f}, intercept {LAB_FIT.intercept:.4f} "
          f"+- {LAB_FIT.intercept_err:.4f}")
    print(f"  least steep {LAB_LOW[0]:.4f} (c {LAB_LOW[1]:.4f}), steepest {LAB_HIGH[0]:.4f} (c {LAB_HIGH[1]:.4f}), "
          f"half range {(LAB_HIGH[0] - LAB_LOW[0]) / 2:.4f}")
    print(f"  mean of sqrt(sum of squares) {np.mean(LAB_PYTH):.4f}, from {min(LAB_PYTH):.3f} to {max(LAB_PYTH):.3f}")
