"""E3, Chapter 4, fig:opi-exr-bifocal (exercise exr:opi-bifocal). Lengths in mm, not to scale. The drawn eye of _e3_04
faces left, and a bifocal lens stands 12 mm in front of it: the upper part, and a segment of a different power below
y = SEG. The ray from far objects comes in along the axis through the upper part; the ray from a page, drawn 80 mm
away along the line 35 degrees below the axis (it is 0.25 m), comes in to the pupil through the lower part
(asserted). Both parts are drawn as plain glass with the same flat faces, so the figure gives away neither the sign
nor the size of the powers asked for in the exercise.
"""

import math

import numpy as np

from _e3_04 import IRIS_X, W, eye, glass, leader, ray
from phb.figlib import figure, style

XL = -12.0                   # the bifocal lens
TL = 2.4                     # its thickness
TOP, BOT, SEG = 19.0, -19.0, -4.0
GAZE = 35.0                  # degrees below the axis
D_PAGE = 80.0                # the drawn distance of the page from the pupil
PUPIL = np.array([IRIS_X, 0.0])
U = np.array([-math.cos(math.radians(GAZE)), -math.sin(math.radians(GAZE))])
PAGE = PUPIL + D_PAGE * U
Y_AT_LENS = PUPIL[1] + (XL - PUPIL[0]) / U[0] * U[1]
assert BOT < Y_AT_LENS < SEG < 0.0

ALT = ("A bifocal lens in front of an eye, seen from the side, not to scale. The eye looks straight ahead at far "
       "objects through the upper part of the lens. It looks down at a page 0.25 metres away through the lower part, "
       "a separate segment with a different power.")


@figure("e3-04-exr-bifocal", size=(W(0.7), 2.5), alt=ALT)
def bifocal(c):
    eye(c)
    # the lens: the upper part and the lower segment
    x0, x1 = XL - TL / 2, XL + TL / 2
    glass(c, [(x0, SEG), (x1, SEG), (x1, TOP), (x0, TOP)], k=0.8)
    glass(c, [(x0, BOT), (x1, BOT), (x1, SEG), (x0, SEG)], k=0.6)
    c.polygon([(x0, BOT), (x1, BOT), (x1, TOP), (x0, TOP)], color="ink", width=style.VECTOR)
    c.segment((x0, SEG), (x1, SEG), color="ink", width=style.VECTOR)
    # the ray from far objects and the ray from the page
    ray(c, (-72.0, 0.0), (0.0, 0.0), width=style.VECTOR, at=0.45)
    c.text((-72.0, 0.0), "far objects", pos="above right")
    ray(c, PAGE, PUPIL + 3.0 * U, width=style.VECTOR, at=0.45)
    side = np.array([-U[1], U[0]])
    c.segment(PAGE - 14.0 * side, PAGE + 14.0 * side, color="ink", width=2.2)
    c.text(PAGE - 14.0 * side, "page", pos="left")
    c.label(PUPIL + 0.6 * D_PAGE * U, r"0.25\ \mathrm{m}", pos="below right")
    leader(c, (XL + TL / 2, 12.0), (2.0, 21.0), "upper part", "right")
    leader(c, (XL + TL / 2, -14.0), (2.0, -21.0), "lower part", "right")
