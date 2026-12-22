"""F4, Chapter 1, fig:anf-harmonic-pair. The level curves of the two parts of z^2 cross at right angles.

(a) The curves u = x^2 - y^2 = -3 to 3 (ink; u = 0 is the pair of diagonals) and v = 2xy = -3 to 3 (accent)
in the square |x|, |y| <= 2, computed by ph.contour, and the point Q where u = 1 and v = 1, at x = 1.09868 and
y = 0.45509 (asserted). (b) Near Q: the gradients grad u = (2x, -2y) and grad v = (2y, 2x) at Q, drawn at a tenth of
their size, have the same length 2|z| = 2.3784 and are at right angles (asserted), as the Cauchy-Riemann equations
give; each crosses its level curve at a right angle.
"""

import math

import numpy as np
from _f4_01 import zaxes

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

QX = math.sqrt((1 + math.sqrt(2)) / 2)
QY = 0.5 / QX
GU, GV = np.array([2 * QX, -2 * QY]), np.array([2 * QY, 2 * QX])
assert round(QX, 5) == 1.09868 and round(QY, 5) == 0.45509
assert abs(QX ** 2 - QY ** 2 - 1) < 1e-12 and abs(GU @ GV) < 1e-12
assert round(float(np.hypot(*GU)), 4) == round(float(np.hypot(*GV)), 4) == 2.3784
LEVELS = [-3, -2, -1, 0, 1, 2, 3]

ALT = ("(a) The square from minus 2 to 2 in x and y, filled with two families of hyperbolas. The dark ones, where x "
       "squared minus y squared is constant, open to the left and right and to the top and bottom, with the two "
       "diagonals among them. The coloured ones, where 2xy is constant, open into the four quadrants, with the two "
       "axes among them. A dot marks a point Q in the first quadrant where two of them cross. (b) A close view of "
       "Q: one dark and one coloured curve cross there, and two arrows of the same length, the gradients of the two "
       "functions, leave Q at a right angle to each other, each at a right angle to its own curve.")


def curves(c, box):
    for lev in LEVELS:
        for pts in ph.contour(lambda x, y: x * x - y * y, box, lev, n=120):
            c.path(pts, color="ink", width=style.CTRL)
        for pts in ph.contour(lambda x, y: 2 * x * y, box, lev, n=120):
            c.path(pts, color="accent", width=style.CTRL)


@figure("f4-01-harmonic-pair", size=(WIDE, 2.1), panels=2, share=False, alt=ALT)
def harmonic_pair(a, b):
    a.view(-2.3, 2.45, -2.3, 2.45)
    zaxes(a, -2.0, 2.0, -2.0, 2.0, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2])
    curves(a, (-2.0, 2.0, -2.0, 2.0))
    a.point((QX, QY), "Q", pos="above right", r=2.0)
    a.caption = "the two families"

    box = (QX - 0.35, QX + 0.35, QY - 0.3, QY + 0.35)
    b.view(*box)
    for pts in ph.contour(lambda x, y: x * x - y * y, box, 1, n=60):
        b.path(pts, color="ink", width=style.VECTOR)
    for pts in ph.contour(lambda x, y: 2 * x * y, box, 1, n=60):
        b.path(pts, color="accent", width=style.VECTOR)
    q = np.array([QX, QY])
    b.arrow(q, q + 0.1 * GU, color="ink", width=style.VECTOR, label="\\nabla u", pos="below right")
    b.arrow(q, q + 0.1 * GV, color="accent", width=style.VECTOR, label="\\nabla v", pos="above right")
    b.right_angle(q, q + GU, q + GV)
    b.point(q, "Q", pos="left", r=2.0)
    b.caption = "close to Q"
