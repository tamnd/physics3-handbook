"""B2, Chapter 5, fig:bld-ladder, Section 1. The ladder of temperatures of an air conditioner on a day at 35 °C: the
room at 27 °C, the dew point of its air at 14.6 °C (air at 27 °C with a wet bulb of 19 °C, the test air of the
standards), the coil indoors at 10 °C and the coil outdoors at 45 °C, typical values, not from the maker. Heat
falls 17 K from the room to the coil and 10 K from the coil outdoors to the street; the refrigerant lifts it 35 K,
though the room and the street are 8 K apart. The limit between the coils is 283.15/35 = 8.09 (coil_limit() of
_b2_05.py)."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import coil_limit  # noqa: E402

from phb.figlib import figure, style  # noqa: E402


def dew(t, wb, p=101325.0):
    """The dew point of air at t with the wet bulb wb (Magnus formula and the psychrometer constant)."""
    ps = 610.94 * math.exp(17.625 * wb / (wb + 243.04))
    pv = ps - 0.000662 * p * (t - wb)
    g = math.log(pv / 610.94)
    return 243.04 * g / (17.625 - g)


ROOM, STREET, COIL_IN, COIL_OUT = 27.0, 35.0, 10.0, 45.0
DEW = dew(27, 19)
assert round(DEW, 1) == 14.6 and round(coil_limit(35), 2) == 8.09 and COIL_OUT - COIL_IN == 35

ALT = ("A vertical temperature scale from 0 to 50 °C with five levels. On the left: the room at 27 °C, the dew "
       "point at 14.6 °C as a dashed line, and the coil indoors at 10 °C. An arrow from the room down to the coil "
       "is marked 17 K. On the right: the street at 35 °C and the coil outdoors at 45 °C, with an arrow from the "
       "coil down to the street marked 10 K. A thick arrow climbs from the coil indoors to the coil outdoors, "
       "marked lift 35 K. A short double arrow on the right marks the 8 K between the room and the street.")


@figure("b2-05-ladder", size=(4.17, 2.8), aspect="auto", alt=ALT)
def ladder(c):
    c.path([(0, 0), (0, 54)], color="ink", width=style.AXIS, arrow="->")
    for t in range(0, 51, 10):
        c.tick((0, t), (1, 0))
        c.label((0, t), str(t), pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((0, 54), r"t\ (\mathrm{°C})", pos="right", gap=4)
    # the levels
    c.segment((1, ROOM), (4.4, ROOM), color="ink", width=style.CURVE)
    c.text((1.1, ROOM), r"room, 27\,°C", pos="above right")
    c.segment((1, DEW), (4.4, DEW), color="muted", width=style.VECTOR, dash="dashed")
    c.text((1.1, DEW), r"dew point, 14.6\,°C", pos="above right")
    c.segment((1, COIL_IN), (4.4, COIL_IN), color="series1", width=2.2)
    c.text((1.1, COIL_IN), r"coil indoors, 10\,°C", pos="below right")
    c.segment((5.6, STREET), (9.0, STREET), color="ink", width=style.CURVE)
    c.text((8.9, STREET), r"street, 35\,°C", pos="below left")
    c.segment((5.6, COIL_OUT), (9.0, COIL_OUT), color="series2", width=2.2)
    c.text((8.9, COIL_OUT), r"coil outdoors, 45\,°C", pos="above left")
    # heat falls at each coil
    c.arrow((3.9, ROOM - 0.6), (3.9, COIL_IN + 0.8), color="ink", width=style.VECTOR)
    c.text((3.8, 22), r"17\,K", pos="left")
    c.arrow((6.4, COIL_OUT - 0.6), (6.4, STREET + 0.8), color="ink", width=style.VECTOR)
    c.text((6.5, 40), r"10\,K", pos="right")
    # the lift of the refrigerant
    c.arrow((4.55, COIL_IN + 0.5), (5.45, COIL_OUT - 0.5), color="series2", width=2.0)
    c.text((5.2, 24), r"lift 35\,K", pos="right", gap=4)
    # the room and the street
    c.segment((4.4, ROOM), (9.6, ROOM), color="muted", width=style.CONSTR, dash="dotted")
    c.arrow((9.4, ROOM), (9.4, STREET), color="ink", width=style.CTRL, both=True)
    c.text((9.5, 31), r"8\,K", pos="right")
