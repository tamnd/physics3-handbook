"""F4, Chapter 5, fig:lpl-lab-setup. The circuit of the lab of the RLC step.

A digital pin of the board (from 0 to 5 V at t = 0) drives R and the coil L (whose own resistance counts in R) to the
capacitor C, whose other plate is on the ground. Two resistors of 100 kohm in series across C halve its voltage for the
analog input A0. Circuit drawing only; no numbers to check.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

H, X1, X2, X3 = 1.6, 1.1, 2.3, 3.4

ALT = ("A circuit diagram. A terminal marked pin on the left feeds a resistor R and a coil L along the top wire to a "
       "junction. From the junction a capacitor C goes down to the bottom wire. Further right, two resistors of 100 "
       "kilo-ohm in series go from the top wire down to the bottom wire, and the point between them leads to a "
       "terminal marked A0. The bottom wire ends on the left at a terminal marked GND.")


@figure("f4-05-lab-setup", size=(FULL, 1.9), alt=ALT)
def lab_setup(c):
    c.view(-0.9, 4.9, -0.45, 2.05)
    for p in ((0, H), (0, 0), (X3 + 0.75, H / 2)):
        c.point(p, hollow=True, r=2.0)
    c.text((-0.12, H), "pin", pos="left", size="small")
    c.text((-0.12, 0), "GND", pos="left", size="small")
    c.text((X3 + 0.87, H / 2), "A0", pos="right", size="small")
    ph.resistor(c, (0, H), (X1, H), label="R")
    ph.inductor(c, (X1, H), (X2, H), label="L")
    ph.junction(c, (X2, H))
    ph.capacitor(c, (X2, H), (X2, 0), label="C", side=-1)
    ph.junction(c, (X2, 0))
    ph.wire(c, [(X2, H), (X3, H)])
    ph.resistor(c, (X3, H), (X3, H / 2), label="100\\,\\mathrm{k}\\Omega", size=0.6, side=-1)
    ph.junction(c, (X3, H / 2))
    ph.wire(c, [(X3, H / 2), (X3 + 0.75, H / 2)])
    ph.resistor(c, (X3, H / 2), (X3, 0), label="100\\,\\mathrm{k}\\Omega", size=0.6, side=-1)
    ph.wire(c, [(0, 0), (X3, 0)])
