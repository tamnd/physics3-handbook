"""F3, Chapter 5, fig:grd-gravity. The field of gravity of the Earth, near the ground and far from it.

(a) A region 1 km wide and 1 km high above flat ground: the field g points down at every point with one length,
a uniform field (over 1 km of height g changes by about 0.03 percent, asserted, too little to see). (b) The Earth (radius
R, in units of R) and the arrows of g = -GM r_hat/r^2 on a grid outside it, each starting at its point and pointing
to the centre, with a length that falls as 1/r^2: at r = 2R a quarter and at r = 3R a ninth of the length at the
ground. Dashed circles mark r = 2R and r = 3R.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

R_KM = 6371.0
assert 1 - (R_KM / (R_KM + 1.0)) ** 2 < 0.0004               # over 1 km of height, g changes by less than 0.04 percent
L0 = 1.1                                                     # the length of an arrow at the ground, in units of R
BOX = 3.4


def g(x, y):
    r = math.hypot(x, y)
    return -L0 * np.array([x, y]) / r**3


assert abs(math.hypot(*g(2.0, 0.0)) - L0 / 4) < 1e-12 and abs(math.hypot(*g(0.0, 3.0)) - L0 / 9) < 1e-12

ALT = ("Two drawings of the field of gravity. (a) A square region above flat ground, 1 kilometre on each side, with a "
       "grid of arrows that all point straight down and all have the same length. (b) The Earth as a grey disc "
       "with arrows round it on a grid, all pointing to its centre. The arrows next to the Earth are long, and "
       "they get shorter fast with the distance. Two dashed circles round the Earth mark two and three times its "
       "radius; at the outer circle the arrows are short.")


@figure("f3-05-gravity", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.0), share=False, alt=ALT)
def gravity(a, b):
    a.view(-0.25, 1.25, -0.25, 1.15)
    ph.ground(a, 0.0, 1.0, 0.0)
    for x in np.arange(0.1, 0.95, 0.2):
        for y in np.arange(0.3, 1.05, 0.2):
            a.path([(x, y), (x, y - 0.17)], color="ink", width=style.VECTOR, arrow="->")
    a.path([(0, 0), (0, 1.0), (1.0, 1.0), (1.0, 0)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(a, (1.0, 0.0), (1.0, 1.0), r"1\,\mathrm{km}", offset=-0.12)
    a.label((0.5, 1.0), r"\mathbf{g}", pos="above", gap=3)
    a.caption = "near the ground"

    b.view(-BOX, BOX, -BOX, BOX)
    b.circle((0.0, 0.0), 1.0, color="ink", width=style.CURVE, fill=tint("ink", 0.75))
    for k in (2, 3):
        b.circle((0.0, 0.0), float(k), color="muted", width=style.CTRL, dash="dashed")
        b.label((k * math.cos(math.radians(62)), k * math.sin(math.radians(62))), rf"{k}R", pos="center",
                size="footnotesize", halo=True)
    for x in np.arange(-3.0, 3.01, 0.75):
        for y in np.arange(-3.0, 3.01, 0.75):
            r = math.hypot(x, y)
            if r < 1.55 or r > 3.3:
                continue
            d = g(x, y)
            b.path([(x, y), (x + d[0], y + d[1])], color="accent", width=style.VECTOR, arrow="->")
    b.text((0.0, 0.0), "Earth", pos="center", size="footnotesize")
    b.caption = "far from the Earth"
