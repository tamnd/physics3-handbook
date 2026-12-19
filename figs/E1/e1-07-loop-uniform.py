"""E1, Chapter 7, fig:mag-loop-uniform. A rectangular loop in a uniform field: no net force.

The current goes round against the turn of a clock: down the left side, right along the bottom, up the right side,
left along the top. (a) B = B x: the left side (-y) x x = +z, out of the page; the right side (+y) x x = -z, into
the page; the top and bottom are along B and feel nothing. (b) B = B z: each side gets I dl x z, outward.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_07 import dots, into, outof

W, H = 1.6, 1.1
ccw = {"left": np.array([0, -1.0, 0]), "right": np.array([0, 1.0, 0]),
       "top": np.array([-1.0, 0, 0]), "bottom": np.array([1.0, 0, 0])}
assert np.cross(ccw["left"], [1.0, 0, 0])[2] > 0 and np.cross(ccw["right"], [1.0, 0, 0])[2] < 0
assert np.cross(ccw["top"], [0, 0, 1.0])[1] > 0 and np.cross(ccw["left"], [0, 0, 1.0])[0] < 0

ALT = ("Two panels with the same rectangular loop and a current I round it against the turn of a clock. In the "
       "first, arrows of a field B point to the right in the plane of the loop. The top and bottom sides feel no "
       "force. The left side feels a force out of the page, shown by dots in circles, and the right side a force "
       "into the page, shown by crosses in circles. In the second, dots show a field out of the page, and four "
       "arrows from the middles of the sides point outward in the plane.")


def loop(c):
    x, y = W / 2, H / 2
    c.polygon([(-x, -y), (x, -y), (x, y), (-x, y)], color="ink", width=1.4)
    ph.current(c, (x, -y), (x, y), side=1, label="I")
    ph.current(c, (-x, y), (-x, -y), side=1, label=None)


@figure("e1-07-loop-uniform", size=(FULL * 0.95, 2.0), panels=2, share=True, alt=ALT)
def loops(a, b):
    for y in (-0.95, -0.3, 0.3, 0.95):
        a.arrow((-1.5, y), (1.5, y), color="accent", width=style.CTRL)
    a.label((1.5, 0.95), r"\mathbf{B}", pos="right", color="accent")
    loop(a)
    for y in (-0.3, 0.3):
        outof(a, (-W / 2 - 0.25, y), r=0.08, color="ink")
        into(a, (W / 2 + 0.25, y), r=0.08, color="ink")
    a.label((-W / 2 - 0.3, 0.0), r"\mathbf{F}", pos="left")
    a.label((W / 2 + 0.3, 0.0), r"\mathbf{F}", pos="right")
    a.caption = r"$\mathbf{B}$ in the plane"
    dots(b, -1.25, 1.25, -1.0, 1.0, step=0.5, r=0.9, skip=lambda x, y: abs(abs(x) - W / 2) < 0.12 or
         abs(abs(y) - H / 2) < 0.12 or (abs(y) < 0.15 and abs(x) > W / 2) or (abs(x) < 0.15 and abs(y) > H / 2))
    b.label((1.4, 1.0), r"\mathbf{B}", pos="right", color="accent")
    loop(b)
    for p, v in (((W / 2, 0), (0.45, 0)), ((-W / 2, 0), (-0.45, 0)), ((0, H / 2), (0, 0.45)),
                 ((0, -H / 2), (0, -0.45))):
        ph.force(b, p, v)
    b.label((W / 2 + 0.45, 0), r"\mathbf{F}", pos="above")
    b.caption = r"$\mathbf{B}$ out of the page"
