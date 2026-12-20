"""Shared helpers of M2 Chapter 12, sections 12.1 and 12.2 (worker D): two point sources, the path difference, the
intensity of two sources far away, the exact loud and quiet hyperbolas, and a shaded map of a field seen from above.

Conventions, as in the text: the source S1 is at (0, d/2) and S2 at (0, -d/2); the centre O is the origin; the line
at right angles to S1 S2 through O (the perpendicular bisector) is the axis x; theta is the angle from the axis x,
positive toward S1. The path difference is Delta = r2 - r1, so a point on the side of S1 has Delta > 0. The phase
difference of the two waves at a point is phi = k Delta + (the phase difference of the sources), and the intensity of
two waves of the same amplitude is I = 4 I1 cos^2(phi/2) = I1 (2 + 2 cos phi). Far away Delta = d sin(theta).

The numbers of the worked examples: the speed of sound v = 343 m/s (dry air, 20 C, Cramer 1993); two speakers
1.00 m apart at 680 Hz in phase, lambda = 0.5044 m; two violins 2.0 m apart at 440 Hz and 441 Hz."""

import math

import numpy as np

from phb.figlib import tint

V = 343.0                          # m/s
F_EX, D_EX = 680.0, 1.00           # Hz, m: the two speakers of the first worked example
LAM_EX = V / F_EX
assert abs(LAM_EX - 0.5044) < 5e-5
F_VN1, F_VN2, D_VN = 440.0, 441.0, 2.0   # Hz, Hz, m: the two violins
LAM_VN = V / F_VN1
assert abs(LAM_VN - 0.7795) < 5e-5


def r12(x, y, d):
    """The distances r1 (from S1 at (0, d/2)) and r2 (from S2 at (0, -d/2)) of the point (x, y)."""
    return np.hypot(x, y - d / 2), np.hypot(x, y + d / 2)


def delta(x, y, d):
    """The path difference Delta = r2 - r1."""
    r1, r2 = r12(x, y, d)
    return r2 - r1


def two_intensity(x, y, d, lam, phase=0.0):
    """I/I1 for two waves of the same amplitude, phi = k Delta + phase: 2 + 2 cos(phi)."""
    return 2 + 2 * np.cos(2 * math.pi / lam * delta(x, y, d) + phase)


def far_intensity(theta, d, lam, phase=0.0):
    """I/I1 far away at the angle theta (radians): 2 + 2 cos(k d sin(theta) + phase)."""
    return 2 + 2 * np.cos(2 * math.pi / lam * d * np.sin(theta) + phase)


def hyperbola(D, d, x0, x1, n=240):
    """The points with r2 - r1 = D, |D| < d, for x from x0 to x1: the branch y = sign(D) a sqrt(1 + x^2/b^2) of the
    hyperbola with the foci S1 and S2, a = |D|/2, b^2 = (d/2)^2 - a^2. D = 0 gives the axis x."""
    xs = np.linspace(x0, x1, n + 1)
    if D == 0:
        return np.stack([xs, 0 * xs], axis=1)
    a = abs(D) / 2
    b2 = (d / 2) ** 2 - a * a
    assert b2 > 0
    ys = math.copysign(1.0, D) * a * np.sqrt(1 + xs * xs / b2)
    pts = np.stack([xs, ys], axis=1)
    # the exact property of every point: r2 - r1 = D
    assert np.allclose(delta(pts[:, 0], pts[:, 1], d), D, atol=1e-9)
    return pts


def clip(pts, box):
    """The longest run of the points inside the box (x0, x1, y0, y1)."""
    x0, x1, y0, y1 = box
    ok = (pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)
    runs, cur = [], []
    for p, k in zip(pts, ok):
        if k:
            cur.append(p)
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return [np.array(r) for r in runs if len(r) > 1]


def shade(c, f, box, levels, colors, rows=120, cols=360):
    """A map of the field f(xs, y) (vectorised in xs) over the box (x0, x1, y0, y1), seen from above. The values are
    cut into bands at `levels` (rising), and band i is filled with colors[i] (None leaves it white). Each row is one
    strip; the runs of one band along a row are joined into one rectangle, which keeps the picture small."""
    x0, x1, y0, y1 = box
    xs = np.linspace(x0, x1, cols)
    dx = xs[1] - xs[0]
    h = (y1 - y0) / rows
    for i in range(rows):
        y = y0 + (i + 0.5) * h
        band = np.digitize(f(xs, y), levels)
        start = 0
        for j in range(1, cols + 1):
            if j == cols or band[j] != band[start]:
                col = colors[band[start]]
                if col is not None:
                    xa = max(x0, xs[start] - dx / 2)
                    xb = min(x1, xs[j - 1] + dx / 2 + (0.3 * dx if j < cols else 0))
                    yb, yt = y - h / 2, min(y1, y + h / 2 + 0.3 * h)     # a small overlap hides the seams
                    c.path([(xa, yb), (xb, yb), (xb, yt), (xa, yt)], color=None, closed=True, fill=col, layer=1)
                start = j


# the bands of a wave seen from above (psi from -2 to 2) and of a mean intensity (I/I1 from 0 to 4)
WAVE_LEVELS = [-1.2, -0.4, 0.4, 1.2]
WAVE_COLORS = [tint("muted", 0.45), tint("muted", 0.75), None, tint("accent", 0.72), tint("accent", 0.45)]
INT_LEVELS = [0.5, 1.5, 2.5, 3.5]
INT_COLORS = [None, tint("accent", 0.88), tint("accent", 0.74), tint("accent", 0.58), tint("accent", 0.42)]


def frame_box(c, box, color="muted"):
    x0, x1, y0, y1 = box
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=color, width=0.5)


def sources(c, d, labels=("S_1", "S_2"), pos=("left", "left"), r=2.4, color="ink"):
    """The two sources as dots at (0, +-d/2)."""
    c.point((0, d / 2), labels[0] if labels else None, pos=pos[0], color=color, r=r)
    c.point((0, -d / 2), labels[1] if labels else None, pos=pos[1], color=color, r=r)
