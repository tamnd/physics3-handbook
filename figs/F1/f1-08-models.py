"""F1, Chapter 8, fig:bio-models. The three models of section sec:bio-models, side by side. Left: a round body that
loses heat through its surface, with arrows out. Middle: two columns of elastic similarity, the taller one 4 times as
long and 8 times as thick, so that l grows as d^(2/3). Right: a network that branches in two at each level, down to
ends of one size.
"""

import math

from phb.figlib import FULL, figure, tint

ALT = ("Three small drawings side by side. Left, marked surface: a circle with eight short arrows that point out "
       "of it. Middle, marked elastic similarity: a thin column and a column four times as tall and eight times as "
       "thick. Right, marked network: one tube that splits into two, then four, then eight short tubes, each with a "
       "small dot at its end.")


def tree(c, x, y, ang, length, width, level, nmax):
    if level > nmax:
        c.circle((x, y), 0.03, color="accent", width=0.4, fill="accent")
        return
    x1, y1 = x + length * math.cos(ang), y + length * math.sin(ang)
    c.path([(x, y), (x1, y1)], color="ink", width=width)
    for s in (-1, 1):
        tree(c, x1, y1, ang + s * 0.45, length * 2 ** (-1 / 3), width * 2 ** (-1 / 2), level + 1, nmax)


@figure("f1-08-models", size=(FULL, 2.2), alt=ALT)
def models(c):
    cx, cy, r = 0.75, 1.0, 0.45
    c.circle((cx, cy), r, color="ink", width=0.8, fill=tint("ink", 0.85))
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 8
        c.arrow((cx + r * math.cos(a), cy + r * math.sin(a)), (cx + (r + 0.25) * math.cos(a),
                                                            cy + (r + 0.25) * math.sin(a)), color="accent", width=0.7)
    c.text((cx, 0.05), "surface", pos="center")
    d0, l0, y0 = 0.05, 0.40, 0.35
    for x, d, l in ((2.0, d0, l0), (2.75, 8 * d0, 4 * l0)):
        c.rounded_rect(x - d / 2, y0, x + d / 2, y0 + l, 0.01, color="ink", width=0.7, fill=tint("ink", 0.85))
    c.label((2.0 + d0 / 2, y0 + l0 / 2), "l", pos="right", gap=3)
    c.label((2.75 + 4 * d0, y0 + 2 * l0), "4l", pos="right", gap=3)
    c.text((2.4, 0.05), "elastic similarity", pos="center")
    tree(c, 4.4, 0.3, math.pi / 2, 0.55, 2.4, 0, 3)
    c.text((4.4, 0.05), "network", pos="center")
