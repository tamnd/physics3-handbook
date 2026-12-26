"""E2, Chapter 1, fig:ckt-four-wire. The four-wire method for a small resistance R_x.

The battery drives a current round the loop through a resistor of 47 ohm and the part R_x. Voltmeter 1 across the
47 ohm resistor gives the current, I = V_1/47 ohm. Voltmeter 2 is joined by its own two wires at the inner points of
the part, so it reads the voltage across the part only; it takes almost no current, so the resistance of its own
wires does not matter. The current wires and their contacts are outside the points it reads. R_x = V_2/I. The
numbers of Example ex:ckt-four-wire: 8.66 V on the 47 ohm resistor and 12.4 mV on the part.
"""

from _e2_01 import EMF

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A circuit. A battery on the left drives a current along the top wire through a resistor of 47 ohms, and "
       "down through the part R x on the right, then back along the bottom wire. Voltmeter 1 is joined across the "
       "47 ohm resistor. Voltmeter 2 is joined by its own two wires to the part, at two points inside the points "
       "where the current wires join it.")

assert EMF > 8.66


@figure("e2-01-four-wire", size=(FULL, 2.2), alt=ALT)
def four_wire(c):
    ph.battery(c, (0, 0.6), (0, 1.4), r"9\ \mathrm{V}", size=0.14, plate=0.24, side=1)
    ph.wire(c, [(0, 1.4), (0, 2.0), (0.8, 2.0)])
    ph.resistor(c, (0.8, 2.0), (2.2, 2.0), r"47\ \Omega", size=0.7, side=-1)
    ph.wire(c, [(2.2, 2.0), (3.4, 2.0), (3.4, 1.65)])
    ph.wire(c, [(0, 0.6), (0, 0.0), (3.4, 0.0), (3.4, 0.35)])
    ph.resistor(c, (3.4, 1.65), (3.4, 0.35), r"R_x", size=0.55, side=1)
    ph.current(c, (2.4, 2.0), (3.2, 2.0), "I", side=1)
    # voltmeter 1 across the 47 ohm resistor
    ph.wire(c, [(0.8, 2.0), (0.8, 2.6), (1.2, 2.6)])
    ph.wire(c, [(2.2, 2.0), (2.2, 2.6), (1.8, 2.6)])
    ph.meter(c, (1.2, 2.6), (1.8, 2.6), "V", r=0.2)
    c.label((1.5, 2.8), r"V_1", pos="above", size="footnotesize")
    ph.junction(c, (0.8, 2.0))
    ph.junction(c, (2.2, 2.0))
    # voltmeter 2 at the inner points of the part
    for y in (1.5, 0.5):
        ph.junction(c, (3.4, y))
    ph.wire(c, [(3.4, 1.5), (4.3, 1.5), (4.3, 1.3)])
    ph.wire(c, [(3.4, 0.5), (4.3, 0.5), (4.3, 0.7)])
    ph.meter(c, (4.3, 1.3), (4.3, 0.7), "V", r=0.2)
    c.label((4.5, 1.0), r"V_2", pos="right", size="footnotesize")
    c.text((3.4, 2.0), "current wires", pos="above right", size="footnotesize")
    c.text((4.3, 1.5), "sense wires", pos="above right", size="footnotesize")
