"""F3, Chapter 10, fig:mtx-condition. The condition number as the shape of an ellipse.

A = [[1, 0.8], [0.8, 1]] has the eigenvalues 1.8 and 0.2 on the directions (1, 1) and (1, -1). (a) The circle of the
changes db of size 1. (b) Their images dx = A^-1 db make an ellipse with the half axes 1/0.2 = 5.0 along (1, -1) and
1/1.8 = 0.556 along (1, 1), so kappa = 9 (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = np.array([[1, 0.8], [0.8, 1]])
AI = np.linalg.inv(A)
S = np.linalg.svd(AI, compute_uv=False)
assert np.allclose(S, (5.0, 1 / 1.8)) and abs(np.linalg.cond(A) - 9) < 1e-9
D1, D2 = np.array([1, 1]) / math.sqrt(2), np.array([1, -1]) / math.sqrt(2)
assert np.allclose(AI @ D1, D1 / 1.8) and np.allclose(AI @ D2, 5 * D2)
T = np.linspace(0, 2 * math.pi, 181)
CIRCLE = np.stack([np.cos(T), np.sin(T)], axis=1)
ELLIPSE = CIRCLE @ AI.T

ALT = ("Two panels. (a) A circle of radius 1 about the origin, the changes delta b of the data, with two arrows "
       "of length 1: one up and to the right at 45 degrees, in ink, and one down and to the right, in the accent "
       "colour. (b) A long thin ellipse about the origin, tilted down to the right, the changes delta x of the "
       "answer. The accent arrow has grown to the length 5.0 along the long axis, and the ink arrow has shrunk "
       "to 0.56 along the short axis.")


@figure("f3-10-condition", size=(FULL, 2.3), panels=2, ratios=(0.6, 1.0), share=False, alt=ALT)
def condition(a, b):
    a.axes(-1.5, 1.5, -1.5, 1.5, xlabel=r"\delta b_1", ylabel=r"\delta b_2", xticks=(), yticks=(),
           over=0.3)
    a.path(CIRCLE, color="ink", width=style.CURVE, closed=True)
    a.arrow((0, 0), D1, label="1", at=0.6, pos="above left")
    a.arrow((0, 0), D2, color="accent", width=style.CURVE, label="1", at=0.6, pos="below left")
    a.caption = r"the changes $\delta\mathbf{b}$"

    b.axes(-4.2, 4.2, -4.2, 4.2, xlabel=r"\delta x_1", ylabel=r"\delta x_2", xticks=(-2, 2),
           yticks=(-2, 2), over=0.3)
    ph.ellipse(b, (0, 0), 5.0, 1 / 1.8, angle=-45, color="ink", width=style.CURVE)
    b.arrow((0, 0), 5 * D2, color="accent", width=style.CURVE, label="5.0", pos="below right")
    b.arrow((0, 0), D1 / 1.8)
    b.label((1.0, 0.9), "0.56", pos="right")
    b.caption = r"the changes $\delta\mathbf{x}$"
