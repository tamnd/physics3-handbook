"""Q1, Chapter 6, Sections 5 to 9: the data and the shared numbers of the figures of part 2.

The tables come from the extracts of the data sets of the chapter in data/Q1/ (geiger-marsden1913, charge-radii,
ame2020). The marble model is the one of lab:rth-hidden-shape.
"""

from __future__ import annotations

import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "Q1")


def rows(name: str, file: str) -> list[dict]:
    """The rows of data/Q1/<name>/extract/<file>.csv as dictionaries of strings (comment lines start with #)."""
    with open(os.path.join(DATA, name, "extract", file + ".csv")) as f:
        lines = [ln for ln in f if not ln.startswith("#")]
    return list(csv.DictReader(lines))


def inv_sin4(phi: float) -> float:
    """1 / sin^4(phi/2) for the angle phi in degrees."""
    return 1 / math.sin(math.radians(phi) / 2) ** 4


def fit_origin(xs, ys) -> float:
    """The slope of the least-squares line through the origin."""
    return sum(x * y for x, y in zip(xs, ys, strict=True)) / sum(x * x for x in xs)


def fit_line(xs, ys) -> tuple[float, float]:
    """The intercept and the slope of the least-squares line."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sxx
    return my - b * mx, b


# The marble lab: board width W, marble radius R_M, disc radius R_D, square side S (cm)
W, R_M, R_D, S = 50.0, 0.8, 5.0, 10.0
EDGE_NAMES = ("far", "sides", "near")


def grown(kind: str, x0: float = W / 2, y0: float = W / 2) -> tuple[list, list]:
    """The hidden shape grown by the marble radius, which the centre of a marble cannot enter: circles (cx, cy, rad)
    and straight sides (p, q, outward normal). kind is "disc", "square" (face on) or "diamond" (corner on); the
    shape has its centre at (x0, y0) on the board, whose near edge is y = 0 and far edge y = W."""
    if kind == "disc":
        return [(x0, y0, R_D + R_M)], []
    if kind == "square":
        h = S / 2
        vs = [(x0 - h, y0 - h), (x0 + h, y0 - h), (x0 + h, y0 + h), (x0 - h, y0 + h)]
    else:
        d = S / math.sqrt(2)
        vs = [(x0, y0 - d), (x0 + d, y0), (x0, y0 + d), (x0 - d, y0)]
    sides = []
    for i in range(4):
        (ax, ay), (bx, by) = vs[i], vs[(i + 1) % 4]
        L = math.hypot(bx - ax, by - ay)
        nx, ny = (by - ay) / L, -(bx - ax) / L
        sides.append(((ax + R_M * nx, ay + R_M * ny), (bx + R_M * nx, by + R_M * ny), (nx, ny)))
    return [(x, y, R_M) for x, y in vs], sides


def roll(x: float, kind: str, x0: float = W / 2) -> tuple[str, float] | None:
    """A marble whose centre rolls up the line at x from the near edge: None if it misses, else the edge by which it
    leaves the board after one mirror bounce, and the angle (degrees) through which it turns. The shape is convex,
    so the marble cannot hit it twice."""
    circles, sides = grown(kind, x0)
    hit = None
    for cx, cy, r in circles:
        if abs(x - cx) < r:
            y = cy - math.sqrt(r * r - (x - cx) ** 2)
            if hit is None or y < hit[0]:
                hit = (y, (x - cx) / r, (y - cy) / r)
    for (ax, ay), (bx, by), (nx, ny) in sides:
        if ny < 0 and min(ax, bx) <= x <= max(ax, bx):
            y = ay + (by - ay) * (x - ax) / (bx - ax)
            if hit is None or y < hit[0]:
                hit = (y, nx, ny)
    if hit is None:
        return None
    y, nx, ny = hit
    vx, vy = -2 * ny * nx, 1 - 2 * ny * ny
    ts = [((0 - x) / vx if vx < 0 else (W - x) / vx, "sides")] if vx else []
    ts.append(((0 - y) / vy, "near") if vy < 0 else ((W - y) / vy, "far"))
    return min(ts)[1], math.degrees(math.acos(max(-1.0, min(1.0, vy))))


def switches(kind: str, n: int = 4000) -> list[tuple[float, str]]:
    """The intervals of start lines across the board as (end, edge), the edge of each found on a grid of n lines and
    its ends by bisection: the result is exact to rounding, not a Monte Carlo estimate."""
    def edge(x):
        r = roll(x, kind)
        return r[0] if r else None
    out, xs = [], [W * (k + 0.5) / n for k in range(n)]
    for x1, x2 in zip(xs, xs[1:]):
        e1 = edge(x1)
        if e1 != edge(x2):
            lo, hi = x1, x2
            for _ in range(60):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if edge(mid) == e1 else (lo, mid)
            out.append((lo, e1))
    out.append((W, edge(xs[-1])))
    return out


def shares(kind: str) -> tuple[float, float, float]:
    """tbl:rth-marble-shares: the shares of the hits of a shape in the middle of the board that leave by the far
    edge, the sides and the near edge, for start lines spread evenly across the board."""
    tot = dict.fromkeys(EDGE_NAMES, 0.0)
    x = 0.0
    for end, e in switches(kind):
        if e:
            tot[e] += end - x
        x = end
    s = sum(tot.values())
    return tot["far"] / s, tot["sides"] / s, tot["near"] / s


def disc_shares() -> tuple[float, float, float]:
    return shares("disc")


def square_shares() -> tuple[float, float, float]:
    return shares("square")


def diamond_shares() -> tuple[float, float, float]:
    return shares("diamond")


def disc_turns() -> tuple[float, float]:
    """The turns at which the hits of the disc in the middle change edge: below the first they leave by the far
    edge, above the second by the near edge."""
    sw = [end for end, e in switches("disc")]
    return roll(sw[1] + 1e-9, "disc")[1], roll(sw[2] + 1e-9, "disc")[1]


def hit_share(width: float) -> float:
    """eq:rth-marble-hits: the share of evenly spread lines that hit a shape of this width across them."""
    return (width + 2 * R_M) / W


# The simulated sample record of lab:rth-hidden-shape (seed 1913): 200 rolls, 46 hits
RECORD = {"rolls": 200, "hits": 46, "far": 0, "sides": 26, "near": 20}


def simulate(seed: int = 1913, x0: float = 27.0) -> dict:
    """The sample record: 20 start points drawn evenly in each of the 10 strips of 5 cm, a disc of radius 5 cm with
    its centre at x0, 2 cm right of the middle, and marbles of radius 0.8 cm that bounce as from a mirror. Each hit
    is sorted by the edge of the board by which it leaves."""
    import random
    rng = random.Random(seed)
    out = {"rolls": 200, "hits": 0, "far": 0, "sides": 0, "near": 0}
    for k in range(10):
        for _ in range(20):
            r = roll(5 * k + 5 * rng.random(), "disc", x0)
            if r:
                out["hits"] += 1
                out[r[0]] += 1
    return out


assert simulate() == RECORD
assert [f"{x:.3f}" for x in disc_shares()] == ["0.049", "0.537", "0.414"]
assert [f"{x:.3f}" for x in square_shares()] == ["0.006", "0.079", "0.916"]
assert [f"{x:.3f}" for x in diamond_shares()] == ["0.004", "0.949", "0.047"]
assert [f"{x:.1f}" for x in disc_turns()] == ["36.0", "131.1"]
assert f"{hit_share(2 * R_D):.3f}" == "0.232" and f"{hit_share(S * math.sqrt(2)):.3f}" == "0.315"
