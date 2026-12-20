"""E1, Chapter 9, fig:mmt-mis-cut. (a) A bar magnet along x, magnetized to the right (north end on the right), seen
from the side. Its bound current K = M x n is out of the page on the top face and into the page on the bottom face
(dot and cross in a circle, the house style). (b) The same magnet cut in two and pulled apart a little: each half
has the bound current on its own side and its own N and S ends; the new ends face each other, N on S, and the halves
attract. A sketch, not to scale."""

import numpy as np
from _e1_09 import into, magnet_h, outof

from phb.figlib import WIDE, figure, style

ALT = ("(a) A bar magnet lying along the page, south end at the left and north end at the right, with dots in "
       "circles along its top face and crosses in circles along its bottom face. (b) The same magnet cut in two "
       "halves with a small space between them. Each half has its own south end at the left and north end at the "
       "right, and its own dots on top and crosses below. Two arrows show that the halves pull each other together.")

K_ARROW = (1, 0)   # the direction of M
TOP, BOT = (0, 1), (0, -1)
assert np.cross(np.array([*K_ARROW, 0]), np.array([*TOP, 0]))[2] > 0     # out of the page on top
assert np.cross(np.array([*K_ARROW, 0]), np.array([*BOT, 0]))[2] < 0     # into the page below


def currents(c, x0, x1, y0, y1, n):
    for x in np.linspace(x0 + 0.2, x1 - 0.2, n):
        outof(c, (x, y1))
        into(c, (x, y0))


@figure("e1-09-mis-cut", size=(WIDE, 1.5), panels=2, alt=ALT)
def mis_cut(a, b):
    a.view(-2.3, 2.3, -0.9, 0.9)
    magnet_h(a, -2.0, -0.35, 2.0, 0.35, north_right=True)
    currents(a, -2.0, 2.0, -0.35, 0.35, 7)
    a.caption = "one magnet"

    b.view(-2.3, 2.3, -0.9, 0.9)
    for x0, x1 in ((-2.0, -0.12), (0.12, 2.0)):
        magnet_h(b, x0, -0.35, x1, 0.35, north_right=True)
        currents(b, x0, x1, -0.35, 0.35, 4)
    b.arrow((-0.9, -0.7), (-0.3, -0.7), color="ink", width=style.VECTOR)
    b.arrow((0.9, -0.7), (0.3, -0.7), color="ink", width=style.VECTOR)
    b.text((0, -0.72), "pull", pos="below", color="mutedtext")
    b.caption = "cut in two"
