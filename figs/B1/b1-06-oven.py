"""B1, Chapter 6, fig:cok-oven, Section 5 (waves in a metal box). A microwave oven in section, from the side, not to
scale: the door with its metal grid on the left, the metal box, the glass turntable with the food, the waveguide
above the box and the magnetron on the right, after the description of Vollmer (2004). Wavy lines show the waves
from the waveguide into the box."""

import math

from phb.figlib import figure

ALT = ("A microwave oven in section, seen from the side. On the left a door drawn as a dashed metal grid. In the "
       "middle a rectangular metal box with a flat glass turntable near the floor and a bowl of food on it. Above "
       "the box on the right a waveguide runs from a magnetron, drawn as a block with fins on the right, to an "
       "opening in the top of the box. Two wavy lines go from the opening down toward the food. Each part is named.")


def wavy(c, p, q, n=5, amp=0.06):
    (x0, y0), (x1, y1) = p, q
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    pts = []
    for k in range(121):
        s = L * k / 120
        w = amp * math.sin(2 * math.pi * n * k / 120)
        pts.append((x0 + ux * s - uy * w, y0 + uy * s + ux * w))
    c.curve(pts, color="accent", width=0.9)
    c.arrow(pts[-3], q, color="accent", width=0.9)


@figure("b1-06-oven", size=(4.4, 2.4), alt=ALT)
def oven(c):
    c.polygon([(0, 0), (3.2, 0), (3.2, 2.0), (0, 2.0)], color="ink", width=1.6)
    for k in range(9):
        y = 0.15 + 0.2 * k
        c.segment((-0.12, y), (0.0, y), color="ink", width=0.5)
    c.segment((-0.12, 0.0), (-0.12, 2.0), color="ink", width=1.0, dash="dashed")
    c.region([(0.5, 0.18), (2.7, 0.18), (2.7, 0.26), (0.5, 0.26)], color="light", k=0.4, edge="ink", width=0.5)
    c.segment((1.6, 0.0), (1.6, 0.18), color="ink", width=0.8)
    c.region([(1.15, 0.26), (2.05, 0.26), (2.2, 0.62), (1.0, 0.62)], color="accent", k=0.6, edge="ink", width=0.6)
    c.region([(2.4, 2.0), (2.9, 2.0), (2.9, 2.35), (4.0, 2.35), (4.0, 2.0), (3.6, 2.0), (3.6, 1.95), (2.4, 1.95)],
             color="light", k=0.3, edge="ink", width=0.6)
    c.region([(3.6, 1.2), (4.2, 1.2), (4.2, 2.0), (3.6, 2.0)], color="light", k=0.0, edge="ink", width=0.8)
    for k in range(5):
        y = 1.3 + 0.14 * k
        c.segment((4.2, y), (4.4, y), color="ink", width=0.6)
    wavy(c, (2.6, 1.9), (1.9, 0.7))
    wavy(c, (2.75, 1.9), (2.6, 0.7), n=4)
    c.text((-0.12, 2.0), "door with grid", pos="above")
    c.text((1.2, 1.5), "metal box", pos="center")
    c.text((0.62, 0.32), "turntable", pos="above", size="footnotesize")
    c.text((1.6, 0.62), "food", pos="above")
    c.text((3.2, 2.35), "waveguide", pos="above")
    c.text((3.9, 1.2), "magnetron", pos="below")
