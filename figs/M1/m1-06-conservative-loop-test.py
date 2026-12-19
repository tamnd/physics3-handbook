"""M1, Chapter 6, fig:conservative-loop-test. (a) Two paths from A to B make a loop: out on path 1, back on path 2.
(b) Friction on a loop: at every point it points against the motion, so every piece of the loop gives negative work.
"""

import math

from phb.figlib import FULL, figure, style

A, B = (0.0, 0.0), (3.6, 0.8)


def p1(s):
    return (A[0] + (B[0] - A[0]) * s, A[1] + (B[1] - A[1]) * s + 1.0 * math.sin(math.pi * s))


def p2(s):
    return (A[0] + (B[0] - A[0]) * s, A[1] + (B[1] - A[1]) * s - 0.9 * math.sin(math.pi * s))


def mid_arrow(c, f, s, color):
    a, b = f(s - 0.02), f(s + 0.02)
    c.arrow(a, b, color=color, width=style.CURVE)


ALT = ("Left: two curved paths from A to B, one above and one below, with arrows that run out along the upper path and "
       "back along the lower path, making a loop. Right: an oval loop with arrows for the motion around it, and short "
       "friction arrows at six points that point back against the motion.")


@figure("m1-06-conservative-loop-test", size=(FULL, 1.9), alt=ALT)
def loop(c):
    c.curve([p1(i / 100) for i in range(101)], color="accent")
    c.curve([p2(i / 100) for i in range(101)], color="ink", width=style.VECTOR)
    mid_arrow(c, p1, 0.5, "accent")
    mid_arrow(c, lambda s: p2(1 - s), 0.5, "ink")
    c.point(A, "A", pos="left")
    c.point(B, "B", pos="right")
    c.label(p1(0.5), r"1", pos="above", color="accent")
    c.label(p2(0.5), r"2", pos="below")
    c.text((-0.6, 1.6), "(a)", pos="right")
    o, a, b = (6.8, 0.4), 1.5, 0.9
    c.curve([(o[0] + a * math.cos(2 * math.pi * i / 200), o[1] + b * math.sin(2 * math.pi * i / 200))
             for i in range(201)], color="ink", width=style.VECTOR)
    for t in (math.pi / 2, 3 * math.pi / 2):
        p = (o[0] + a * math.cos(t), o[1] + b * math.sin(t))
        q = (o[0] + a * math.cos(t + 0.06), o[1] + b * math.sin(t + 0.06))
        c.arrow(p, q, color="ink", width=style.VECTOR)
    for k in range(6):
        t = 2 * math.pi * k / 6 + 0.5
        n = (b * math.cos(t), a * math.sin(t))
        L = math.hypot(*n)
        n = (n[0] / L, n[1] / L)
        p = (o[0] + a * math.cos(t) + 0.2 * n[0], o[1] + b * math.sin(t) + 0.2 * n[1])
        v = (-a * math.sin(t), b * math.cos(t))
        L = math.hypot(*v)
        v = (v[0] / L, v[1] / L)
        c.arrow(p, (p[0] - 0.5 * v[0], p[1] - 0.5 * v[1]), color="accent", width=style.CURVE,
                label=r"\mathbf{F}_f" if k == 0 else None, pos="right")
    c.text((5.0, 1.6), "(b)", pos="right")
