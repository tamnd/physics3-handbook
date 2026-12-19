"""E1, Chapter 5, fig:cap-sharp-point. A charged conductor with a round end and a narrow end: the body of
revolution that wraps a sphere of radius 1 and a sphere of radius 0.18 with their centres 4 apart, cut by a plane
through its axis. The potential is computed by the charge simulation method (_e1_05.Rings): rings of charge inside
the surface, chosen so that the whole surface has the potential 1. The field lines start close outside the surface
at equal steps of the surface charge along the outline (the integral of sigma ds in the drawing), so they start
closer together where sigma is larger. They follow E out to the edge of the picture. The equipotentials are the
levels 0.8, 0.65 and 0.5 of the potential."""

import math

import numpy as np
from _e1_05 import Rings, draw_line, grid_contours, trace

from phb.figlib import WIDE, figure

ALT = ("The outline of a long metal body, cut through its axis: a round end on the left and a narrow end on the "
       "right, joined by straight sides. Field lines leave the surface at right angles and spread out. They start "
       "far apart on the round end and close together on the narrow end. Three dashed grey equipotentials wrap "
       "round the body; they follow its shape near it and become rounder farther out, and they are closest "
       "together at the narrow end.")

R, A, L = 1.0, 0.18, 4.0         # the radii of the two ends and the distance of their centres
BOX = (-2.4, 6.6, -2.3, 2.3)
LINES = 15                       # field lines on the upper half of the outline


def outline(n=400):
    """The upper half of the outline (z, r), from the back of the round end over the top to the tip."""
    tilt = math.asin((R - A) / L)
    top = math.pi / 2 - tilt
    pts = [(R * math.cos(t), R * math.sin(t)) for t in np.linspace(math.pi, top, n // 2)]
    p1, p2 = np.array(pts[-1]), np.array((L + A * math.cos(top), A * math.sin(top)))
    pts += [tuple(p1 + t * (p2 - p1)) for t in np.linspace(0, 1, n // 4)[1:]]
    pts += [(L + A * math.cos(t), A * math.sin(t)) for t in np.linspace(top, 0, n // 4)[1:]]
    return np.array(pts)


def spacing(z, r):
    return 0.03 + 0.08 * min(max((L - z) / L, 0.0), 1.0)


def inside(z, r):
    """Whether (z, r) is inside the body: the outline runs with z growing from -R to L + A."""
    if not -R < z < L + A:
        return False
    return abs(r) < np.interp(z, EDGE[:, 0], EDGE[:, 1])


EDGE = outline(800)


@figure("e1-05-sharp-point", size=(WIDE, 2.4), alt=ALT)
def sharp_point(c):
    c.view(*BOX)
    body = Rings(outline(), spacing, depth=1.0).solve(lambda z, r: 1.0)

    def field(x, y):
        ez, er = body.field(x, y)
        return ez, (er if y >= 0 else -er)

    # the surface charge along the upper outline, from E close outside
    edge = EDGE
    t = np.gradient(edge, axis=0)
    t /= np.hypot(*t.T)[:, None]
    out = np.stack([-t[:, 1], t[:, 0]], axis=1)
    probe = edge + 0.01 * out
    probe[:, 1] = np.maximum(probe[:, 1], 1e-4)
    en = np.array([np.dot(body.field(z, r), n) for (z, r), n in zip(probe, out)])
    ds = np.hypot(*np.diff(edge, axis=0).T)
    cum = np.r_[0, np.cumsum((en[:-1] + en[1:]) / 2 * ds)]
    starts = []
    for k in range(LINES):
        s = (k + 0.5) / LINES * cum[-1]
        i = int(np.searchsorted(cum, s))
        starts.append(probe[i])
    for p in starts:
        for sgn in (1, -1):
            q = (p[0], sgn * p[1])
            pts = trace(field, q, 1.0, BOX, h=0.03, nmax=800)
            draw_line(c, pts, head=0.45)

    # the equipotentials
    xs = np.linspace(BOX[0], BOX[1], 181)
    ys = np.linspace(BOX[2], BOX[3], 181)
    zz, rr = np.meshgrid(xs, ys)
    v = body.v(zz.ravel(), rr.ravel()).reshape(zz.shape)
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            if inside(x, y):
                v[j, i] = 1.0
    for level in (0.8, 0.65, 0.5):
        for piece in grid_contours(v, xs, ys, level):
            c.path(piece, color="muted", width=0.6, dash="dashed")

    full = np.vstack([edge, edge[::-1] * (1, -1)])
    c.region(full, color="muted", k=0.8, edge="ink", width=1.2)
