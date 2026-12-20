"""F3, Chapter 1, fig:vec-right-hand. The right-hand rule, and a right-handed set of axes.

(a) a = (1.2, 0, 0) and b = (0.35, 1.0, 0) lie in the horizontal plane; a x b = (0, 0, 1.2) points up (asserted). The
hand is drawn as a sketch: three curved strokes, the fingers, start along a and curl counterclockwise (seen from
above) round the axis of a x b, past b; the thumb is the arrow a x b. (b) The unit vectors of the axes, with the curl
from x-hat to y-hat about z-hat. Both panels use one camera.
"""

import math

import numpy as np

from phb.figlib import figure, style

A = np.array([1.2, 0.0, 0.0])
B = np.array([0.35, 1.0, 0.0])
AXB = np.cross(A, B)
assert np.allclose(AXB, (0, 0, 1.2))
assert np.allclose(np.cross((1, 0, 0), (0, 1, 0)), (0, 0, 1))

ALT = ("(a) Two arrows a and b from one point in a horizontal plane, and an arrow a cross b straight up from the same "
       "point. Three curved strokes, the fingers of a right hand, start along a and curl round the upright arrow "
       "toward b; the upright arrow is the thumb. (b) Three axes from one point, x hat, y hat and z hat, with a "
       "curved arrow from x hat to y hat round z hat.")


def curl(c, r, z, a0, a1, arrow=""):
    t = np.radians(np.linspace(a0, a1, 50))
    c.path([(r * math.cos(s), r * math.sin(s), z) for s in t], color="ink", width=style.VECTOR, arrow=arrow)


@figure("f3-01-right-hand", size=(4.6, 2.3), panels=2, share=True, view=(35, 20), alt=ALT)
def hand(a, b):
    a.arrow3((0, 0, 0), A, label="\\mathbf{a}", pos="below")
    a.arrow3((0, 0, 0), B, label="\\mathbf{b}", pos="below right")
    phib = math.degrees(math.atan2(B[1], B[0]))
    for k, z in enumerate((0.12, 0.26, 0.40)):
        curl(a, 0.42 - 0.03 * k, z, 0, phib + 40, arrow="->" if k == 2 else "")
    a.arrow3((0, 0, 0), AXB, color="accent", width=style.CURVE, label="\\mathbf{a}\\times\\mathbf{b}", pos="above")
    a.text((0.42, 0, 0.26), "fingers", pos="left", color="mutedtext")
    a.text(0.75 * AXB, "thumb", pos="right", color="mutedtext")
    a.caption = "the right-hand rule"

    for e, name in (((1, 0, 0), "\\hat{\\mathbf{x}}"), ((0, 1, 0), "\\hat{\\mathbf{y}}")):
        b.arrow3((0, 0, 0), e, label=name, pos="below")
    b.arrow3((0, 0, 0), (0, 0, 1.2), color="accent", width=style.CURVE, label="\\hat{\\mathbf{z}}", pos="above")
    curl(b, 0.42, 0.0, 10, 80, arrow="->")
    b.label((0, 0, 1.2), "\\hat{\\mathbf{x}}\\times\\hat{\\mathbf{y}} = \\hat{\\mathbf{z}}", pos="right", gap=14)
    b.caption = "a right-handed set"
