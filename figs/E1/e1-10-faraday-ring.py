"""E1, Chapter 10, fig:far-faraday-ring. Faraday's ring of 29 August 1831, after the drawing in his diary
(Faraday, Diary, vol. 1, paragraph 1); not to scale.

A ring of soft iron with two coils, A on the left and B on the right. Coil A joins a battery through a key (drawn
open). The ends of coil B join a long wire whose far side passes over a magnetic needle on a pivot (top view: the
wire runs along the needle, above it).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

RO, RI = 1.0, 0.68            # the outer and the inner radius of the iron ring
TURNS = 7
SPAN = 32.0                   # degrees on each side of the middle of a coil
XW = -1.85                    # the line of the battery and the key
XN = 2.3                      # the far side of the wire of coil B, over the needle
assert RI < RO and 2 * SPAN < 90           # the two coils keep apart on the ring

ALT = ("A thick ring of soft iron with two coils of wire wound on opposite sides, A on the left and B on the right. "
       "The ends of coil A go to a battery and an open key. The ends of coil B go to a long loop of wire, whose far "
       "side runs over a magnetic needle on a pivot.")


def polar(r, deg):
    return np.array([r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))])


def winding(c, mid):
    """The turns of a coil round the band of the ring, centred at the angle mid (degrees). Gives back its two ends
    on the outside of the ring."""
    angles = np.linspace(mid - SPAN, mid + SPAN, TURNS)
    for a in angles:
        c.segment(polar(RI - 0.07, a - 3), polar(RO + 0.07, a + 3), color="ink", width=style.CURVE)
    return polar(RO + 0.07, angles[0] + 3), polar(RO + 0.07, angles[-1] + 3)


def needle(c, p, length=0.8, w=0.15):
    """A compass needle along y on a pivot: the north half tinted in the accent, the south half white."""
    x, y = p
    c.polygon([(x, y), (x - w, y), (x, y + length / 2), (x + w, y)], fill=tint("accent", style.REGION),
              color="ink", width=style.CONSTR)
    c.polygon([(x, y), (x - w, y), (x, y - length / 2), (x + w, y)], fill="white", color="ink", width=style.CONSTR)
    c.circle(p, 0.035, color="ink", fill="white", width=style.CONSTR)


@figure("e1-10-faraday-ring", size=(WIDE, 2.4), alt=ALT)
def faraday_ring(c):
    c.circle((0, 0), RO, color="ink", width=style.CURVE, fill=tint("muted", 0.6))
    c.circle((0, 0), RI, color="ink", width=style.CURVE, fill="white")
    c.text((0, RO + 0.08), "iron ring", pos="above", size="small")

    # coil A, the battery and the key
    a0, a1 = winding(c, 180.0)              # a0 above, a1 below
    c.label(polar(RO + 0.12, 180 + SPAN + 10), "A", pos="below left")
    ph.wire(c, [a0, (XW, a0[1])])
    ph.switch(c, (XW, a0[1]), (XW, 0.08), size=0.42, side=-1)
    ph.wire(c, [(XW, 0.08), (XW, -0.12)])
    ph.battery(c, (XW, -0.12), (XW, a1[1]), size=0.12, plate=0.2, side=1)
    ph.wire(c, [(XW, a1[1]), a1])
    c.text((XW - 0.3, 0.5 * (a0[1] + 0.08)), "key", pos="left", size="small")
    c.text((XW - 0.3, 0.5 * (a1[1] - 0.12)), "battery", pos="left", size="small")

    # coil B, the long wire and the needle under its far side
    b0, b1 = winding(c, 0.0)                # b0 below, b1 above
    c.label(polar(RO + 0.12, SPAN + 10), "B", pos="above right")
    needle(c, (XN, 0.0))
    ph.wire(c, [b1, (XN, b1[1]), (XN, b0[1]), b0])
    c.text((XN + 0.18, 0.0), "needle", pos="right", size="small")
