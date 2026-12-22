"""F2, Chapter 6, fig:prp-exr-circuit (exr:prp-resistor). A circuit diagram: a battery on the left side of a loop, a
resistor R on the right side, and a voltmeter V in a branch joined across the ends of the resistor. The figure holds
no numbers; the assert keeps the meter branch to the right of the resistor.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

XB, XR, XV, TOP = 0.0, 1.8, 2.9, 1.4
assert XB < XR < XV

ALT = ("A circuit diagram. A battery stands on the left side of a rectangular loop of wire, and a resistor labelled R "
       "on the right side. Two dots join the ends of the resistor to a second branch further right, which holds a "
       "circle with the letter V, a voltmeter across the resistor.")


@figure("f2-06-exr-circuit", size=(WIDE, 1.8), alt=ALT)
def exr_circuit(c):
    ph.wire(c, [(XB, 0.95), (XB, TOP), (XR, TOP)])
    ph.wire(c, [(XB, 0.45), (XB, 0.0), (XR, 0.0)])
    ph.battery(c, (XB, 0.45), (XB, 0.95))
    ph.resistor(c, (XR, 0.0), (XR, TOP), "R", side=1)
    ph.wire(c, [(XR, TOP), (XV, TOP), (XV, 1.0)])
    ph.wire(c, [(XR, 0.0), (XV, 0.0), (XV, 0.4)])
    ph.meter(c, (XV, 0.4), (XV, 1.0), kind="V")
    ph.junction(c, (XR, TOP))
    ph.junction(c, (XR, 0.0))
