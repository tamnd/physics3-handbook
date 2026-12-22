"""A1, Chapter 7, fig:str-granulation. Granulation, drawn, not an image. a, a patch of the photosphere 8000 by 4000 km
seen from above: bright cells of about 1000 km, the granules, with dark lanes between them. The cells are the regions
nearest to 36 points on a jittered grid (seed 7), drawn as polygons with a lane of 110 km between them, each with two
smaller rounded copies, brighter, towards its middle. b, a cut through the same
kind of cells: hot gas rises in the middle of each cell, spreads out at the surface, cools and sinks in the lanes.
Not to scale in depth. The sizes follow fraknoi2022, Section 15.1: granules 700 to 1000 km across, rising at 2 to
3 km/s.

The program checks that the mean size of the cells (the square root of the mean area) lies between 700 and 1300 km,
and that the lanes are a small part of the area.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

LX, LY, NX, NY = 8000.0, 4000.0, 9, 4         # the patch in km, and the grid of the seeds
LANE_W = 110.0                                # the width of a dark lane, km
rng = np.random.default_rng(7)
gx, gy = np.meshgrid((np.arange(NX) + 0.5) * LX / NX, (np.arange(NY) + 0.5) * LY / NY)
SEEDS = np.stack([gx.ravel(), gy.ravel()], axis=1) + rng.uniform(-260, 260, (NX * NY, 2))


def clip(poly, n, h):
    """The part of the polygon where n . x <= h (one step of Sutherland and Hodgman)."""
    out = []
    for k, p in enumerate(poly):
        q = poly[(k + 1) % len(poly)]
        sp, sq = n @ p - h, n @ q - h
        if sp <= 0:
            out.append(p)
        if sp * sq < 0:
            out.append(p + (q - p) * sp / (sp - sq))
    return out


def cell(i, w):
    """The cell of seed i (the points nearer to it than to any other seed), with each of its sides between two
    seeds moved in by w, the half width of a lane."""
    poly = [np.array(v, dtype=float) for v in ((0, 0), (LX, 0), (LX, LY), (0, LY))]
    for j, q in enumerate(SEEDS):
        if j != i:
            n = q - SEEDS[i]
            poly = clip(poly, n, (q @ q - SEEDS[i] @ SEEDS[i]) / 2 - w * np.hypot(*n))
    return poly


def area(poly):
    x, y = np.array(poly).T
    return 0.5 * abs(x @ np.roll(y, -1) - y @ np.roll(x, -1))


CELLS = [cell(i, LANE_W / 2) for i in range(len(SEEDS))]
FULL_CELLS = [cell(i, 0.0) for i in range(len(SEEDS))]
SHADES = (tint("ink", 0.3), tint("ink", 0.62), tint("ink", 0.78), tint("ink", 0.92))   # lane, rim, body, core

size = np.sqrt(LX * LY / len(SEEDS))          # 943 km
assert 700 < size < 1300, size
assert abs(sum(area(p) for p in FULL_CELLS) - LX * LY) < 1.0   # the cells fill the patch
assert all(len(p) >= 3 for p in CELLS)
assert 1 - sum(area(p) for p in CELLS) / (LX * LY) < 0.25       # the lanes are a small part of the area

ALT = ("Two drawings of granulation. a, a patch of the Sun's surface seen from above: a pattern like rice grains or "
       "the cells of a honeycomb, about 36 pale cells each about a thousand kilometres across, brightest in the "
       "middle, with narrow dark lanes between them. A bar marks 1000 km. b, a cut through the surface: under each "
       "cell a red arrow points up in the middle, grey arrows spread out sideways along the top, and dark arrows "
       "point down at the lanes between the cells.")


@figure("a1-07-granulation", size=(FULL, 1.75), panels=2, alt=ALT)
def granulation(a, b):
    a.view(-100, LX + 100, -650, LY + 100)
    a.polygon([(0, 0), (LX, 0), (LX, LY), (0, LY)], fill=SHADES[0], color=None)
    for seed, poly in zip(SEEDS, CELLS):
        a.polygon([tuple(v) for v in poly], fill=SHADES[1], color=None)
        for k, shade in ((0.72, SHADES[2]), (0.42, SHADES[3])):
            a.path([tuple(seed + k * (v - seed)) for v in poly], closed=True, smooth=True, fill=shade, color=None)
    a.polygon([(0, 0), (LX, 0), (LX, LY), (0, LY)], color="muted", width=style.CONSTR)
    a.segment((LX - 1200, -350), (LX - 200, -350), color="ink", width=style.CURVE)
    a.text((LX - 700, -350), "1000 km", pos="left", gap=40)
    a.caption = "seen from above"

    b.view(-100, LX + 100, -2300, 1500)
    lanes = [0, 1900, 3700, 5800, 8000]
    b.polygon([(0, 0), (LX, 0), (LX, -2000), (0, -2000)], fill=tint("ink", 0.92), color=None)
    b.path([(0, 0), (LX, 0)], color="ink", width=style.CURVE)
    for xl, xr in zip(lanes, lanes[1:]):
        xc = (xl + xr) / 2
        b.arrow((xc, -1700), (xc, -300), color="accent", width=style.CURVE)
        for xe in (xl, xr):
            s = 1 if xe > xc else -1
            if 0 < xe < LX:
                b.path([(xc + s * 120, -330), (xc + s * 0.5 * abs(xe - xc), -110), (xe - s * 170, -330)],
                       smooth=True, arrow="->", color="muted", width=style.VECTOR)
    for xe in lanes[1:-1]:
        b.arrow((xe, -350), (xe, -1700), color="ink", width=style.CURVE)
    b.text(((lanes[0] + lanes[1]) / 2, -1720), "hot gas rises", pos="below", gap=2, color="accent")
    b.text((lanes[2], 300), "cooler gas sinks", pos="above")
    b.segment((lanes[2], 280), (lanes[2], 40), color="ink", width=style.CTRL)
    g0, g1 = lanes[3] + 60, lanes[4] - 60
    b.segment((g0, 160), (g1, 160), color="accent", width=style.CTRL)
    for g in (g0, g1):
        b.segment((g, 60), (g, 260), color="accent", width=style.CTRL)
    b.text(((g0 + g1) / 2, 300), "one granule", pos="above", color="accent")
    b.caption = "in a cut"
