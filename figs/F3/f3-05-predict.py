"""F3, Chapter 5, fig:grd-predict. The contour map of the hill of the Predict, with the points A, B and C.

The hill of _f3_05.predict, h = 100 exp(-(x^2/600^2 + y^2/300^2)) m with x to the east and y to the north, drawn
as grey bands with contour lines every 20 m. The points A = (0, 250 m), B = (500 m, 0) and C = (60 m, 30 m) of
exr:grd-predict-check. At A three arrows of one length start: along the contour line (east), straight across it
(north, the way the water runs) and at 45 degrees to it. The figure does not say which arrow is the steepest way.
"""

import math

import numpy as np
from _f3_05 import PRED, level_label, predict, sample, shade

from phb.figlib import WIDE, figure, style

BOX = (-760.0, 760.0, -400.0, 400.0)
LEVELS = [20, 40, 60, 80]
GRID = sample(predict, BOX, 160)
L = 115.0                                   # m, the length of the arrows at A

# A and B have the same height, and C is near the top (exr:grd-predict-check)
assert abs(predict(*PRED["A"]) - 49.94) < 0.005 and abs(predict(*PRED["B"]) - 49.94) < 0.005
assert abs(predict(*PRED["C"]) - 98.02) < 0.005

ALT = ("A contour map of an oval hill, longer from west to east than from south to north, shaded in grey, darkest "
       "at the top in the middle. Four oval contour lines surround the top, 20 metres of height apart; they are "
       "closer together on the north and south sides than on the east and west sides. Point A is north of the top, "
       "between two lines. Point B is east of the top, at the same height as A. Point C is close to the top. At A "
       "three arrows start: one along the contour line to the east, one straight across it to the north, and one "
       "between them at an angle.")


@figure("f3-05-predict", size=(WIDE, 2.4), alt=ALT)
def predict_map(c):
    c.view(*BOX)
    lines = shade(c, GRID, LEVELS)
    for lev, near in ((20, (-560, -260)), (40, (-430, -200)), (60, (-300, -150)), (80, (-170, -90))):
        level_label(c, lines[lev], rf"{lev}\,\mathrm{{m}}", near)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CONSTR, closed=True)
    A = np.array(PRED["A"])
    for ang in (0.0, 45.0, 90.0):
        t = math.radians(ang)
        c.path([A, A + L * np.array([math.cos(t), math.sin(t)])], color="accent", width=style.CURVE, arrow="->")
    for name, pos in (("A", "below left"), ("B", "below right"), ("C", "below right")):
        c.point(PRED[name], color="ink", r=2.0)
        c.label(PRED[name], rf"\mathrm{{{name}}}", pos=pos, halo=True)
    c.path([(x1 - 60, y1 - 190), (x1 - 60, y1 - 90)], color="ink", width=style.VECTOR, arrow="->")
    c.label((x1 - 60, y1 - 90), r"\mathrm{N}", pos="above", size="footnotesize")
    c.path([(x1 - 260, y0 + 45), (x1 - 60, y0 + 45)], color="ink", width=style.VECTOR)
    for xe in (x1 - 260, x1 - 60):
        c.path([(xe, y0 + 30), (xe, y0 + 60)], color="ink", width=style.VECTOR)
    c.label((x1 - 160, y0 + 45), r"200\,\mathrm{m}", pos="above", size="footnotesize")
