"""B1, Chapter 6, fig:cok-hotspots, Section 5 (standing waves and hot spots). The heating in the plane of the plate of
a model oven 29 cm by 29 cm, our model after Vollmer (2004), whose Table 1 lists the modes of a box 29 x 29 x 19 cm
near 2.45 GHz. Two modes, (2, 4, 1) and (4, 2, 1), both at a wavelength of 12.27 cm, are added with equal power and
no fixed phase between them, so their heatings add:
    H(x, y) = sin^2(2 pi x / a) sin^2(4 pi y / a) + sin^2(4 pi x / a) sin^2(2 pi y / a),  a = 29 cm.
(a) Without the turntable: H in the plate, darker is hotter, with the 16 maxima; the closest two are 5.7 cm apart.
(b) With the turntable about the centre: the mean of H round each circle about the centre, as rings. The centre is
cold. The dashed circle, r = 13 cm, is the edge of the turntable (a model value)."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

A = 29.0
assert round(100 / math.sqrt((2 / 0.58) ** 2 + (4 / 0.58) ** 2 + (1 / 0.38) ** 2), 2) == 12.27


def heat(x, y):
    s = lambda m, u: np.sin(m * np.pi * u / A) ** 2
    return s(2, x) * s(4, y) + s(4, x) * s(2, y)


N = 581
G = np.linspace(0, A, N)
X, Y = np.meshgrid(G, G, indexing="ij")
HG = heat(X, Y)
HMAX = HG.max()
core = HG[1:-1, 1:-1]
nb = np.stack([HG[1 + i:N - 1 + i, 1 + j:N - 1 + j] for i in (-1, 0, 1) for j in (-1, 0, 1)])
peak = (core >= nb.max(axis=0)) & (core > 0.3 * HMAX)
PEAKS = np.stack([X[1:-1, 1:-1][peak], Y[1:-1, 1:-1][peak]], axis=1)
DIST = np.sqrt(((PEAKS[:, None, :] - PEAKS[None, :, :]) ** 2).sum(-1)) + np.eye(len(PEAKS)) * 99
assert len(PEAKS) == 16 and round(DIST.min(), 1) == 5.7
assert 0.74 < heat(A / 4, PEAKS[0][1]) / HMAX < 0.76
I, J = np.unravel_index(DIST.argmin(), DIST.shape)
R_TT = 13.0


def ring(r, n=720):
    if r == 0:
        return float(heat(A / 2, A / 2))
    ph_ = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return float(heat(A / 2 + r * np.cos(ph_), A / 2 + r * np.sin(ph_)).mean())


assert ring(0) < 1e-12


def tint(h):
    """The share of white for a heating h: white when cold, darker when hotter."""
    return 1.0 - 0.6 * h / HMAX


ALT = ("Two squares, the plate of a model oven 29 centimetres wide, seen from above; darker is hotter. (a) Without "
       "the turntable: sixteen dark spots in a regular pattern, with pale gaps between them and a pale cross through "
       "the middle; a short line joins the two closest spots and is marked 5.7 cm. (b) With the turntable: "
       "concentric rings about the centre, pale at the centre, darker in two bands further out, inside a dashed "
       "circle for the edge of the turntable.")


@figure("b1-06-hotspots", size=(5.0, 2.6), panels=2, alt=ALT)
def hotspots(a, b):
    box = [(0, 0), (A, 0), (A, A), (0, A)]
    # The saddle between two neighbouring spots is at 0.75 of the peak, so the levels above it show all 16.
    for lev, k in ((0.4, 0.85), (0.8, 0.62), (0.92, 0.40)):
        for path in ph.contour(lambda x, y: float(heat(x, y)), (0, A, 0, A), lev * HMAX, n=120):
            a.region([tuple(p) for p in path], color="accent", k=k)
    a.polygon(box, color="ink", width=1.0)
    p, q = PEAKS[I], PEAKS[J]
    a.segment(tuple(p), tuple(q), color="ink", width=0.8)
    a.point(tuple(p), r=1.2)
    a.point(tuple(q), r=1.2)
    a.label((float(max(p[0], q[0])), float(max(p[1], q[1]))), r"5.7\ \mathrm{cm}", pos="above right",
            size="footnotesize", halo=True)
    a.caption = "without the turntable"
    rs = np.linspace(A / 2, 0, 59)
    for r in rs:
        h = ring(0.5 * (r + max(r - A / 2 / 58, 0)))
        b.region([(A / 2 + r * math.cos(t), A / 2 + r * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 145)],
                 color="accent", k=tint(h))
    b.polygon(box, color="ink", width=1.0)
    b.circle((A / 2, A / 2), R_TT, color="ink", width=0.6, dash="dashed")
    b.point((A / 2, A / 2), r=1.2)
    b.caption = "with the turntable"
