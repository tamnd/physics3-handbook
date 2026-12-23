"""E3, Chapter 2, fig:rfr-opening. (a) A straw in a glass of water, seen from the side: each point under the water
seems raised to the apparent depth d/n (eq:rfr-apparent-depth, n = 1.333), so the straw seems broken at the surface.
(b) The beam of a pointer in a jet of water: it is reflected at the surface of the jet each time and follows the jet
to the sink. The jet is the parabola of a jet that leaves the hole horizontally. Not to scale.
"""

import numpy as np

from _e3_02 import N_WATER, W, ray, water
from phb.figlib import figure, style

ALT = ("Two drawings. (a) A glass of water with a straw leaning in it. Above the water the straw is straight; under "
       "the water it seems to lie higher and less steep than it is, so it looks broken at the surface. A dashed line "
       "shows where the straw is. (b) A plastic bottle of water with a hole near its bottom. A jet of water "
       "curves down from the hole to a sink. A laser pointer shines through the bottle into the jet, and the beam "
       "zigzags inside the curved jet, reflected at its surface each time, to a bright spot where the jet meets the "
       "sink.")

SURF = 2.6
S = np.array([1.9, SURF])
TOP = np.array([2.9, 4.6])
TIP = np.array([0.7, 0.35])
TIP_SEEN = np.array([TIP[0], SURF - (SURF - TIP[1]) / N_WATER])
assert TIP_SEEN[1] > TIP[1]

HOLE = np.array([1.6, 0.8])
K = 0.55


def jet(x):
    return HOLE[1] - K * (x - HOLE[0]) ** 2


@figure("e3-02-opening", size=(W(1.0), 2.3), panels=2, alt=ALT)
def opening(a, b):
    a.view(-0.6, 3.6, -0.3, 4.9)
    water(a, 0.0, 3.0, 0.0, SURF)
    a.polyline([(0.0, 4.0), (0.0, 0.0), (3.0, 0.0), (3.0, 4.0)], color="ink", width=style.VECTOR)
    a.segment(TOP, S, color="ink", width=3.2)
    a.segment(S, TIP_SEEN, color="ink", width=3.2)
    a.segment(S, TIP, color="muted", width=style.CTRL, dash="dashed")
    a.text((3.0, 0.0), "water", pos="above left")
    a.text(S + 0.55 * (TIP_SEEN - S), "seen", pos="left")
    a.text(S + 0.71 * (TIP - S), "true", pos="right")
    a.caption = "a straw in water"

    b.view(-1.6, 4.6, -1.9, 3.9)
    water(b, 0.0, HOLE[0], 0.0, 3.0)
    b.polyline([(0.2, 3.6), (0.0, 3.3), (0.0, 0.0), (HOLE[0], 0.0), (HOLE[0], HOLE[1] - 0.08)], color="ink",
               width=style.VECTOR)
    b.polyline([(HOLE[0], HOLE[1] + 0.08), (HOLE[0], 3.3), (1.4, 3.6)], color="ink", width=style.VECTOR)
    xe = HOLE[0] + np.sqrt((HOLE[1] + 1.5) / K)
    xs = np.linspace(HOLE[0], xe, 80)
    w = 0.08
    up = np.stack([xs, jet(xs) + w], 1)
    lo = np.stack([xs, jet(xs) - w], 1)
    b.region(np.concatenate([up, lo[::-1]]), color="accent", k=0.8)
    b.path(up, color="accent", width=style.CONSTR)
    b.path(lo, color="accent", width=style.CONSTR)
    b.polygon([(-1.4, HOLE[1] - 0.12), (-0.5, HOLE[1] - 0.12), (-0.5, HOLE[1] + 0.12), (-1.4, HOLE[1] + 0.12)],
              fill="white", color="ink", width=style.VECTOR)
    b.segment((-0.5, HOLE[1]), HOLE, color="accent", width=style.VECTOR)
    zx = np.linspace(HOLE[0], xe - 0.05, 7)
    zz = [(x, jet(x) + (w * 0.8 if i % 2 else -w * 0.8)) for i, x in enumerate(zx)]
    b.polyline([HOLE] + zz[1:], color="accent", width=style.VECTOR)
    b.segment((HOLE[0] + 0.6, -1.5), (4.4, -1.5), color="ink", width=style.VECTOR)
    b.point((xe, -1.5), r=3.0, color="accent")
    b.text((-0.95, HOLE[1] + 0.12), "pointer", pos="above")
    b.text((0.8, 3.0), "bottle", pos="above")
    b.text((xe - 0.9, jet(xe - 0.9)), "jet", pos="above right")
    b.text((4.4, -1.5), "sink", pos="below left")
    b.caption = "a beam in a jet of water"
