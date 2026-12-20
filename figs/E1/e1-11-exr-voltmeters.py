"""E1, Chapter 11, fig:lac-exr-voltmeters. A series RLC circuit with an alternating source and three AC voltmeters,
one across each part, for exr:lac-voltmeters. They read the RMS values 6.0 V (resistor), 15 V (coil) and 7.0 V
(capacitor). The answer, 10 V with the power factor 0.60, is in the solutions, not in the figure."""

import math

from _e1_11_ac import ac_source

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

READ = [("R", "6.0"), ("L", "15"), ("C", "7.0")]
assert math.hypot(6.0, 15.0 - 7.0) == 10.0

ALT = ("A circuit loop with an alternating source on the left and, along the top, a resistor R, a coil L and a "
       "capacitor C in series. Above each part a voltmeter is joined across it. The meter across the resistor reads "
       "6.0 volts, the one across the coil 15 volts, and the one across the capacitor 7.0 volts.")


@figure("e1-11-exr-voltmeters", size=(WIDE, 2.0), alt=ALT)
def exr_voltmeters(c):
    y = 1.0
    ac_source(c, (0, 0), (0, y), None)
    ph.wire(c, [(0, y), (0.3, y)])
    spans = [(0.3, 1.3), (1.6, 2.6), (2.9, 3.6)]
    ph.resistor(c, (0.3, y), (1.3, y), "R", size=0.6, side=-1)
    ph.wire(c, [(1.3, y), (1.6, y)])
    ph.inductor(c, (1.6, y), (2.6, y), "L", size=0.7, loops=4, side=-1)
    ph.wire(c, [(2.6, y), (2.9, y)])
    ph.capacitor(c, (2.9, y), (3.6, y), "C", side=-1)
    ph.wire(c, [(3.6, y), (3.9, y), (3.9, 0), (0, 0)])
    for (x0, x1), (_, v) in zip(spans, READ):
        ph.junction(c, (x0, y))
        ph.junction(c, (x1, y))
        ph.wire(c, [(x0, y), (x0, y + 0.55)])
        ph.wire(c, [(x1, y), (x1, y + 0.55)])
        ph.meter(c, (x0, y + 0.55), (x1, y + 0.55), "V")
        c.label(((x0 + x1) / 2, y + 0.8), rf"{v}\ \mathrm{{V}}", pos="above")
