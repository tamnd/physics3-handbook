"""S15, Chapter 12, fig:amo-tides (sec:amo-earth). The Earth and the Moon seen from above the North Pole, not to
scale. The Earth turns counterclockwise (an arc arrow inside it), and the ocean bulges form an ellipse round it whose
long axis is carried ahead of the line to the Moon by the angle TID_LAG, far larger in the drawing than the true
angle of a few degrees. The pull of the Moon on the near bulge (the longer arrow) and on the far bulge (the shorter
arrow) point at the Moon; the pull of the near bulge on the Moon points back at the bulge, a little ahead of the line
of centres. A dashed arc of the orbit of the Moon with an arrow shows its counterclockwise motion. No numbers.
"""

import math

from _s15_12b import unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

RE = 1.0                       # the radius of the Earth in the drawing
BULGE = 1.36                   # the half length of the bulge ellipse (its half width is RE)
TID_LAG = 25.0                 # degrees, the bulge ahead of the line to the Moon (exaggerated)
XM = 4.3                       # the centre of the Moon (not to scale)
RM = 0.27
NEAR = BULGE * unit(TID_LAG)
FAR = -NEAR
MOON = unit(0.0) * XM
assert 0 < TID_LAG < 45 and BULGE > RE


def toward(p, q, length):
    d = (q - p) / math.hypot(*(q - p))
    return d * length


# the pull of the near bulge on the Moon points a little ahead of the line of centres (counterclockwise, +y)
assert toward(MOON, NEAR, 1.0)[1] > 0
# the pull on the near bulge has a lever arm about the centre of the Earth and turns it clockwise (against the spin)
_f = toward(NEAR, MOON, 1.0)
assert NEAR[0] * _f[1] - NEAR[1] * _f[0] < 0

ALT = ("The Earth seen from above the North Pole, a circle with an axis mark at its centre and a curved arrow inside "
       "it that turns counterclockwise, marked spin. Round the Earth, an ellipse of ocean, longer than wide, makes "
       "two bulges. Its long axis, a dotted line, is turned about 25 degrees counterclockwise from a dashed line to "
       "the Moon, a small circle on the right. A dashed arc through the Moon with an arrow shows its orbit, "
       "counterclockwise. An arrow from the near bulge points at the Moon, and a shorter arrow from the far bulge "
       "points the same way. An arrow from the Moon points back at the near bulge, a little above the dashed line. "
       "The bulges are marked near bulge and far bulge. The figure is not to scale.")


@figure("s15-12-tides", size=(4.5, 2.1), alt=ALT)
def tides(c):
    c.view(-1.75, 4.85, -1.35, 1.6)
    t = [math.radians(a) for a in range(0, 360, 4)]
    ca, sa = math.cos(math.radians(TID_LAG)), math.sin(math.radians(TID_LAG))
    ell = [(BULGE * math.cos(a) * ca - RE * math.sin(a) * sa, BULGE * math.cos(a) * sa + RE * math.sin(a) * ca)
           for a in t]
    c.path(ell, color="accent", width=style.CONSTR, closed=True, fill="accent!25", smooth=True)
    c.circle((0.0, 0.0), RE, color="ink", width=style.CURVE, fill="light")
    c.segment((0.0, 0.0), tuple(MOON), color="muted", width=style.CONSTR, dash="dashed")
    c.segment(tuple(FAR), tuple(NEAR), color="muted", width=style.CONSTR, dash="dotted")
    c.arc((0.0, 0.0), 0.5, 200, 330, arrow="->", color="ink", width=style.VECTOR)
    c.text((0.0, -0.5), "spin", pos="below", gap=3)
    c.circle((0.0, 0.0), 0.05, color="ink", width=style.CTRL, fill="white")
    c.text((0.0, 0.5), "Earth", pos="center")
    # the orbit of the Moon
    c.arc((0.0, 0.0), XM, -13, 14, arrow="->", color="muted", width=style.CONSTR, dash="dashed")
    c.circle(tuple(MOON), RM, color="ink", width=style.CURVE, fill="light")
    c.text(tuple(MOON + (0.0, -RM)), "Moon", pos="below", gap=4)
    c.text(tuple(unit(14.0) * XM), "orbit", pos="left", gap=4)
    # the pulls
    ph.force(c, NEAR, toward(NEAR, MOON, 0.95))
    ph.force(c, FAR, toward(FAR, MOON, 0.5))
    ph.force(c, MOON, toward(MOON, NEAR, 0.95))
    c.text(tuple(NEAR + toward(NEAR, MOON, 0.75) + (0.0, 0.1)), "near bulge", pos="above", gap=2)
    c.text(tuple(FAR + (-0.05, -0.1)), "far bulge", pos="below left", gap=2)
