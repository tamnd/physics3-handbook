"""R1, Chapter 2, fig:pst-magnet-coil. The two cases at the start of Einstein's paper of 1905.

(a) The magnet moves toward the coil at v and the coil is at rest. (b) The coil moves toward the magnet at v and the
magnet is at rest. The meter on the coil shows the same deflection in both: only the relative motion counts.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

NEEDLE = 62.0                     # the angle of the needle from the horizontal, the same in both panels

ALT = ("Two panels side by side. In each a bar magnet with its north pole on the right faces a coil of wire whose two "
       "ends run to a meter below it. In the first panel an arrow v shows the magnet moving toward the coil, and "
       "the coil is at rest. In the second the coil moves toward the magnet at v and the magnet is at rest. The "
       "needle of the meter has the same deflection in both panels.")


def scene(c, moving: str):
    # the magnet, south pole on the left and north pole on the right
    c.polygon([(0.0, -0.18), (0.6, -0.18), (0.6, 0.18), (0.0, 0.18)], color="ink", width=ph.PART,
              fill=tint("muted", 0.7))
    c.polygon([(0.6, -0.18), (1.2, -0.18), (1.2, 0.18), (0.6, 0.18)], color="ink", width=ph.PART,
              fill=tint("accent", 0.55))
    c.label((0.3, 0.0), r"\mathrm{S}", pos="center")
    c.label((0.9, 0.0), r"\mathrm{N}", pos="center")
    # the coil
    xs = [1.9 + 0.14 * i for i in range(6)]
    for x in xs:
        ph.ellipse(c, (x, 0.0), 0.07, 0.36, color="ink", width=style.VECTOR)
    # the meter and its wires
    m = (2.25, -1.05)
    c.path([(xs[0], -0.36), (xs[0], -0.6), (m[0] - 0.36, -0.6), (m[0] - 0.36, m[1])], color="ink",
           width=style.CONSTR)
    c.path([(xs[-1], -0.36), (xs[-1], -0.6), (m[0] + 0.36, -0.6), (m[0] + 0.36, m[1])], color="ink",
           width=style.CONSTR)
    c.circle(m, 0.27, color="ink", width=ph.PART, fill="white")
    a = math.radians(NEEDLE)
    c.segment(m, (m[0] + 0.22 * math.cos(a), m[1] + 0.22 * math.sin(a)), color="accent", width=1.1)
    c.text((m[0] + 0.3, m[1]), "meter", pos="right", gap=4)
    # who moves
    if moving == "magnet":
        c.arrow((0.25, 0.55), (0.95, 0.55), color="accent", width=1.1)
        c.label((0.6, 0.55), "v", pos="above", color="accent")
        c.text((2.25, 0.36), "at rest", pos="above", gap=6)
    else:
        c.arrow((2.6, 0.62), (1.9, 0.62), color="accent", width=1.1)
        c.label((2.25, 0.62), "v", pos="above", color="accent")
        c.text((0.6, 0.18), "at rest", pos="above", gap=6)
    c.text((0.6, -0.18), "magnet", pos="below", gap=4)
    c.text((xs[-1] + 0.1, 0.0), "coil", pos="right", gap=3)


@figure("r1-02-magnet-coil", size=(FULL, 2.0), panels=2, cols=2, alt=ALT)
def magnet_coil(a, b):
    scene(a, "magnet")
    a.caption = "the magnet moves"
    scene(b, "coil")
    b.caption = "the coil moves"
