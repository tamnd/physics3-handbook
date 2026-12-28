"""E2, Chapter 3, fig:dio-exr-supply. The small mains supply of Exercise exr:dio-supply.

A transformer from the mains to 9.0 V rms, a bridge rectifier (drawn as its block), a smoothing capacitor C, and a
regulator that gives 5.0 V at 200 mA to its load as long as its input stays above 7.0 V.
"""

import math

from _e2_01 import black_box, diode
from _e2_02 import ac_source
from _e2_03 import bridge_block

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A circuit from left to right. The mains, a source of a sine, feeds the primary of a transformer, drawn as two "
       "coils with a core between them; the secondary gives 9.0 volts rms. The secondary feeds the two AC terminals "
       "of a bridge rectifier, drawn as a square with a diode inside. Its plus and minus terminals feed a capacitor "
       "C and then a box marked regulator, whose output gives 5.0 volts at 200 milliamperes to a load. A note says "
       "that the input of the regulator must stay above 7.0 volts.")


def coil(c, x: float, y0: float, y1: float, right: bool, n: int = 4):
    h = (y1 - y0) / n
    s = 1 if right else -1
    pts = []
    for k in range(n):
        for j in range(17):
            t = math.pi * j / 16
            pts.append((x + s * 0.5 * h * math.sin(t), y0 + k * h + 0.5 * h * (1 - math.cos(t))))
    c.path(pts, color="ink", width=0.9)


@figure("e2-03-exr-supply", size=(FULL, 1.7), alt=ALT)
def supply(c):
    ac_source(c, (0, 0.3), (0, 1.1), r"230\ \mathrm{V}", side=1)
    ph.wire(c, [(0, 1.1), (0, 1.3), (0.5, 1.3), (0.5, 1.02)])
    ph.wire(c, [(0, 0.3), (0, 0.1), (0.5, 0.1), (0.5, 0.38)])
    coil(c, 0.5, 0.38, 1.02, right=True)
    for x in (0.67, 0.73):
        c.path([(x, 0.3), (x, 1.1)], color="ink", width=0.9)
    coil(c, 0.9, 0.38, 1.02, right=False)
    c.label((0.95, 1.3), r"9.0\ \mathrm{V}", pos="above", size="footnotesize")
    top, bot, plus, minus = bridge_block(c, diode, 1.4, 0.35, s=0.7)
    ph.wire(c, [(0.9, 1.02), (0.9, 1.3), (1.2, 1.3), (1.2, top[1]), top])
    ph.wire(c, [(0.9, 0.38), (0.9, 0.1), (1.2, 0.1), (1.2, bot[1]), bot])
    ph.wire(c, [plus, (2.3, plus[1]), (2.3, 1.3), (3.2, 1.3)])
    ph.wire(c, [minus, (2.3, minus[1]), (2.3, 0.1), (3.2, 0.1)])
    ph.junction(c, (2.75, 1.3))
    ph.junction(c, (2.75, 0.1))
    ph.capacitor(c, (2.75, 1.3), (2.75, 0.1), "C", side=1)
    black_box(c, 3.2, 0.0, 4.1, 1.4, "regulator")
    ph.wire(c, [(4.1, 1.3), (4.7, 1.3)])
    ph.wire(c, [(4.1, 0.1), (4.7, 0.1)])
    ph.resistor(c, (4.7, 1.3), (4.7, 0.1), None, size=0.55, iec=False)
    c.label((4.85, 0.7), r"5.0\ \mathrm{V},\ 200\ \mathrm{mA}", pos="right", size="footnotesize")
    c.label((2.75, 1.3), r"> 7.0\ \mathrm{V}", pos="above", size="footnotesize", color="accent")
