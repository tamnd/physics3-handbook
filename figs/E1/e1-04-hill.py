"""E1, Chapter 4, fig:pot-hill. A contour map of a hill and of the potential of +q and -q, with the arrows of minus
the gradient.

(a) The hill h(x, y) = exp(-((x - 0.4)^2 + y^2)/1.2) + 0.6 exp(-((x + 1.3)^2 + (y - 0.5)^2)/0.5), contour lines at
h = 0.1, 0.2, ..., 0.9, and the arrows of -grad h (where water runs) on a grid. (b) The charges +1 at (1, 0) and -1
at (-1, 0) with k = 1: the equipotentials V = 0, +-0.15, +-0.3, +-0.5, +-0.8, +-1.3, and the arrows of E = -grad V on a
grid, with their lengths cut at a cap near the charges. In both panels the arrows are computed by central
differences of the function, so they cross the contour lines at right angles by construction, and an assert checks it.
"""

import math

import numpy as np
from _e1_04 import arrow_grid, grad

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BOX = (-2.6, 2.6, -1.9, 1.9)


def hill(x, y):
    return math.exp(-((x - 0.4) ** 2 + y**2) / 1.2) + 0.6 * math.exp(-((x + 1.3) ** 2 + (y - 0.5) ** 2) / 0.5)


CH = [(1.0, (1.0, 0.0)), (-1.0, (-1.0, 0.0))]


def V(x, y):
    return ph.potential_at(CH, (x, y))


def E(x, y):
    return ph.field_at(CH, (x, y))


# the field is minus the gradient of the potential (central differences against Coulomb's law)
assert np.allclose(-grad(V, 0.3, 0.8), E(0.3, 0.8), rtol=1e-5)
GRID_X = np.arange(-2.25, 2.3, 0.5)
GRID_Y = np.arange(-1.5, 1.6, 0.5)

ALT = ("Two contour maps. The first is a hill with two tops, a high one in the middle and a lower one to the upper "
       "left, drawn with dashed contour lines; small arrows on a grid point downhill, across the lines at right "
       "angles, and are longest where the lines are close together. The second is the potential of a positive "
       "charge on the right and a negative charge on the left, in the same style: the arrows of the field point "
       "away from the positive charge and toward the negative one, across the dashed equipotentials.")


@figure("e1-04-hill", size=(FULL, 2.2), panels=2, alt=ALT)
def hill_map(a, b):
    a.view(*BOX)
    for lev in np.arange(0.1, 0.95, 0.1):
        for pts in ph.contour(hill, BOX, float(lev), n=150):
            a.path(pts, color="muted", width=style.CTRL, dash="dashed")
    arrow_grid(a, lambda x, y: -grad(hill, x, y), GRID_X, GRID_Y, scale=0.42, cap=0.42, least=0.1)
    a.caption = r"a hill, $h(x, y)$"

    b.view(*BOX)
    ph.equipotentials(b, CH, [0.0, 0.15, -0.15, 0.3, -0.3, 0.5, -0.5, 0.8, -0.8, 1.3, -1.3], box=BOX, n=180)
    arrow_grid(b, E, GRID_X, GRID_Y, scale=0.3, cap=0.42, least=0.1,
               skip=lambda x, y: min(math.hypot(x - 1, y), math.hypot(x + 1, y)) < 0.3)
    ph.charge(b, (1.0, 0.0), 1.0, r=0.15)
    ph.charge(b, (-1.0, 0.0), -1.0, r=0.15)
    b.caption = r"the potential of $+q$ and $-q$"
