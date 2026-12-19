"""E1, Chapter 10, fig:far-rod-rails. A rod slides on two rails joined by a resistor, in a uniform field into the page.

Top view, not to scale. The rails are l apart; the rod is at the distance x from the resistor and moves to the right
at v. The circuit (rod, rails, resistor) encloses the area l x (shaded), which grows at the rate l v, so the flux
B l x grows at B l v and the emf is B l v. The current flows up in the rod, left along the upper rail, down through R
and right along the lower rail: with B into the page, v x B points up the rod. The field pushes on the current in the
rod with I l x B, which points to the left, against v (Lenz's rule).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_10 import b_grid

ELL = 1.6           # the spacing of the rails in the drawing
X = 3.0             # the place of the rod
XEND = 5.0          # the ends of the rails
STEP = 0.4

# the directions: v along +x, B along -z, the force on a positive charge q v x B points up the rod (+y), and the force
# on the current in the rod, I l x B with l up the rod, points along -x
V, B = np.array([1.0, 0, 0]), np.array([0, 0, -1.0])
assert np.allclose(np.cross(V, B), [0, 1, 0])
assert np.allclose(np.cross([0, 1, 0], B), [-1, 0, 0])
# the area l x grows at l v: d(l x)/dt = l v for x = x0 + v t
assert abs((ELL * (X + 1e-6) - ELL * X) / 1e-6 - ELL) < 1e-6

ALT = ("A top view of two horizontal rails joined at the left end by a resistor R. A vertical rod lies across the "
       "rails and moves to the right at the speed v. Crosses show a uniform field into the page, and the area of "
       "the circuit between the resistor and the rod is shaded. Current arrows go up the rod, left along the upper "
       "rail, down through the resistor and right along the lower rail. A force F on the rod points to the left. "
       "The rail spacing is marked l and the distance from the resistor to the rod x.")


def busy(x, y):
    """The places where a cross would lie on a part or a label."""
    if abs(y) < 0.2 or abs(y - ELL) < 0.2:                # the rails
        return True
    if abs(x - X) < 0.3:                                   # the rod
        return True
    if x < 0.3:                                            # the resistor
        return True
    if 0.3 < y < 0.75 and 2.0 < x < 3.0:                   # the force and its label
        return True
    if 0.95 < y < 1.45 and 3.0 < x < 4.2:                  # the speed and its label
        return True
    if 0.6 < y < 1.05 and 2.3 < x < 3.0:                   # the current in the rod and its label
        return True
    return False


@figure("e1-10-rod-rails", size=(FULL, 2.8), alt=ALT)
def rod_rails(c):
    c.region([(0, 0), (X, 0), (X, ELL), (0, ELL)], color="muted", k=0.9)
    b_grid(c, 0.4, XEND - 0.2, -0.4, ELL + 0.4, STEP, sign=-1, skip=busy)
    c.label((0.4 + 3 * STEP, ELL + 0.4), r"\mathbf{B}", pos="above right", color="accent", gap=4)
    for y in (0.0, ELL):
        c.path([(0, y), (XEND, y)], color="muted", width=3.0)
    ph.resistor(c, (0, ELL), (0, 0), "R", size=0.5, side=-1)
    c.path([(X, -0.15), (X, ELL + 0.15)], color="ink", width=2.6)
    # the current round the circuit
    ph.current(c, (X, 0), (X, ELL), "I", color="ink", t=0.5, side=1)
    ph.current(c, (X, ELL), (0, ELL), None, color="ink", t=0.5, side=-1)
    ph.current(c, (0, ELL), (0, 0), None, color="ink", t=0.15, side=-1)
    ph.current(c, (0, 0), (X, 0), None, color="ink", t=0.5, side=-1)
    # the speed of the rod and the force on it
    c.arrow((X + 0.05, 1.2), (X + 0.9, 1.2), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    c.arrow((X - 0.05, 0.5), (X - 0.85, 0.5), color="ink", width=style.VECTOR, label=r"\mathbf{F}", pos="above")
    # the lengths
    ph.dimension(c, (XEND + 0.3, 0), (XEND + 0.3, ELL), r"\ell")
    ph.dimension(c, (0, -0.8), (X, -0.8), "x")
