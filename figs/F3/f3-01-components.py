"""F3, Chapter 1, fig:vec-components. A vector a = 3 at theta = 35 degrees and its components a_x and a_y.

a_x = 2.457 and a_y = 1.721 (asserted). The component a_x lies on the x axis, and a_y goes up from its tip to the tip
of a, so the three make a right triangle; the dashed lines carry a_y to the y axis. The unit vectors x-hat and y-hat
are drawn at the right, at the scale of a.
"""

import math

import numpy as np

from phb.figlib import figure, style

TH = 35.0
AV = 3.0 * np.array([math.cos(math.radians(TH)), math.sin(math.radians(TH))])
assert abs(AV[0] - 2.457) < 1e-3 and abs(AV[1] - 1.721) < 1e-3

ALT = ("Axes x and y. An arrow a from the origin up to the right, at the angle theta to the x axis. Along the x axis, "
       "an arrow a x from the origin to below the tip of a; from there an arrow a y straight up to the tip of a. A "
       "dashed line goes from the tip of a across to the y axis, where a y is marked. At the right, two short "
       "arrows x hat and y hat, along x and along y, are marked length 1.")


@figure("f3-01-components", size=(4.0, 2.3), alt=ALT)
def comps(c):
    c.axes(-0.3, 3.0, -0.3, 2.2, xticks=(), yticks=())
    c.arrow((0, 0), (AV[0], 0), label="a_x", at=0.6, pos="below")
    c.arrow((AV[0], 0), AV, label="a_y", at=0.5, pos="right")
    c.helper(AV, (0, AV[1]))
    c.label((0, AV[1]), "a_y", pos="left")
    c.arrow((0, 0), AV, color="accent", width=style.CURVE, label="\\mathbf{a}", at=0.55, pos="above left")
    c.angle((0, 0), (1, 0), AV, label="\\theta", r=22)
    c.right_angle((AV[0], 0), (0, 0), AV)
    o = np.array([3.5, 0.2])
    c.arrow(o, o + (1.0, 0), width=1.3, label="\\hat{\\mathbf{x}}", at=0.5, pos="below")
    c.arrow(o, o + (0, 1.0), width=1.3, label="\\hat{\\mathbf{y}}", at=0.5, pos="left")
    c.text(o + (0.5, 1.25), "length 1", size="footnotesize", color="mutedtext")
