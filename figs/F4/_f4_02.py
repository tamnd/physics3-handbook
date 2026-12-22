"""F4, Chapter 2: the shared tools of the figures of Contour integration.

- runs(pts, keep): the runs of consecutive points of a polyline where keep is true, each as an array n x 2;
- clip(f, xs, ys): the graph of the data (xs, ys) in the frame f, cut where y leaves the range of the frame;
- along(c, pts, t, color, width): an arrow on the polyline pts at the fraction t of its points, in its direction;
- circle_pts(z0, r, a0, a1, n): the points of the arc of the circle |z - z0| = r from the angle a0 to a1 (radians);
- poly_pts(corners, n): the points of the closed polygon through the corners (complex), n to a side;
- log_ticks(lo, hi): the powers of 10 from 10^lo to 10^hi as exponents and as labels 10^k.
"""

from __future__ import annotations

import numpy as np

from phb.figlib import style


def runs(pts, keep):
    out, cur = [], []
    for p, k in zip(np.asarray(pts, float), keep):
        if k:
            cur.append(p)
        elif cur:
            out.append(np.array(cur))
            cur = []
    if cur:
        out.append(np.array(cur))
    return [q for q in out if len(q) > 1]


def clip(f, xs, ys):
    xs, ys = np.asarray(xs, float), np.asarray(ys, float)
    keep = np.isfinite(ys) & (ys >= f.yr[0]) & (ys <= f.yr[1])
    return [f.pts(q[:, 0], q[:, 1]) for q in runs(np.stack([xs, np.where(keep, ys, 0.0)], 1), keep)]


def along(c, pts, t, color="ink", width=style.VECTOR, h=1):
    pts = np.asarray(pts, float)
    i = min(len(pts) - 1 - h, max(0, int(t * (len(pts) - 1))))
    c.arrow(pts[i], pts[i + h], color=color, width=width)


def circle_pts(z0, r, a0, a1, n=200):
    t = np.linspace(a0, a1, n)
    return z0 + r * np.exp(1j * t)


def poly_pts(corners, n=100):
    cs = list(corners) + [corners[0]]
    sides = [cs[k] + (cs[k + 1] - cs[k]) * np.linspace(0, 1, n, endpoint=False) for k in range(len(cs) - 1)]
    return np.concatenate(sides + [np.array([cs[-1]])])


def log_ticks(lo, hi):
    ks = list(range(lo, hi + 1))
    return ks, ["10^{%d}" % k if k not in (0, 1) else ("1" if k == 0 else "10") for k in ks]
