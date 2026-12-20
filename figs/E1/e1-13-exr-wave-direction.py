"""E1, Chapter 13, fig:emw-exr-wave-direction. E and B of a plane wave at one point, for exr:emw-wave-direction.

(a) E up, B to the right: E x B is into the page. (b) E to the right, B out of the page: E x B is down. (c) E into
the page, B up: E x B is to the right. The answers are in solutions.md and are not drawn.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_13 import into, outof

UP, RIGHT, OUT, IN = (0, 1, 0), (1, 0, 0), (0, 0, 1), (0, 0, -1)
assert tuple(np.cross(UP, RIGHT)) == IN
assert tuple(np.cross(RIGHT, OUT)) == (0, -1, 0)
assert tuple(np.cross(IN, UP)) == RIGHT

ALT = ("Three panels, each with a point. In the first, an ink arrow E points up and an accent arrow B points to the "
       "right. In the second, an ink arrow E points to the right and an accent circle with a dot shows B out of the "
       "page. In the third, an ink circle with a cross shows E into the page and an accent arrow B points up.")


def frame(c):
    c.view(-1.1, 1.3, -0.9, 1.3)
    c.point((0, 0), r=1.5)


@figure("e1-13-exr-wave-direction", size=(FULL * 0.85, 1.6), panels=3, alt=ALT)
def wave_direction(a, b, c):
    frame(a)
    a.arrow((0, 0), (0, 1.0), color="ink", label="\\mathbf{E}", pos="left")
    a.arrow((0, 0), (1.0, 0), color="accent", label="\\mathbf{B}", pos="below")
    frame(b)
    b.arrow((0, 0), (1.0, 0), color="ink", label="\\mathbf{E}", pos="below")
    outof(b, (0, 0.6), r=0.16, color="accent")
    b.label((0.16, 0.6), "\\mathbf{B}", pos="right", color="accent")
    frame(c)
    into(c, (0.6, 0), r=0.16, color="ink")
    c.label((0.6, -0.16), "\\mathbf{E}", pos="below")
    c.arrow((0, 0), (0, 1.0), color="accent", label="\\mathbf{B}", pos="left")
