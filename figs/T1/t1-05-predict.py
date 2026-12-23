"""T1, Chapter 5, fig:htr-predict. Two equal ice cubes, (a) on a thick aluminium pan and (b) on a wooden board.

A sketch, not to scale. No numbers. The two panels have one scale, and the cubes are equal.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

METAL = tint("muted", 0.55)
WOOD = tint("series2", 0.65)
ICE = tint("series1", 0.85)
ALT = ("Two sketches side by side. (a) An ice cube stands on a thick flat pan of aluminium with a handle. (b) An equal "
       "ice cube stands on a wooden board of the same thickness. Both stand on a table.")


def cube(c, x, y, s=0.5, d=0.17):
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=ICE, color="ink", width=style.VECTOR)
    c.polygon([(x, y + s), (x + s, y + s), (x + s + d, y + s + d), (x + d, y + s + d)], fill=tint("series1", 0.93),
              color="ink", width=style.VECTOR)
    c.polygon([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], fill=tint("series1", 0.75),
              color="ink", width=style.VECTOR)


@figure("t1-05-predict", size=(WIDE, 1.5), panels=2, share=True, alt=ALT)
def predict(a, b):
    for p, fill in ((a, METAL), (b, WOOD)):
        ph.ground(p, -0.1, 2.3, 0.0)
        p.point((-0.1, 1.25), color="white", r=0.1)
        p.rounded_rect(0.1, 0.02, 1.7, 0.24, 0.04, fill=fill, color="ink", width=style.VECTOR)
        cube(p, 0.6, 0.24)
    a.rounded_rect(1.7, 0.11, 2.25, 0.19, 0.03, fill="ink", color="ink", width=style.CTRL)
    for y, x0, x1 in ((0.09, 0.2, 1.2), (0.13, 0.5, 1.6), (0.18, 0.2, 0.9)):
        b.path([(x0, y), (x1, y)], color="series2", width=style.CONSTR)
    a.caption = "an aluminium pan"
    b.caption = "a wooden board"
