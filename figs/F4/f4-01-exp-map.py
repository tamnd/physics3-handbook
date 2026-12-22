"""F4, Chapter 1, fig:anf-exp-map. The strip -pi < y <= pi under w = e^z.

(a) The strip of the z plane between y = -pi and y = pi (its edges dashed), with the lines x = -1, -0.5, 0, 0.5 and 1
(x = 0 in the accent) and y = k pi/4 for k = -3 to 3. (b) Their images: x = c goes to the circle of radius e^c,
0.368 to 2.718 (asserted), and y = c to the ray at the angle c; both edges of the strip go to the negative real axis
(dashed). The line x = 0 goes to the unit circle.
"""

import math

import numpy as np
from _f4_01 import image, zaxes

from phb.figlib import WIDE, figure, style

XS = [-1.0, -0.5, 0.0, 0.5, 1.0]
YS = [k * math.pi / 4 for k in range(-3, 4)]
assert [round(math.exp(x), 3) for x in XS] == [0.368, 0.607, 1.0, 1.649, 2.718]

ALT = ("(a) A tall strip of the z plane between the dashed lines y = minus pi and y = pi, crossed by five vertical "
       "lines from x = minus 1 to 1, the middle one in colour, and by seven horizontal lines a quarter of pi apart. "
       "(b) The w plane. The vertical lines have become five circles round the origin, the smallest of radius "
       "0.37 and the largest of radius 2.7; the coloured line has become the unit circle. The horizontal lines have "
       "become rays from the origin at angles a quarter of pi apart, and the two dashed edges of the strip have "
       "both become the negative real axis.")


@figure("f4-01-exp-map", size=(WIDE, 2.4), panels=2, ratios=(0.55, 1.0), share=False, alt=ALT)
def exp_map(a, b):
    a.view(-1.75, 1.75, -3.85, 3.8)
    for y in (-math.pi, math.pi):
        a.segment((-1.3, y), (1.3, y), color="ink", width=style.VECTOR, dash="dashed")
    for x in XS:
        col, wd = ("accent", style.CURVE) if x == 0 else ("muted", style.CTRL)
        a.segment((x, -math.pi), (x, math.pi), color=col, width=wd)
    for y in YS:
        a.segment((-1.3, y), (1.3, y), color="muted", width=style.CTRL)
    for x in (-1, 0, 1):
        a.label((x, -math.pi), f"{x:d}", pos="below", size="footnotesize", gap=2.6, tick=True)
    a.label((1.3, -math.pi), "x", pos="below right")
    a.label((-1.3, math.pi), "\\pi", pos="left", size="footnotesize", tick=True)
    a.label((-1.3, -math.pi), "-\\pi", pos="left", size="footnotesize", tick=True)
    a.label((-1.3, 0.0), "0", pos="left", size="footnotesize", tick=True)
    a.label((-1.3, math.pi), "y", pos="above left")
    a.caption = "the z plane"

    b.view(-3.1, 3.1, -3.1, 3.1)
    zaxes(b, -2.9, 2.9, -2.9, 2.9, xticks=[-2, 2], yticks=[-2, 2], names=("u", "v"), zero="")
    for x in XS:
        col, wd = ("accent", style.CURVE) if x == 0 else ("muted", style.CTRL)
        b.circle((0.0, 0.0), math.exp(x), color=col, width=wd)
    for y in YS:
        b.path(image(np.exp, np.linspace(-1.3, 1.3, 50) + 1j * y), color="muted", width=style.CTRL)
    b.path(image(np.exp, np.linspace(-1.3, 1.3, 50) + 1j * math.pi), color="ink", width=style.VECTOR,
           dash="dashed")
    b.caption = "its image in the w plane"
