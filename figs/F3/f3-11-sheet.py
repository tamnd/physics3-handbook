"""F3, Chapter 11, fig:eig-sheet. The map A = [[2, 1], [1, 2]] of @eq:eig-sheet on a rubber sheet.

(a) The unit circle and eight unit vectors at 0, 22.5, ..., 157.5 degrees; the two at 45 and 135 degrees (accent) lie
on the lines y = x and y = -x. (b) The images: the circle goes to an ellipse with semi-axes 3 and 1 along those lines
(asserted from the eigenvalues), the six other vectors turn (each image makes an angle of at least 9 degrees with its
vector, asserted), and the two accent vectors go to 3 and 1 times themselves (asserted). The vectors before the map are
drawn faint in (b). The panels share one scale.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = np.array([[2.0, 1.0], [1.0, 2.0]])
ANGLES = [22.5 * k for k in range(8)]
VS = [np.array([math.cos(math.radians(t)), math.sin(math.radians(t))]) for t in ANGLES]
EIG = (45.0, 135.0)
LAM = np.linalg.eigvalsh(A)
assert np.allclose(LAM, (1.0, 3.0))
for t, v in zip(ANGLES, VS):
    w = A @ v
    turn = math.degrees(math.acos(np.clip(w @ v / np.linalg.norm(w), -1, 1)))
    if t in EIG:
        assert turn < 1e-6
    else:
        assert turn > 9.0, (t, turn)
assert np.allclose(A @ VS[2], 3 * VS[2]) and np.allclose(A @ VS[6], VS[6])

ALT = ("Two panels at one scale. (a) A circle of radius 1 with eight arrows from its centre to the circle, spread "
       "over half a turn; the two along the lines y equals x and y equals minus x are in the accent colour. (b) After "
       "the map the circle is an ellipse, three long along the line y equals x and one long along y equals minus x. "
       "Six of the arrows have turned towards the long axis. The two accent arrows stay on their lines: the one on "
       "y equals x is three times as long, and the one on y equals minus x keeps its length.")


def frame(c, r):
    c.path([(-r, 0), (r, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -r), (0, r)], color="muted", width=style.AXIS, arrow="->")
    c.path([(-2.3, -2.3), (2.3, 2.3)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(-1.6, 1.6), (1.6, -1.6)], color="muted", width=style.CONSTR, dash="dashed")


@figure("f3-11-sheet", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.0), alt=ALT)
def sheet(a, b):
    frame(a, 3.0)
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    for t, v in zip(ANGLES, VS):
        a.arrow((0, 0), v, color="accent" if t in EIG else "ink",
                width=style.CURVE if t in EIG else style.VECTOR)
    a.label((3.0, 0), "x", pos="below", gap=3)
    a.label((0, 3.0), "y", pos="left", gap=3)
    a.caption = "before the map"

    frame(b, 3.0)
    ph.ellipse(b, (0, 0), 3.0, 1.0, angle=45, color="ink", width=style.VECTOR)
    for t, v in zip(ANGLES, VS):
        b.arrow((0, 0), v, color="light", width=style.CTRL)
    for t, v in zip(ANGLES, VS):
        b.arrow((0, 0), A @ v, color="accent" if t in EIG else "ink",
                width=style.CURVE if t in EIG else style.VECTOR)
    b.label(A @ VS[2], r"3\mathbf{v}_1", pos="right", color="accent", gap=3)
    b.label(A @ VS[6], r"\mathbf{v}_2", pos="below left", color="accent", gap=3)
    b.label((3.0, 0), "x", pos="below", gap=3)
    b.label((0, 3.0), "y", pos="left", gap=3)
    b.caption = r"after the map $\mathsf{A}$"
