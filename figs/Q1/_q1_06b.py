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
EDGES = (45.0, 135.0)           # degrees: the far edge below 45, the sides to 135, the near edge above


def disc_shares(a: float = R_D + R_M) -> tuple[float, float, float]:
    """The shares of the hits of a hard disc that leave by the far edge, the sides and the near edge: the share
    turned by more than theta is cos(theta/2), from b = a cos(theta/2) with b spread evenly."""
    far = 1 - math.cos(math.radians(EDGES[0] / 2))
    side = math.cos(math.radians(EDGES[0] / 2)) - math.cos(math.radians(EDGES[1] / 2))
    return far, side, 1 - far - side


def square_shares(s: float = S, r: float = R_M) -> tuple[float, float, float]:
    """A square face on: the face sends its hits straight back; the two corners, rounded by r, act as discs of
    radius r."""
    f, sd, n = disc_shares(r)
    tot = s / 2 + r
    return f * r / tot, sd * r / tot, (s / 2 + n * r) / tot


def diamond_shares(s: float = S, r: float = R_M) -> tuple[float, float, float]:
    """A square corner on: the faces at 45 degrees send their hits off at 90 degrees. The front corner, rounded by
    r, sends hits with b < r sin 22.5 degrees back past 135 degrees; the side corner sends hits with
    b > h + r sin 67.5 degrees forward of 45 degrees (h the half diagonal)."""
    h = s / math.sqrt(2)
    back = r * math.sin(math.radians(22.5))
    far = r * (1 - math.sin(math.radians(67.5)))
    tot = h + r
    return far / tot, (tot - far - back) / tot, back / tot


def hit_share(width: float) -> float:
    """eq:rth-marble-hits: the share of evenly spread lines that hit a shape of this width across them."""
    return (width + 2 * R_M) / W


# The simulated sample record of lab:rth-hidden-shape (seed 1913): 200 rolls, 46 hits
RECORD = {"rolls": 200, "hits": 46, "far": 1, "sides": 27, "near": 18}


def simulate(seed: int = 1913, x0: float = 27.0) -> dict:
    """The sample record: 20 start points drawn evenly in each of the 10 strips of 5 cm, a disc of radius 5 cm with
    its centre at x0, marbles of radius 0.8 cm that bounce as from a mirror."""
    import random
    rng = random.Random(seed)
    a = R_D + R_M
    out = {"rolls": 200, "hits": 0, "far": 0, "sides": 0, "near": 0}
    for k in range(10):
        for _ in range(20):
            b = 5 * k + 5 * rng.random() - x0
            if abs(b) < a:
                out["hits"] += 1
                th = math.degrees(math.pi - 2 * math.asin(abs(b) / a))
                out["far" if th < EDGES[0] else "sides" if th <= EDGES[1] else "near"] += 1
    return out


assert simulate() == RECORD
assert [f"{x:.3f}" for x in disc_shares()] == ["0.076", "0.541", "0.383"]
assert [f"{x:.3f}" for x in square_shares()] == ["0.010", "0.075", "0.915"]
assert [f"{x:.3f}" for x in diamond_shares()] == ["0.008", "0.953", "0.039"]
assert f"{hit_share(2 * R_D):.3f}" == "0.232" and f"{hit_share(S * math.sqrt(2)):.3f}" == "0.315"
