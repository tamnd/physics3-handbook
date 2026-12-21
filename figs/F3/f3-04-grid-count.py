"""F3, Chapter 4, fig:mul-grid-count. A double integral as a count of squares: the area and centre of a half disc.

A half disc of radius R = 10 cm (y >= 0) on squared paper. A square counts if its centre is inside, x^2 + y^2 < R^2.
(a) Squares of 2 cm: 40 squares count (grey), 160 cm^2, 1.9 percent more than the exact pi R^2/2 = 157.08 cm^2. (b)
Squares of 1 cm: 158 squares, 158 cm^2, 0.6 percent too much. The mean height of the centres of the counted squares is
the centre of mass of the count (accent cross): 4.30 cm and 4.26 cm; the exact one is 4R/(3 pi) = 4.244 cm (accent
dot, inside the open centre of the cross, as the two differ by less than 0.06 cm). Squares of 0.25 cm, not drawn, give
2512 squares, 157.0 cm^2 and 4.242 cm. All these numbers are counted here (asserted). The half disc is drawn solid.
"""

import math

import numpy as np

from phb.figlib import FILL, FULL, figure, style, tint

R = 10.0


def count(a: float) -> np.ndarray:
    """The centres of the squares of side a whose centres lie inside the half disc."""
    c = np.arange(-R + a / 2, R, a)
    x, y = np.meshgrid(c, c[c > 0])
    inside = x ** 2 + y ** 2 < R ** 2
    return np.stack([x[inside], y[inside]], axis=1)


EXACT_AREA = math.pi * R ** 2 / 2
EXACT_Y = 4 * R / (3 * math.pi)
C2, C1, CQ = count(2.0), count(1.0), count(0.25)
assert len(C2) == 40 and len(C1) == 158 and len(CQ) == 2512
assert round(EXACT_AREA, 2) == 157.08 and round(EXACT_Y, 3) == 4.244
assert round(100 * (len(C2) * 4 / EXACT_AREA - 1), 1) == 1.9 and round(100 * (len(C1) / EXACT_AREA - 1), 1) == 0.6
assert round(len(CQ) * 0.0625, 1) == 157.0
assert round(C2[:, 1].mean(), 2) == 4.30 and round(C1[:, 1].mean(), 2) == 4.26 and round(CQ[:, 1].mean(), 3) == 4.242

ALT = ("Two copies of a half disc of radius 10 centimetres, its straight edge at the bottom, drawn on squared paper. "
       "The squares whose centres lie inside the half disc are shaded grey. (a) Squares of 2 centimetres: 40 squares, "
       "160 square centimetres. Their staircase edge sticks out of the curve in some places and falls short in "
       "others. (b) Squares of 1 centimetre: 158 squares, 158 square centimetres; the staircase hugs the curve more "
       "closely. In each panel a cross marks the centre of the shaded squares, on the axis of symmetry at about 4.3 "
       "centimetres up, and a dot marks the exact centre of mass, 4.244 centimetres up, almost on the cross. A note "
       "under (a) gives the two heights, 4.30 and 4.244 centimetres, and a note under (b) gives the exact area, "
       "157.08 square centimetres.")


def paper(c, a: float, cells: np.ndarray):
    for x, y in cells:
        c.path([(x - a / 2, y - a / 2), (x + a / 2, y - a / 2), (x + a / 2, y + a / 2), (x - a / 2, y + a / 2)],
               color=None, closed=True, fill=tint("ink", 0.72), layer=FILL)
    for v in np.arange(-R, R + 1e-9, a):
        c.path([(v, 0), (v, R)], color="muted", width=style.GRID, layer=FILL)
    for v in np.arange(0, R + 1e-9, a):
        c.path([(-R, v), (R, v)], color="muted", width=style.GRID, layer=FILL)
    c.path([(R, 0), *[(R * math.cos(t), R * math.sin(t)) for t in np.linspace(0, math.pi, 121)], (R, 0)],
           color="ink", width=style.VECTOR)
    yc, s0, s1 = cells[:, 1].mean(), 0.22, 0.65
    assert abs(yc - EXACT_Y) < 0.06  # the dot sits in the open centre of the cross
    for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        c.segment((dx * s0, yc + dy * s0), (dx * s1, yc + dy * s1), color="accent", width=style.VECTOR)
    c.point((0, EXACT_Y), color="accent", r=1.5)


@figure("f3-04-grid-count", size=(FULL, 2.2), panels=2, share=True, alt=ALT)
def grid_count(a, b):
    paper(a, 2.0, C2)
    a.text((R, -0.4), "cross at 4.30 cm, dot at 4.244 cm", pos="below left")
    a.caption = "squares of 2 cm: 40 squares, 160 cm$^2$"
    paper(b, 1.0, C1)
    b.text((R, -0.4), "exact area 157.08 cm$^2$", pos="below left")
    b.caption = "squares of 1 cm: 158 squares, 158 cm$^2$"
