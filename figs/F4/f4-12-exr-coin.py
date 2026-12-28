"""F4, Chapter 12, fig:tns-exr-coin. The phone of exr:tns-coin with a coin taped to its back.

The phone is drawn face on to 15 units per metre, the long edge across. The coin, drawn 12 mm in radius, has its
centre 6.0 cm along the long edge and 3.0 cm along the short edge from the centre of the phone, so it sticks out a
little past the long edge. The new centre of mass is 2.84 mm and 1.42 mm from the old one. The principal axis with
the smallest moment, 8.04e-5 kg m^2, passes through the new centre of mass at 3.2 degrees from the long edge, turned
toward the coin (dashed); the line through the centre along the long edge is thin.
"""

import math

import numpy as np

from _f4_12 import PA, PB, PC, PI1, PI2, PM, phone

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

S, MC, XC, YC, RC = 15.0, 0.0085, 0.060, 0.030, 0.012
MT = PM + MC
X, Y = MC * XC / MT, MC * YC / MT
IXX = PI1 + PM * Y * Y + MC * (YC - Y) ** 2
IYY = PI2 + PM * X * X + MC * (XC - X) ** 2
IXY = -(PM * X * Y + MC * (XC - X) * (YC - Y))
CC, RR = (IXX + IYY) / 2, math.hypot((IXX - IYY) / 2, IXY)
ANG = math.degrees(math.atan2(-IXY, IYY - (CC - RR)))
assert [round(1e3 * X, 2), round(1e3 * Y, 2)] == [2.84, 1.42] and round(1e5 * (CC - RR), 2) == 8.04
assert round(ANG, 1) == 3.2 and PC < 0.01

ALT = ("The phone seen face on, its long edge across. A coin is taped near its upper right corner and sticks out a "
       "little past the top edge. Dimension lines give its distances from the centre: 6.0 centimetres along the long "
       "edge and 3.0 centimetres along the short edge. A mark for the new centre of mass sits just off the centre, "
       "toward the coin, and a dashed line through it, tilted 3.2 degrees toward the coin, is the principal axis "
       "with the smallest moment, beside a thin line along the long edge.")


@figure("f4-12-exr-coin", size=(WIDE, 2.0), alt=ALT)
def coin(c):
    phone(c, S * PA, S * PB)
    q = S * np.array([XC, YC])
    c.circle(q, S * RC, color="ink", width=style.CTRL, fill=tint("ink", 0.6))
    c.point(q, r=1.2)
    half = S * PA / 2 + 0.2
    c.path([(-half, 0), (half, 0)], color="muted", width=style.CONSTR)
    g = S * np.array([X, Y])
    e = np.array([math.cos(math.radians(ANG)), math.sin(math.radians(ANG))])
    c.path([g - half * e, g + half * e], color="ink", width=style.CTRL, dash="dashed")
    c.label(g + half * e, f"{ANG:.1f}^\\circ", pos="right", size="small", gap=2)
    ph.cm_mark(c, g, r=0.07)
    ph.dimension(c, (0, 0), (q[0], 0), "6.0\\,\\mathrm{cm}", offset=-0.25)
    ph.dimension(c, (q[0], 0), (q[0], q[1]), "3.0\\,\\mathrm{cm}", offset=0.35)
