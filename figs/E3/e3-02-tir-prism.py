"""E3, Chapter 2, fig:rfr-tir-prism. A 45-90-45 glass prism (n = 1.52, critical angle 41.1 degrees, asserted).
(a) A ray enters a short face along its normal, meets the long face at 45 degrees and is turned by 90 degrees.
(b) The prism turned: the ray enters the long face, meets each short face at 45 degrees and goes back antiparallel
(asserted), displaced sideways.
"""

import math

import numpy as np

from _e3_02 import N_GLASS, W, glass, mark, ray
from phb.figlib import figure, style

TC = math.degrees(math.asin(1 / N_GLASS))
assert round(TC, 1) == 41.1 and TC < 45.0

ALT = ("Two drawings of a glass prism whose section is a right-angled triangle with two angles of 45 degrees. (a) A "
       "ray comes in from the left, enters the vertical short face without bending, meets the long sloping face at "
       "45 degrees from its normal, is totally reflected, and leaves downwards through the bottom face, turned by 90 "
       "degrees. (b) The prism turned so that its long face is vertical on the left. A ray enters the long face, is "
       "reflected at the upper short face down to the lower short face, is reflected again, and goes back out to the "
       "left, parallel to the incoming ray and below it.")


def edge(c, pts):
    c.polygon(pts, color="ink", width=style.VECTOR)


@figure("e3-02-tir-prism", size=(W(0.9), 2.2), panels=2, alt=ALT)
def tir_prism(a, b):
    a.view(-1.5, 2.6, -1.6, 2.4)
    P = [(0.0, 0.0), (2.0, 0.0), (0.0, 2.0)]
    glass(a, P)
    edge(a, P)
    h = np.array([1.3, 0.7])
    assert abs(h.sum() - 2.0) < 1e-12
    ray(a, (-1.3, 0.7), (0.0, 0.7), width=style.VECTOR)
    ray(a, (0.0, 0.7), h, width=style.VECTOR, at=0.6)
    ray(a, h, (1.3, 0.0), width=style.VECTOR)
    ray(a, (1.3, 0.0), (1.3, -1.4), width=style.VECTOR)
    nrm = np.array([1.0, 1.0]) / math.sqrt(2.0)
    a.segment(h - 0.75 * nrm, h + 0.75 * nrm, color="muted", width=style.CTRL, dash="dashed")
    mark(a, h, h - nrm, (0.0, 0.7), r"45^\circ", r=26)
    a.caption = r"a turn by $90^\circ$"

    b.view(-1.9, 2.2, -2.0, 2.0)
    Q = [(0.0, -1.5), (1.5, 0.0), (0.0, 1.5)]
    glass(b, Q)
    edge(b, Q)
    y = 0.75
    h1 = np.array([1.5 - y, y])
    h2 = np.array([1.5 - y, -y])
    ray(b, (-1.6, y), (0.0, y), width=style.VECTOR)
    ray(b, (0.0, y), h1, width=style.VECTOR)
    ray(b, h1, h2, width=style.VECTOR)
    ray(b, h2, (0.0, -y), width=style.VECTOR)
    ray(b, (0.0, -y), (-1.6, -y), width=style.VECTOR)
    n1 = np.array([1.0, 1.0]) / math.sqrt(2.0)
    b.segment(h1 - 0.6 * n1, h1 + 0.6 * n1, color="muted", width=style.CTRL, dash="dashed")
    mark(b, h1, h1 - n1, (0.0, y), r=15)
    b.label((0.45, 0.1), r"45^\circ", pos="center")
    b.caption = r"a turn by $180^\circ$"
