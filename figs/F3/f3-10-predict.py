"""F3, Chapter 10, fig:mtx-predict. A flag under a quarter turn and a stretch, in the two orders.

The flag has its pole from (0, 0) to (0, 2) and its cloth to the right, the square from (0, 1) to (1, 2). R is the
quarter turn anticlockwise and S doubles each x. (b) is S R (first R, then S) and (c) is R S (first S, then R). The
top of the pole goes to (-4, 0) in (b) and to (-2, 0) in (c), so the two flags differ (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style

R = np.array([[0, -1], [1, 0]])
S = np.array([[2, 0], [0, 1]])
POLE = np.array([[0, 0], [0, 2]])
CLOTH = np.array([[0, 1], [1, 1], [1, 2], [0, 2]])
assert np.array_equal(S @ R @ POLE[1], (-4, 0)) and np.array_equal(R @ S @ POLE[1], (-2, 0))
assert np.array_equal(S @ R, [[0, -2], [1, 0]]) and np.array_equal(R @ S, [[0, -1], [2, 0]])

ALT = ("Three small panels on the same axes. (a) A flag at the origin: a pole straight up from the origin to the "
       "height 2, with a square cloth on its right side at the top. (b) The flag after the quarter turn R and "
       "then the stretch S: the pole lies along the negative x axis, 4 long, and the cloth is a flat rectangle "
       "above its far end. (c) The flag after the stretch S and then the quarter turn R: the pole lies along the "
       "negative x axis, 2 long, and the cloth is a tall rectangle above its far end. The two flags differ.")


def flag(c, M, caption):
    c.axes(-4.6, 1.6, -0.6, 2.6, xticks=(-4, -2, 0), yticks=(0, 2), over=0.3)
    pole, cloth = POLE @ M.T, CLOTH @ M.T
    c.region(cloth, color="accent", k=0.6, edge="accent", width=style.VECTOR)
    c.path(pole, color="ink", width=style.CURVE + 0.4)
    c.point(pole[1], color="ink")
    c.caption = caption


@figure("f3-10-predict", size=(FULL, 1.25), panels=3, alt=ALT)
def predict(a, b, c):
    flag(a, np.eye(2), "the flag")
    flag(b, S @ R, r"first $\mathsf{R}$, then $\mathsf{S}$")
    flag(c, R @ S, r"first $\mathsf{S}$, then $\mathsf{R}$")
