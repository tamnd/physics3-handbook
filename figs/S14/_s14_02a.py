"""S14, Chapter 2, sections 1 to 3: the data and a drawing helper shared by the figures s14-02-... of fork A.

WALK_T, WALK_X: a walker in a corridor, made-up readings for the text (sec:vel-position). The origin is at the door and
the positive direction points to the window; the walker moves at a steady 0.8 m/s and passes the door at 3.75 s.

DOG_*: the dog of ex:vel-dog-trip and ex:vel-dog-average: from its owner at x = 0 it runs 30 m out to a ball in 6.0 s,
then 20 m back in 6.5 s, and stops at x = +10 m.
"""

import numpy as np

from phb.figlib import style

WALK_T = [0, 2, 4, 6, 8]
WALK_X = [-3.0, -1.4, 0.2, 1.8, 3.4]
WALK_V = 0.8
assert all(abs(x - (-3.0 + WALK_V * t)) < 1e-12 for t, x in zip(WALK_T, WALK_X))

DOG_START, DOG_TURN, DOG_END = 0.0, 30.0, 10.0
DOG_T_OUT, DOG_T_BACK = 6.0, 6.5


def open_arrow(c, p, q, color="accent", w: float = 0.05, head: float = 0.28, layer=None):
    """A velocity in the house style: an open arrow from p to q, an outline with a white inside. w is the half width
    of the shaft and head the length of the head, in the units of the drawing."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / np.hypot(*d)
    n = np.array([-u[1], u[0]])
    b = q - head * u
    pts = [p + w * n, b + w * n, b + 2.6 * w * n, q, b - 2.6 * w * n, b - w * n, p - w * n]
    kw = {} if layer is None else {"layer": layer}
    c.path(pts, color=color, width=style.CTRL, closed=True, fill="white", **kw)
