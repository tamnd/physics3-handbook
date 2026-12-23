"""E3, Chapter 4, fig:opi-lab-wall (lab:opi-two-lens-telescope). A SIMULATED view, not a photo: the brick wall seen
with both eyes, the bare view and the view through the telescope on top of each other.

The unit is one bare course (one brick and one mortar joint). The bricks are 3 units long, in running bond, the mortar
lines of the bare view at whole numbers of y. The telescope shows the wall around the point A turned through half a
circle and M = 3.94 times larger: a point w of the wall appears at C - M (w - A), C the centre of its circle. A lies
on a mortar line, so the mortar lines of the telescope fall at y = 2.00, 5.94 and 9.88: two telescope courses cover
7.88 bare courses (asserted). A small white plaque with the letter F lies on the wall near A: small and upright in
the bare view, large and upside down in the circle. The scale on the left counts the bare courses from y = 2.
"""

import numpy as np

from _e3_04 import W
from _e3_04b import circle_poly, clip_convex
from phb.figlib import figure, style

M = 3.94
WALL_X, WALL_Y = 16.0, 11            # the wall: x from 0 to WALL_X, courses 0 to WALL_Y - 1
BRICK, MORTAR = 3.0, 0.08            # the length of a brick with its joint; half the thickness of a joint
C = np.array([10.6, 5.94])           # the centre of the circle of the telescope
R = 4.4                              # its radius
A = np.array([3.0, 6.0])             # the point of the wall at the centre of the telescope view
PLAQUE = (3.1, 6.15, 3.7, 6.75)      # the plaque, wall units
# the letter F in the unit square of the plaque
F_RECTS = [(0.22, 0.12, 0.38, 0.88), (0.22, 0.72, 0.80, 0.88), (0.22, 0.44, 0.66, 0.58)]
BRICK_FILL = "accent!30"

LINES = sorted(float(C[1] - M * (y - A[1])) for y in (A[1] - 1, A[1], A[1] + 1))
assert [round(y, 2) for y in LINES] == [2.0, 5.94, 9.88] and round(LINES[2] - LINES[0], 2) == 7.88
assert round(7.88 / 2, 2) == 3.94


def to_scope(p):
    return C - M * (np.asarray(p, float) - A)


def bricks(x0, x1, k0, k1):
    """The bricks of the courses k0 to k1 - 1, as rectangles (x0, y0, x1, y1) in wall units, cut at x0 and x1."""
    out = []
    for k in range(k0, k1):
        start = -BRICK / 2 * (k % 2)
        for i in range(int((x0 - start) // BRICK) - 1, int((x1 - start) // BRICK) + 2):
            a, b = start + i * BRICK + MORTAR, start + (i + 1) * BRICK - MORTAR
            a, b = max(a, x0), min(b, x1)
            if b > a:
                out.append((a, k + MORTAR, b, k + 1 - MORTAR))
    return out


def rect(r):
    x0, y0, x1, y1 = r
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def plaque(c, f, clip=None, width=style.CTRL):
    """The plaque and its letter F, mapped by f from wall units, cut by the polygon clip."""
    x0, y0, x1, y1 = PLAQUE
    shapes = [(rect(PLAQUE), "white")]
    for a, b, p, q in F_RECTS:
        shapes.append((rect((x0 + a * (x1 - x0), y0 + b * (y1 - y0), x0 + p * (x1 - x0), y0 + q * (y1 - y0))), "ink"))
    for k, (pts, fill) in enumerate(shapes):
        pts = [tuple(f(p)) for p in pts]
        if clip is not None:
            pts = clip_convex(pts, clip)
        c.path(pts, color="ink" if k == 0 else None, width=width, closed=True, fill=fill)


ALT = ("A simulated view of a brick wall, not a photo. Small bricks fill the picture. A circle on the right shows the "
       "view through the telescope on top of it: there the bricks are about four times taller, and a small white "
       "plaque with the letter F, which the bare eye sees upright to the left of the circle, appears large and "
       "upside down. Dashed lines carry two mortar lines of the circle out to a scale on the left, which counts "
       "the bare courses: two courses of the telescope cover 7.9 bare courses.")


@figure("e3-04-lab-wall", size=(W(0.8), 2.65), alt=ALT)
def lab_wall(c):
    # the bare view
    for r in bricks(0.0, WALL_X, 0, WALL_Y):
        c.path(rect(r), color=None, closed=True, fill=BRICK_FILL, layer=1)
    plaque(c, lambda p: p)
    # the circle of the telescope: a white disc over the bare view, the bricks turned and enlarged, cut by the circle
    disc = circle_poly(C, R, 240)
    c.path(disc, color=None, closed=True, fill="white", layer=2)
    for r in bricks(A[0] - R / M - BRICK, A[0] + R / M + BRICK, int(A[1] - R / M) - 1, int(A[1] + R / M) + 2):
        pts = clip_convex([tuple(to_scope(p)) for p in rect(r)], disc)
        if len(pts) >= 3:
            c.path(pts, color=None, closed=True, fill=BRICK_FILL, layer=2)
    plaque(c, to_scope, clip=disc, width=style.VECTOR)
    c.circle(C, R, color="ink", width=style.VECTOR, layer=3)
    # two mortar lines of the telescope carried to the scale
    for y in (LINES[0], LINES[2]):
        dx = float(np.sqrt(R ** 2 - (y - C[1]) ** 2))
        c.segment((0.0, y), (C[0] - dx, y), color="accent", width=style.CTRL, dash="dashed", layer=3)
    # the scale: the bare mortar lines from y = 2, the courses counted 1 to 8
    for k in range(9):
        c.segment((-0.45, 2.0 + k), (0.0, 2.0 + k), color="ink", width=style.CTRL)
    c.segment((-0.45, 2.0), (-0.45, 10.0), color="ink", width=style.CTRL)
    for k in range(1, 9):
        c.label((-0.45, 1.5 + k), str(k), pos="left", gap=2.5)
    c.arrow((-1.35, LINES[0]), (-1.35, LINES[2]), color="accent", width=style.CTRL, both=True)
    c.label((-1.35, (LINES[0] + LINES[2]) / 2), "7.9", pos="left")
    c.text((WALL_X, -0.1), "simulated view", pos="below left")
