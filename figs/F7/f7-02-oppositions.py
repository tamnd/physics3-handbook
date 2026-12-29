"""F7, Chapter 2, fig:nas-oppositions, Section 2 (Twelve oppositions). The twelve oppositions of Mars of Kepler's
table in chapter 15 (Frisch, Opera omnia III, 1860, p. 241) as directions from the Sun, on a circle of radius 1
because the table gives no distances. Hollow marks: the observed longitudes. Filled ticks: the mean longitudes of
the same table, each joined to its hollow mark by an arc. The dashed line is the aphelion, 148 degrees 44 minutes,
Kepler's value for 1582 in chapter 18 (p. 253). Longitude is counted counterclockwise from 0 degrees of Aries, on +x."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import APHELION, LON, MEAN, YEARS  # noqa: E402

from phb.figlib import figure  # noqa: E402

assert len(LON) == 12 and round(APHELION, 2) == 148.73


def at(deg, r=1.0):
    a = math.radians(deg)
    return (r * math.cos(a), r * math.sin(a))


ALT = ("A circle with a point marked Sun at its centre. Twelve hollow marks on the circle, each labelled with a year "
       "from 1580 to 1604, stand at the observed longitudes of the oppositions. Beside each hollow mark a small filled "
       "tick on the circle marks the mean longitude, joined to the hollow mark by a short arc. A thin line from the "
       "Sun is labelled Aries 0 degrees, and a small curved arrow shows longitude increasing counterclockwise. A "
       "dashed line from the Sun is labelled aphelion.")


@figure("f7-02-oppositions", size=(3.6, 3.4), alt=ALT)
def oppositions(c):
    c.view(-1.55, 1.55, -1.4, 1.4)
    c.circle((0, 0), 1.0, color="muted", width=0.5)
    c.segment((0, 0), at(0, 1.0), color="muted", width=0.5)
    c.text(at(0, 1.0), "Aries 0°", pos="right", gap=3)
    c.arc((0, 0), 0.32, 8, 50, color="ink", width=0.6, arrow="->")
    c.segment((0, 0), at(APHELION, 1.0), color="ink", width=0.7, dash="dashed")
    c.text(at(APHELION, 0.55), "aphelion", pos=APHELION - 90, gap=3)
    for y, lo, me in zip(YEARS, LON, MEAN):
        a0, a1 = sorted((lo, me))
        if a1 - a0 > 180:
            a0, a1 = a1, a0
        c.arc((0, 0), 1.0, a0, a1, color="ink", width=1.0)
        c.segment(at(me, 0.95), at(me, 1.05), color="ink", width=1.2)
        c.point(at(lo), hollow=True, r=2.4)
        c.text(at(lo), str(y), pos=lo, gap=5)
    c.point((0, 0), r=2.0)
    c.text((0, 0), "Sun", pos="below", gap=3)
