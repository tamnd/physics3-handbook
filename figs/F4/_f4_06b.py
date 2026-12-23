"""F4, Chapter 6: the shared tools of the figures of steady states and conditions (sections 03 and 04).

- the plate of @eq:pde-plate: a large plate with its lower edge (y = 0) at T0 = 20 C except a heater of half-width
  A = 1 cm on |x| < A at T1 = 60 C. At (x, y) the heater subtends the angle phi = atan2(y, x - A) - atan2(y, x + A),
  and the steady temperature is T = T0 + (T1 - T0) phi/pi. It obeys Laplace's equation, being 40/pi times the
  imaginary part of ln((z - A)/(z + A)) plus a constant;
- plate_t(x, y): that temperature in C, for arrays too;
- the isotherm T = T0 + (T1 - T0) s is the arc of the circle through (-A, 0) and (A, 0) with its centre at
  (0, A cot(pi s)) and the radius A/sin(pi s), above the edge; the region where T >= that level is that disc cut
  by y >= 0;
- clip(poly, box): a convex clip (Sutherland-Hodgman) of a polygon by the box (x0, x1, y0, y1);
- shade_plate(c, box, levels, tints): the grey bands of the plate (darker where hotter) and the isotherms in ink,
  each band computed as the exact region above its level, clipped to the box.
"""

from __future__ import annotations

import math

import numpy as np
from phb.figlib import style

A, T0, T1 = 1.0, 20.0, 60.0


def plate_t(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    return T0 + (T1 - T0) * (np.arctan2(y, x - A) - np.arctan2(y, x + A)) / math.pi


# a check of Laplace's equation by the five-point rule with the step 1e-3 at a few points, and of the edge values
for _x, _y in ((0.3, 0.7), (1.5, 1.5), (-2.0, 0.4), (3.0, 2.5)):
    _h = 1e-3
    _lap = (plate_t(_x + _h, _y) + plate_t(_x - _h, _y) + plate_t(_x, _y + _h) + plate_t(_x, _y - _h)
            - 4 * plate_t(_x, _y)) / _h ** 2
    assert abs(float(_lap)) < 1e-3
assert abs(float(plate_t(0.0, 1e-9)) - T1) < 1e-6 and abs(float(plate_t(2.0, 1e-9)) - T0) < 1e-6
assert abs(float(plate_t(0.0, A)) - 40.0) < 1e-12


def level_circle(s):
    """The centre height and the radius of the isotherm T = T0 + (T1 - T0) s, for 0 < s < 1."""
    return A / math.tan(math.pi * s), A / math.sin(math.pi * s)


def arc_pts(s, n=181):
    """The points of the isotherm of the share s, from (A, 0) round over the top to (-A, 0)."""
    yc, r = level_circle(s)
    a0 = math.atan2(-yc, A)            # the angle of (A, 0) seen from the centre (0, yc)
    a1 = math.pi - a0                  # the angle of (-A, 0)
    t = np.linspace(a0, a1, n)
    return np.stack([r * np.cos(t), yc + r * np.sin(t)], axis=1)


def clip(poly, box):
    """The part of the polygon inside the box (x0, x1, y0, y1)."""
    x0, x1, y0, y1 = box
    out = [tuple(p) for p in poly]
    for inside, cut in ((lambda p: p[0] >= x0, lambda p, q: _cx(p, q, x0)),
                        (lambda p: p[0] <= x1, lambda p, q: _cx(p, q, x1)),
                        (lambda p: p[1] >= y0, lambda p, q: _cy(p, q, y0)),
                        (lambda p: p[1] <= y1, lambda p, q: _cy(p, q, y1))):
        src, out = out, []
        for i, p in enumerate(src):
            q = src[i - 1]
            if inside(p):
                if not inside(q):
                    out.append(cut(q, p))
                out.append(p)
            elif inside(q):
                out.append(cut(q, p))
    return out


def _cx(p, q, x):
    t = (x - p[0]) / (q[0] - p[0])
    return (x, p[1] + t * (q[1] - p[1]))


def _cy(p, q, y):
    t = (y - p[1]) / (q[1] - p[1])
    return (p[0] + t * (q[0] - p[0]), y)


def clip_line(pts, box):
    """The pieces of a polyline inside the box, as a list of arrays."""
    x0, x1, y0, y1 = box
    ok = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
    pieces, cur = [], []
    for p, k in zip(pts, ok):
        if k:
            cur.append(p)
        elif cur:
            pieces.append(np.array(cur))
            cur = []
    if cur:
        pieces.append(np.array(cur))
    return [q for q in pieces if len(q) > 1]


def shade_plate(c, box, levels, tints, lines=True):
    """Grey bands of the plate in the box, darker where hotter, and the isotherms of the levels (in C) in ink."""
    for lev, k in zip(levels, tints):
        s = (lev - T0) / (T1 - T0)
        arc = arc_pts(s)
        poly = clip(list(map(tuple, arc)) + [(-A, 0.0), (A, 0.0)], box)
        if len(poly) > 2:
            c.region(poly, color="muted", k=k)
    if lines:
        for lev in levels:
            for piece in clip_line(arc_pts((lev - T0) / (T1 - T0)), box):
                c.path(piece, color="ink", width=style.CTRL)
