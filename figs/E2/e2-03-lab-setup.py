"""E2, Chapter 3, fig:dio-lab-setup. The circuit of lab:dio-iv on an Arduino board.

Pin 9 gives a square wave of 490 Hz whose duty cycle the sketch sets. The filter of 1.0 kohm and 100 uF (a time
constant of 0.1 s) turns it into a steady voltage at the node A, with a ripple of about 25 mV from peak to peak. From A
a sense resistor R, 10 kohm for the small currents and 1.0 kohm for the large ones, feeds the diode, a 1N4148 or a red
LED, from the node D to the ground. The input A0 reads A and the input A1 reads D; the current is (V_A - V_D)/R.
"""

from _e2_01 import black_box, diode

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

YA1, Y9, YA0, YG = 1.85, 1.5, 1.1, 0.1       # the heights of the four pins
XB, XA, XD = 0.8, 2.0, 3.2                   # the edge of the board, the node A, the node D

ALT = ("A circuit beside a box marked Arduino, which has four pins on its right side: A1 at the top, then 9, then A0, "
       "then GND at the bottom. From pin 9 a resistor of 1.0 kilohm leads to a node A. A capacitor of 100 microfarads "
       "goes down from A to the ground wire, and pin A0 is joined to A. From A a second resistor R leads to a node D, "
       "and a diode points down from D to the ground wire. Pin A1 is joined to D by a wire over the top. The "
       "ground wire runs back to the GND pin.")


@figure("e2-03-lab-setup", size=(WIDE, 2.1), alt=ALT)
def lab_setup(c):
    black_box(c, 0.0, -0.05, XB, 2.0, None)
    c.text((XB / 2, 0.6), "Arduino", pos="center", size="footnotesize")
    for y, name in ((YA1, "A1"), (Y9, "9"), (YA0, "A0"), (YG, "GND")):
        c.text((XB - 0.04, y), name, pos="left", size="footnotesize")
    ph.wire(c, [(XB, Y9), (1.0, Y9)])
    ph.resistor(c, (1.0, Y9), (1.75, Y9), r"1.0\ \mathrm{k}\Omega", size=0.5)
    ph.wire(c, [(1.75, Y9), (XA, Y9), (2.2, Y9)])
    ph.junction(c, (XA, Y9))
    c.label((XA, Y9), "A", pos="above", size="footnotesize", math=False)
    ph.capacitor(c, (XA, Y9), (XA, YG), r"100\ \mu\mathrm{F}", side=-1)
    ph.wire(c, [(XB, YA0), (XA, YA0)])
    ph.junction(c, (XA, YA0))
    ph.resistor(c, (2.2, Y9), (2.95, Y9), r"R", size=0.5)
    ph.wire(c, [(2.95, Y9), (XD, Y9)])
    ph.junction(c, (XD, Y9))
    c.label((XD, Y9), "D", pos="right", size="footnotesize", math=False)
    ph.wire(c, [(XB, YA1), (XD, YA1), (XD, Y9)])
    ph.wire(c, [(XD, Y9), (XD, 1.1)])
    diode(c, (XD, 1.1), (XD, 0.5))
    c.text((XD + 0.24, 0.8), "1N4148 or LED", pos="right", size="footnotesize")
    ph.wire(c, [(XD, 0.5), (XD, YG), (XB, YG)])
    ph.junction(c, (XA, YG))
