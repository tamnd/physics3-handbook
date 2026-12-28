"""Q2, Chapter 6, fig:cmt-squeezed. A state as a patch in the plane of place and momentum, one spread in each direction.
"""

import math

from phb.figlib import FULL, figure, style

H = 1 / math.sqrt(2)
CASES = [(H, H, 0), (H / 2, 2 * H, 0), (H / 2, 2 * H, 45), (H / 2, 2 * H, 90)]


def patch(a, b, t):
    s, c = math.sin(math.radians(t)), math.cos(math.radians(t))
    q = [(a * math.cos(i * math.pi / 60), b * math.sin(i * math.pi / 60)) for i in range(121)]
    return [(x * c + p * s, p * c - x * s) for x, p in q]


def shadows(a, b, t):
    s, c = math.sin(math.radians(t)), math.cos(math.radians(t))
    return math.hypot(a * c, b * s), math.hypot(a * s, b * c)


assert [f"{shadows(*q)[0] * shadows(*q)[1]:.2f}" for q in CASES] == ["0.50", "0.50", "1.06", "0.50"]
ALT = ("Four pictures of a plane with the place across and the momentum up. a: a disc with equal shadows on both axes. b: an "
       "ellipse that stands upright, narrow across. c: the same ellipse, tilted to the right. Both shadows are large. d: "
       "the ellipse lies flat. The products of the spreads are 0.50, 0.50, 1.06 and 0.50.")


@figure("q2-06-squeezed", size=(FULL, 1.9), panels=4, share=True, alt=ALT)
def squeezed(*canvases):
    for c, q in zip(canvases, CASES):
        sx, sp = shadows(*q)
        c.region(patch(*q), color="accent", k=0.6, edge="accent")
        c.arrow((-1.75, 0), (1.85, 0), color="ink", width=style.AXIS)
        c.arrow((0, -1.75), (0, 1.85), color="ink", width=style.AXIS)
        c.label((1.85, 0), "x", pos="right", size="footnotesize", gap=2)
        c.label((0, 1.85), "p", pos="above", size="footnotesize", gap=2)
        c.segment((-sx, -2.05), (sx, -2.05), color="ink", width=style.CURVE)
        c.segment((-2.05, -sp), (-2.05, sp), color="ink", width=style.CURVE)
        for e in (-1, 1):
            c.segment((e * sx, -2.15), (e * sx, -1.95), color="ink", width=style.VECTOR)
            c.segment((-2.15, e * sp), (-1.95, e * sp), color="ink", width=style.VECTOR)
        c.label((0, -2.55), rf"{sx * sp:.2f}\,\hbar", pos="center", size="footnotesize")
        c.view(-2.3, 2.3, -2.8, 2.4)
    for c, t in zip(canvases, ("lowest state", "squeezed", "an eighth later", "a quarter later")):
        c.caption = t
