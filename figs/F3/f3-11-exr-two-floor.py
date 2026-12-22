"""F3, Chapter 11, fig:eig-exr-two-floor. A tower of two floors, exr:eig-two-floor.

Two floors (blocks m) on two columns, each storey of stiffness k, drawn upright with the shifts x1 and x2. K/k =
[[2, -1], [-1, 1]] has the eigenvalues (3 -+ sqrt 5)/2 = 1/phi^2 and phi^2, 0.382 and 2.618 (asserted), so with
m = 0.200 kg and k = 800 N/m the frequencies are 6.22 and 16.29 Hz (asserted), for the solution.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

KM = np.array([[2.0, -1.0], [-1.0, 1.0]])
PHI = (1 + math.sqrt(5)) / 2
LAM = np.linalg.eigvalsh(KM)
assert np.allclose(LAM, (1 / PHI ** 2, PHI ** 2)) and np.allclose(np.round(LAM, 3), (0.382, 2.618))
F = np.sqrt(LAM * 800 / 0.200) / (2 * math.pi)
assert np.allclose(np.round(F, 2), (6.22, 16.29))

ALT = ("A tower of two floors standing on the ground. Each floor is a block labelled m resting on two columns; "
       "each storey is labelled k. Arrows at each floor pointing right are labelled x1 and x2.")


@figure("f3-11-exr-two-floor", size=(3.2, 2.4), alt=ALT)
def exr_two_floor(c):
    H, W = 1.1, 1.2
    ph.ground(c, -1.1, 1.1, 0.0)
    for s in (-0.45, 0.45):
        c.path([(s, 0), (s, 2 * H)], color="ink", width=style.VECTOR)
    for j in (1, 2):
        ph.block(c, (0, j * H + 0.13), w=W, h=0.26)
        c.label((W / 2, j * H + 0.13), "m", pos="right", gap=3)
        c.arrow((-0.3, j * H + 0.42), (0.35, j * H + 0.42), color="accent", width=style.VECTOR)
        c.label((0.35, j * H + 0.42), f"x_{j}", pos="right", color="accent", gap=2)
        c.label((-0.45, (j - 0.5) * H), "k", pos="left", gap=3)
