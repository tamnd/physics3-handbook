"""B1, Chapter 7, fig:bol-bubble, Section 3 (when bubbles form). A pot of water in section, heated from below, with
a bubble of vapour on its bottom at the depth d under the surface, not to scale. The vapour inside pushes out with
p_s(T); the water pushes in with the pressure p of the air plus rho g d. The bubble grows when
p_s(T) >= p + rho g d (def:bol-boiling-point)."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A pot of water seen in section, with small flames under it. A round bubble sits on the bottom of the pot, "
       "and the label p_s(T) is inside it with short arrows pointing out. Two arrows from the water point in at the "
       "bubble from the sides, labelled p + rho g d. An arrow from the air points down at the surface "
       "of the water, labelled p. "
       "A double arrow on the right marks the depth d from the surface down to the bubble.")

W, LEVEL, RIM = 5.0, 2.6, 3.1
BX, BR = 2.5, 0.6
BY = BR


def flame(cx):
    return [(cx - 0.14, -0.6), (cx - 0.2, -0.45), (cx - 0.1, -0.28), (cx, -0.1), (cx + 0.1, -0.28), (cx + 0.2, -0.45),
            (cx + 0.14, -0.6)]


@figure("b1-07-bubble", size=(3.4, 2.6), alt=ALT)
def bubble(c):
    c.region([(0, 0), (W, 0), (W, LEVEL), (0, LEVEL)], color="accent", k=0.82)
    c.segment((0, LEVEL), (W, LEVEL), color="accent", width=0.8)
    c.polyline([(-0.15, RIM), (0, RIM), (0, 0), (W, 0), (W, RIM), (W + 0.15, RIM)], color="ink", width=1.4)
    for x in (0.9, 1.9, 3.1, 4.1):
        c.polygon(flame(x), fill="accent", color="accent", width=0.5)
    c.circle((BX, BY), BR, color="ink", width=0.9, fill="white")
    c.label((BX, BY - 0.15), r"p_\mathrm{s}(T)", pos="center")
    for ang in (50, 90, 130):
        a = math.radians(ang)
        p0 = (BX + 0.45 * BR * math.cos(a), BY + 0.45 * BR * math.sin(a))
        p1 = (BX + 0.95 * BR * math.cos(a), BY + 0.95 * BR * math.sin(a))
        c.arrow(p0, p1, color="ink", width=0.6)
    c.arrow((BX - 1.7, BY), (BX - BR - 0.06, BY), color="ink", width=1.0)
    c.arrow((BX + 1.7, BY), (BX + BR + 0.06, BY), color="ink", width=1.0)
    c.label((BX - 1.7, BY), r"p + \rho g d", pos="above right")
    c.arrow((1.0, LEVEL + 1.0), (1.0, LEVEL), color="ink", width=1.0, label="p", pos="right", at=0.0)
    c.segment((BX + BR, BY + BR), (W - 0.6, BY + BR), color="muted", width=0.4, dash="dotted")
    ph.dimension(c, (W - 0.45, BY + BR), (W - 0.45, LEVEL), "d", offset=0.0)
    c.view(-0.6, 5.6, -0.75, 4.0)
