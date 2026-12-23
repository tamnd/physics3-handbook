"""S14, Chapter 12, fig:spr-box (03-spr-tension, ex:spr-box). A hand pulls a box of 5.0 kg (BOX_M of _s14_12a.py) along a
smooth, level floor with a light, level rope; the box speeds up at 2.0 m/s^2. (a) The scene, with an open arrow for the
acceleration. (b) The free-body diagram of the box, to one scale (K inches for each newton): the weight, 49 N, down;
the normal force of the floor, 49 N, up; the pull of the rope, 10 N, forward.
"""

import numpy as np

from _s14_02a import open_arrow
from _s14_09a import HAND
from _s14_12a import BOX_A, BOX_M, BOX_T, BOX_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (BOX_M, BOX_A, BOX_T) == (5.0, 2.0, 10.0)
del HAND

ALT = ("Two panels. (a) A box stands on a level floor. A rope tied to the middle of its right side runs level to the"
       " right, to a hand that holds it. An open arrow above the box points right, marked a. (b) Under the words on "
       "the box, a rectangle. From its middle a long arrow points down, marked F g equals 49 N, the weight. From its"
       " bottom face, a little left of the middle, an arrow of the same length points up, marked F N equals 49 N, "
       "the normal force of the floor. From the middle of its right side a short arrow points right, marked F T "
       "equals 10 N, the pull of the rope.")

K = 0.016                # inches for each newton


def hand(c, p):
    """A hand that holds a rope at p, seen from the side: a fist and a short forearm that goes up and right."""
    p = np.asarray(p, float)
    c.path([tuple(p + (0.05, 0.02)), tuple(p + (0.4, 0.22))], color="ink", width=2.4)
    c.circle(tuple(p + (0.03, 0.0)), 0.06, color="ink", width=style.CTRL, fill="muted!30")


@figure("s14-12-box", size=(5.25, 2.2), panels=2, ratios=(1.0, 1.1), alt=ALT)
def box_fig(a, b):
    ph.ground(a, -0.2, 2.3, 0.0)
    w, h = 0.7, 0.5
    box = ph.block(a, (0.45, h / 2), w, h)
    side = box.side("right")
    q = side + (0.95, 0.0)
    ph.rope(a, [tuple(side), tuple(q)])
    hand(a, q)
    open_arrow(a, (0.25, h + 0.22), (0.75, h + 0.22), color="ink", w=0.035, head=0.12)
    a.label((0.75, h + 0.22), "a", pos="right", gap=3)
    a.text((0.45, 0.0), "smooth floor", pos="below", gap=12)
    a.view(-0.2, 2.3, -0.4, 1.4)

    c = b
    c.text((0.0, 1.45), "on the box", pos="center")
    bw, bh = 0.4, 0.28
    y0 = 0.55
    bx = ph.block(c, (0.0, y0), bw, bh)
    mid = bx.center
    ph.force(c, mid, (0.0, -K * BOX_W), kind="weight")
    c.point(tuple(mid), r=1.6)
    c.label(tuple(mid + (0.0, -K * BOX_W)), r"F_g = 49\,\mathrm{N}", pos="right", gap=3, color="series1")
    bottom = bx.side("bottom") + (-0.08, 0.0)
    ph.force(c, bottom, (0.0, K * BOX_W), kind="normal")
    c.label(tuple(bottom + (0.0, K * BOX_W)), r"F_N = 49\,\mathrm{N}", pos="left", gap=3, color="series3")
    rs = bx.side("right")
    ph.force(c, rs, (K * BOX_T, 0.0), kind="tension")
    c.label(tuple(rs + (K * BOX_T, 0.0)), r"F_T = 10\,\mathrm{N}", pos="right", gap=3, color="series4")
    c.view(-1.0, 1.1, -0.3, 1.6)
