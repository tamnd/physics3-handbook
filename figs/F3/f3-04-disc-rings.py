"""F3, Chapter 4, fig:mul-disc-rings. A disc cut into eight rings of equal width: the outer rings hold most of the area.

A disc of radius R in eight rings of width R/8, in two alternating light greys. The fifth ring, between r = 4R/8 and
5R/8 (accent), has the length 2 pi r and the width dr. The outer ring has the area pi (R^2 - (7R/8)^2) = 15 pi (R/8)^2,
15 times the inner disc of radius R/8 (asserted). The dashed circle at R/sqrt(2) = 0.707 R holds half the area, and the
circle at R/2 a quarter (asserted). The notes are beside the disc, with thin leaders.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

R, N = 1.0, 8
ACCENT = 5                                  # the ring between (ACCENT - 1) R/N and ACCENT R/N


def ring_area(k: int) -> float:
    """The area of the k-th ring from the centre, k = 1 .. N."""
    return math.pi * ((k * R / N) ** 2 - ((k - 1) * R / N) ** 2)


assert abs(ring_area(N) / ring_area(1) - 15) < 1e-12
assert abs(sum(ring_area(k) for k in range(1, N + 1)) - math.pi * R ** 2) < 1e-12
RH = R / math.sqrt(2)
assert round(RH, 3) == 0.707 and abs(math.pi * RH ** 2 - math.pi * R ** 2 / 2) < 1e-12
assert abs((R / 2) ** 2 / R ** 2 - 0.25) < 1e-12


def pol(r: float, deg: float) -> np.ndarray:
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


def annulus(r0: float, r1: float, n: int = 144) -> np.ndarray:
    a = np.linspace(0, 360, n + 1)
    return np.array([pol(r1, t) for t in a] + [pol(r0, t) for t in a[::-1]])


ALT = ("A disc of radius R cut into eight rings of equal width, shaded in two alternating light greys. The fifth ring "
       "from the centre is highlighted, with a note: length 2 pi r, width d r. A dashed circle a little beyond it, "
       "at R over the root of 2, is marked half the area. A note says that the outer ring has 15 times the area of "
       "the inner one.")


@figure("f3-04-disc-rings", size=(4.4, 2.6), alt=ALT)
def disc_rings(c):
    for k in range(N, 0, -1):
        r0, r1 = (k - 1) * R / N, k * R / N
        if k == ACCENT:
            fill = tint("accent", 0.45)
        else:
            fill = tint("ink", 0.9 if k % 2 else 0.78)
        pts = annulus(r0, r1) if k > 1 else np.array([pol(r1, t) for t in np.linspace(0, 360, 145)])
        c.path(pts, color=None, closed=True, fill=fill)
    c.circle((0, 0), R, color="ink", width=style.VECTOR)
    c.circle((0, 0), RH, color="ink", width=style.CTRL, dash="dashed")
    c.point((0, 0), r=1.2)
    c.segment((0, 0), pol(R, 200), color="ink", width=style.CTRL)
    c.label(pol(0.62 * R, 200), "R", pos=290, gap=2, halo=True)
    rm = (ACCENT - 0.5) * R / N
    notes = ((pol(rm, 40), (1.3, 0.72), "length $2\\pi r$, width $\\mathrm{d}r$", "accent"),
             (pol(RH, 8), (1.3, 0.12), "half the area", "ink"),
             (pol((N - 0.5) * R / N, -35), (1.3, -0.5), "outer ring $= 15\\times$ inner", "ink"))
    for p, q, words, col in notes:
        c.segment(p, q, color=col, width=style.CONSTR)
        c.point(p, color=col, r=1.0)
        c.text(q, words, pos="right", color=col, gap=2)
