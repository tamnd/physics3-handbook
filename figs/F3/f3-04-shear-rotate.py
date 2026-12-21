"""F3, Chapter 4, fig:mul-shear-rotate. Three linear maps of the unit square with J = 1.

Each panel shows the unit square [0, 1]^2 and its inscribed circle of radius 0.5, dashed, and their images, the square
shaded grey. (a) The turn by 30 degrees about the origin, x = u cos 30 - v sin 30, y = u sin 30 + v cos 30.
(b) The shear x = u + 0.6 v, y = v: a parallelogram with the base 1 and the height 1, and the circle an ellipse.
(c) The stretch x = 2u, y = 0.5 v: a rectangle 2 by 0.5, and the circle an ellipse with the semi-axes 1 and 0.25.
For each map the determinant is 1, the area of the image of the square (shoelace) is 1 and the area of the image of
the circle (shoelace of 720 points) is pi/4 to 1e-4 (asserted); the stretch gives the semi-axes 1 and 0.25 (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

PHI, K = math.radians(30), 0.6
MAPS = (np.array([[math.cos(PHI), -math.sin(PHI)], [math.sin(PHI), math.cos(PHI)]]),
        np.array([[1.0, K], [0.0, 1.0]]),
        np.array([[2.0, 0.0], [0.0, 0.5]]))
SQUARE = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], dtype=float)
_t = np.linspace(0, 2 * math.pi, 720, endpoint=False)
CIRCLE = np.stack([0.5 + 0.5 * np.cos(_t), 0.5 + 0.5 * np.sin(_t)], axis=1)


def shoelace(p):
    return 0.5 * abs(np.dot(p[:, 0], np.roll(p[:, 1], -1)) - np.dot(p[:, 1], np.roll(p[:, 0], -1)))


for m in MAPS:
    assert abs(np.linalg.det(m) - 1) < 1e-12
    assert abs(shoelace(SQUARE @ m.T) - 1) < 1e-12
    assert abs(shoelace(CIRCLE @ m.T) - math.pi / 4) < 1e-4
_e = CIRCLE @ MAPS[2].T
assert abs(np.ptp(_e[:, 0]) / 2 - 1) < 1e-9 and abs(np.ptp(_e[:, 1]) / 2 - 0.25) < 1e-9
SHAPE = tint("ink", 0.8)

ALT = ("Three panels, each with a dashed unit square and the dashed circle inside it, and their images under a map, "
       "the image of the square shaded grey with the image of the circle drawn on it. (a) A turn by 30 degrees about "
       "the corner at the origin: the same square, tilted. (b) A shear with k = 0.6: the square leans to the right "
       "into a parallelogram with the same base and height, and the circle becomes a tilted ellipse. (c) A stretch "
       "by 2 along x and 0.5 along y: a flat rectangle 2 by 0.5, with an ellipse 2 wide and 0.5 high in it. Under "
       "each panel: J = 1, area 1.")


@figure("f3-04-shear-rotate", size=(FULL, 1.9), panels=3, ratios=(1.45, 1.7, 2.05), share=True, alt=ALT)
def maps(a, b, c):
    for cv, m, cap in zip((a, b, c), MAPS, ("a turn by $30^\\circ$", "a shear, $k = 0.6$",
                                           "a stretch by 2 and 0.5")):
        cv.polygon(SQUARE @ m.T, fill=SHAPE, color="ink", width=style.VECTOR)
        cv.path(CIRCLE @ m.T, color="ink", width=style.VECTOR, closed=True)
        cv.polygon(SQUARE, color="muted", width=style.CTRL, dash="dashed")
        cv.circle((0.5, 0.5), 0.5, color="muted", width=style.CTRL, dash="dashed")
        cv.point((0, 0), r=1.4)
        xs = np.concatenate([(SQUARE @ m.T)[:, 0], SQUARE[:, 0]])
        cv.text(((xs.min() + xs.max()) / 2, -0.1), "$J = 1$, area 1", pos="below")
        cv.view(xs.min() - 0.1, xs.max() + 0.1, -0.4, 1.4)
        cv.caption = cap
