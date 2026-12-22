"""Q1, Chapter 5, fig:xry-pet. A PET scanner seen along the axis of its ring: 24 detectors, the body, a point of
annihilation off the centre, the two photons of 511 keV back to back, the line of response (dashed) and the distance
Delta x of the point from the middle of the line, eq:xry-pet."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_05 import wavy  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402

ALT = ("A ring of small rectangles labelled detectors around an oval labelled body. Inside the oval, a dot a little to "
       "the left of the centre sends two wavy arrows in opposite directions to two rectangles of the ring, each arrow "
       "labelled 511 keV. A dashed line joins the two rectangles through the dot. A small mark at the middle of the "
       "dashed line is labelled middle, and the distance from it to the dot is labelled delta x.")

RR = 2.6                        # the radius of the ring
N = 24
A = 20.0                        # degrees, the direction of the line of response
P = (-0.75, -0.05)              # the point of annihilation


def polar(r: float, deg: float) -> tuple[float, float]:
    return r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))


def hits(sign: int) -> tuple[float, float]:
    """Where the line through P in the direction A (sign 1) or A + 180 (sign -1) meets the inner side of the ring."""
    u = polar(1, A if sign > 0 else A + 180)
    b = P[0] * u[0] + P[1] * u[1]
    t = -b + math.sqrt(b * b - (P[0] ** 2 + P[1] ** 2 - (RR - 0.15) ** 2))
    return P[0] + t * u[0], P[1] + t * u[1]


@figure("q1-05-pet", size=(WIDE, 2.9), alt=ALT)
def pet(c):
    for k in range(N):
        a = 360 * k / N
        u, n = polar(1, a), polar(1, a + 90)
        pts = [(r * u[0] + s * 0.28 * n[0], r * u[1] + s * 0.28 * n[1])
               for r, s in ((RR - 0.15, -1), (RR + 0.25, -1), (RR + 0.25, 1), (RR - 0.15, 1))]
        c.polygon(pts, color="ink", width=style.CTRL)
    c.text(polar(RR + 0.25, 40), "detectors", pos="above right", gap=3)
    c.polygon([(1.7 * math.cos(math.radians(t)), 1.25 * math.sin(math.radians(t))) for t in range(0, 360, 6)],
              color="ink", width=style.CTRL, dash="dotted")
    c.text((0.0, -1.25), "body", pos="above", gap=3)
    q1, q2 = hits(1), hits(-1)
    c.segment(q1, q2, color="ink", width=style.CTRL, dash="dashed")
    wavy(c, P, q1, width=style.VECTOR, waves=6)
    wavy(c, P, q2, width=style.VECTOR, waves=2.5)
    c.point(P, r=2.2, color="ink")
    m = ((q1[0] + q2[0]) / 2, (q1[1] + q2[1]) / 2)
    n = polar(1, A + 90)
    c.segment((m[0] - 0.12 * n[0], m[1] - 0.12 * n[1]), (m[0] + 0.12 * n[0], m[1] + 0.12 * n[1]), color="ink",
              width=style.VECTOR)
    c.text(m, "middle", pos="below right", gap=5)
    c.label(((m[0] + P[0]) / 2, (m[1] + P[1]) / 2), r"\Delta x", pos="above", gap=5)
    c.label(polar(1.3, A), r"511\ \mathrm{keV}", pos="above left", gap=10)
    c.label((P[0] - 0.9 * math.cos(math.radians(A)), P[1] - 0.9 * math.sin(math.radians(A))), r"511\ \mathrm{keV}",
            pos="below right", gap=4)
