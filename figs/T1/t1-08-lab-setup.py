"""T1, Chapter 8, fig:ent-lab-setup. The kit of lab:ent-ice-fusion. A sketch, not to scale."""

import math

from _t1_08 import rect

from phb.figlib import WIDE, figure, style, tint

ALT = ("Two sketches. (a) A bowl with several wet cubes of ice, and beside it a folded towel with one cube on it. (b) A "
       "vacuum flask with double walls stands on a kitchen scale. It is partly full of water, in which three cubes of "
       "ice float. A probe goes down through the stopper into the water, and its cable runs to an Arduino at the "
       "right.")


def cube(c, x, y, s, turn=0.0):
    pts = [(-s, -s), (s, -s), (s, s), (-s, s)]
    k, n = math.cos(turn), math.sin(turn)
    c.polygon([(x + k * u - n * v, y + n * u + k * v) for u, v in pts], fill="white", color="ink", width=style.CTRL)


@figure("t1-08-lab-setup", size=(WIDE, 2.7), panels=2, ratios=(1.0, 1.25), alt=ALT)
def setup(a, b):
    for x, y, t in ((0.3, 0.33, 0.2), (0.55, 0.3, -0.3), (0.8, 0.34, 0.1), (0.43, 0.53, 0.6), (0.69, 0.53, -0.1)):
        cube(a, x, y, 0.105, t)
    bowl = [(0.55 + 0.55 * math.cos(math.pi + math.pi * i / 20), 0.62 + 0.55 * math.sin(math.pi + math.pi * i / 20))
            for i in range(21)]
    a.path(bowl, color="ink", width=style.CURVE)
    a.path([(0.35, 0.05), (0.75, 0.05)], color="ink", width=style.CURVE)
    a.path([(-0.1, 0.02), (2.0, 0.02)], color="muted", width=style.CTRL)
    a.rounded_rect(1.25, 0.03, 1.9, 0.12, 0.03, fill=tint("accent", 0.85), color="ink", width=style.CTRL)
    a.rounded_rect(1.25, 0.12, 1.9, 0.21, 0.03, fill=tint("accent", 0.85), color="ink", width=style.CTRL)
    cube(a, 1.55, 0.315, 0.105)
    a.text((0.55, 0.72), "wet ice", pos="above", gap=3, size="small")
    a.text((1.57, 0.44), "towel", pos="above", gap=3, size="small")
    a.path([(0.0, 1.95), (0.0, 1.95)], color="white", width=0.1)
    a.caption = "dry the cubes"

    rect(b, -0.1, 0.0, 1.1, 0.17, tint("muted", 0.6), width=style.CTRL)
    b.path([(0.0, 0.17), (1.0, 0.17)], color="ink", width=style.CURVE)
    wall = [(0.12, 0.2), (0.88, 0.2), (0.88, 1.25), (0.7, 1.42), (0.7, 1.52), (0.3, 1.52), (0.3, 1.42), (0.12, 1.25)]
    b.polygon(wall, fill=tint("muted", 0.8), color="ink", width=style.VECTOR)
    inner = [(0.2, 0.28), (0.8, 0.28), (0.8, 1.22), (0.63, 1.38), (0.63, 1.52), (0.37, 1.52), (0.37, 1.38), (0.2, 1.22)]
    b.polygon(inner, fill="white", color="ink", width=style.CTRL)
    b.polygon([(0.2, 0.28), (0.8, 0.28), (0.8, 0.95), (0.2, 0.95)], fill=tint("accent", 0.85), color=None)
    b.path([(0.2, 0.95), (0.8, 0.95)], color="ink", width=style.CONSTR)
    cube(b, 0.32, 0.92, 0.09, 0.15)
    cube(b, 0.68, 0.91, 0.09, -0.2)
    rect(b, 0.36, 1.42, 0.64, 1.6, tint("muted", 0.4), width=style.CTRL)
    b.rounded_rect(0.47, 0.45, 0.53, 0.85, 0.025, color="ink", width=style.VECTOR, fill=tint("muted", 0.5))
    b.path([(0.5, 0.85), (0.5, 1.8), (1.65, 1.8), (1.65, 0.65)], color="ink", width=style.CTRL)
    b.rounded_rect(1.25, 0.2, 2.05, 0.65, 0.05, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    b.text((1.65, 0.425), "Arduino", size="small")
    b.text((0.5, 0.085), "scale", size="footnotesize")
    b.caption = "melt them"
