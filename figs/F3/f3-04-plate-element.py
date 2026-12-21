"""F3, Chapter 4, fig:mul-plate-element. A plate over a region D, cut into small rectangles dx by dy.

The region D is a smooth blob in the first quadrant, r(t) = 1.35 (1 + 0.10 cos 3t + 0.07 sin 2t) about (2.4, 1.75);
its outline is a closed curve that every grid line crosses at most twice (asserted). The plate is shaded in vertical
bands, darker to the right, where its mass per area sigma(x, y) = sigma_0 (1 + x/a) of the text is larger. A faint grid
of rectangles of 0.3 by 0.3 covers D; the one at the point (x, y) is the area element dA = dx dy (accent), with dashed
guide lines to x and y on the axes.
"""

import math

import numpy as np

from phb.figlib import FILL, figure, style, tint

CX, CY, R0 = 2.4, 1.75, 1.35
STEP = 0.3                                  # the side of a rectangle of the grid
CELL = (2.4, 2.1)                           # the lower left corner (x, y) of the element


def outline(n: int = 400) -> np.ndarray:
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    r = R0 * (1 + 0.10 * np.cos(3 * t) + 0.07 * np.sin(2 * t))
    return np.stack([CX + r * np.cos(t), CY + r * np.sin(t)], axis=1)


BLOB = outline()


def clip(poly: np.ndarray, k: int, v: float, keep_above: bool) -> np.ndarray:
    """The part of a polygon with coordinate k above (or below) v: one step of Sutherland-Hodgman."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        pin, qin = (p[k] >= v) == keep_above, (q[k] >= v) == keep_above
        if pin:
            out.append(p)
        if pin != qin:
            out.append(p + (v - p[k]) / (q[k] - p[k]) * (q - p))
    return np.array(out)


def chords(k: int, v: float) -> list[tuple[float, float]]:
    """The pieces of the line (coordinate k = v) inside the region: the crossings of the outline, in pairs."""
    xs = []
    for i in range(len(BLOB)):
        p, q = BLOB[i], BLOB[(i + 1) % len(BLOB)]
        if (p[k] - v) * (q[k] - v) < 0:
            xs.append(p[1 - k] + (v - p[k]) / (q[k] - p[k]) * (q[1 - k] - p[1 - k]))
    xs.sort()
    return list(zip(xs[::2], xs[1::2], strict=True))


X0, X1 = BLOB[:, 0].min(), BLOB[:, 0].max()
Y0, Y1 = BLOB[:, 1].min(), BLOB[:, 1].max()
GX = np.arange(math.ceil(X0 / STEP) * STEP, X1, STEP)
GY = np.arange(math.ceil(Y0 / STEP) * STEP, Y1, STEP)
assert X0 > 0.5 and Y0 > 0.2                # D lies in the first quadrant, clear of the axes
assert all(len(chords(0, x)) == 1 for x in GX) and all(len(chords(1, y)) == 1 for y in GY)
cx, cy = CELL
assert min(abs(GX - cx)) < 1e-9 and min(abs(GY - cy)) < 1e-9      # the element is a rectangle of the grid
assert all(lo < cx and cx + STEP < hi for lo, hi in chords(1, cy) + chords(1, cy + STEP))

ALT = ("Axes x and y. In the first quadrant, a plate over a region D with a smooth, irregular outline, shaded in grey "
       "that gets darker from left to right, where the mass per area sigma is larger. A faint grid of small "
       "rectangles covers the plate. One rectangle, at the point x, y, is highlighted, with its sides marked d x and "
       "d y; dashed lines run from it down to x on the x axis and across to y on the y axis. A note points to it: d A "
       "= d x d y, mass sigma d A.")


@figure("f3-04-plate-element", size=(4.4, 2.9), alt=ALT)
def plate_element(c):
    c.axes(0, 4.6, 0, 3.4, xticks=(), yticks=(), zero="")
    bands = np.linspace(X0, X1, 15)
    for x0, x1 in zip(bands[:-1], bands[1:], strict=True):
        piece = clip(clip(BLOB, 0, x0, True), 0, x1, False)
        k = 0.93 - 0.33 * ((x0 + x1) / 2 - X0) / (X1 - X0)
        c.path(piece, color=None, closed=True, fill=tint("ink", k), layer=FILL)
    for x in GX:
        for lo, hi in chords(0, x):
            c.segment((x, lo), (x, hi), color="white", width=style.CONSTR)
    for y in GY:
        for lo, hi in chords(1, y):
            c.segment((lo, y), (hi, y), color="white", width=style.CONSTR)
    c.polygon(BLOB, color="ink", width=style.VECTOR)
    c.label((CX - 0.75, CY - 0.55), "D", gap=0, pos="center")
    c.helper((cx, cy), (cx, 0))
    c.helper((cx, cy), (0, cy))
    c.label((cx, 0), "x", pos="below", gap=3)
    c.label((0, cy), "y", pos="left", gap=3)
    c.polygon([(cx, cy), (cx + STEP, cy), (cx + STEP, cy + STEP), (cx, cy + STEP)], fill=tint("accent", 0.45),
              color="accent", width=style.VECTOR)
    c.label((cx + STEP / 2, cy + STEP), "\\mathrm{d}x", pos="above", color="accent", gap=2, halo=True)
    c.label((cx + STEP, cy + STEP / 2), "\\mathrm{d}y", pos="right", color="accent", gap=2, halo=True)
    tip = np.array([4.05, 3.35])
    c.path([tip + (0, -0.08), (cx + STEP + 0.04, cy + STEP + 0.04)], color="accent", width=style.CTRL, arrow="->")
    c.text(tip, "$\\mathrm{d}A = \\mathrm{d}x\\,\\mathrm{d}y$, mass $\\sigma\\,\\mathrm{d}A$", pos="above",
           color="accent")
