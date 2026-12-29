"""Q3, Chapter 1, fig:sym-reverse. Time reversal of a spin on the ball of directions: the star, then a half turn around y.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG, chance, depth, inner, near, page, spin  # noqa: E402

T, P = 50, 35                                  # the direction of the spin
DIR = (math.sin(T * DEG) * math.cos(P * DEG), math.sin(T * DEG) * math.sin(P * DEG), math.cos(T * DEG))
STAR = (DIR[0], -DIR[1], DIR[2])
END = tuple(-v for v in DIR)
s = spin(T, P)
back = (-complex(s[1]).conjugate(), complex(s[0]).conjugate())
assert abs(inner(s, back)) < 1e-12
assert near(chance(back, spin(180 - T, 180 + P)), 1, 9)
assert near(chance(tuple(complex(z).conjugate() for z in s), spin(T, -P)), 1, 9)
assert (-STAR[0], STAR[1], -STAR[2]) == END    # a half turn around y
ALT = ("Two balls with an equator and three grey axes x, y and z. Picture a: a dark arrow marked psi points up and to the right, towards the reader. A red arrow, marked psi with a star, "
       "is its mirror image on the left side. A short dashed line joins the two tips. Picture b: the red arrow is there again. A dashed curve leads from its tip around the axis y to the tip of a "
       "second dark arrow, marked theta psi. It points down and to the left, away from the reader. A thin grey line goes on from it through the middle to the old tip.")


def ball(c):
    c.circle((0, 0), 1.0, color="ink", width=style.AXIS)
    rim = [(math.cos(k * DEG), math.sin(k * DEG), 0) for k in range(0, 360, 3)]
    for side, dash in ((1, "solid"), (-1, "dashed")):
        c.path([page(p) for p in sorted((p for p in rim if depth(p) * side > 0), key=lambda p: page(p)[0])], color="muted", width=style.AXIS, dash=dash)
    for v, name in (((1, 0, 0), "x"), ((0, 1, 0), "y"), ((0, 0, 1), "z")):
        p = page(tuple(1.25 * u for u in v))
        c.arrow((0, 0), p, color="muted", width=style.VECTOR)
        r = math.hypot(*p)
        c.label((p[0] * (1 + 0.15 / r), p[1] * (1 + 0.15 / r)), name, pos="center", size="footnotesize")
    c.view(-1.75, 1.75, -1.35, 1.5)


@figure("q3-01-reverse", size=(FULL, 2.7), panels=2, share=True, alt=ALT)
def reverse(a, b):
    ball(a)
    a.path([page(DIR), page(STAR)], color="muted", width=style.VECTOR, dash="dashed")
    a.arrow((0, 0), page(DIR), color="ink", width=style.CURVE)
    a.arrow((0, 0), page(STAR), color="accent", width=style.CURVE)
    a.label(page(DIR), r"\psi", pos="above right", gap=4)
    a.label(page(STAR), r"\psi^*", pos="above left", color="accent", gap=4)
    ball(b)
    way = []
    for i in range(0, 37):
        t = 5 * i * DEG
        way.append(page((STAR[0] * math.cos(t) + STAR[2] * math.sin(t), STAR[1], STAR[2] * math.cos(t) - STAR[0] * math.sin(t))))
    assert near(way[-1][0], page(END)[0], 9)
    b.path(way, color="accent", width=style.VECTOR, dash="dashed")
    b.segment(page(END), page(DIR), color="muted", width=style.CTRL)
    b.arrow((0, 0), page(STAR), color="accent", width=style.CURVE)
    b.arrow((0, 0), page(END), color="ink", width=style.CURVE)
    b.label(page(STAR), r"\psi^*", pos="above left", color="accent", gap=4)
    b.label(page(END), r"\hat{\Theta}\psi", pos="below left", gap=4)
    a.caption, b.caption = "the star", "a half turn around y"
