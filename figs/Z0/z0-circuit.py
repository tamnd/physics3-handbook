"""Z0, the gallery of the physics kit (docs/figures.md): a circuit with a battery, a switch, two resistors, a lamp, a
capacitor and an inductor, an ammeter in the loop and a voltmeter across R, and the arrow of the current."""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph


@figure("z0-circuit", size=(WIDE, 2.2),
        alt="A loop with a battery, an open switch S, a resistor R with a voltmeter across it, an ammeter, an "
            "inductor L with the current I, a capacitor C, a lamp and a resistor R_2 drawn as a box.")
def circuit(c):
    ph.battery(c, (0, 0), (0, 2), r"\mathcal{E}", side=1)
    ph.switch(c, (0, 2), (1.5, 2), "S", side=1)
    ph.resistor(c, (1.5, 2), (3, 2), "R")
    ph.meter(c, (3, 2), (4.5, 2), "A")
    ph.inductor(c, (4.5, 2), (4.5, 0), "L", side=-1)
    ph.capacitor(c, (4.5, 0), (3, 0), "C")
    ph.lamp(c, (3, 0), (1.5, 0))
    ph.resistor(c, (1.5, 0), (0, 0), "R_2", iec=True)
    ph.junction(c, (1.5, 2))
    ph.junction(c, (3, 2))
    ph.wire(c, [(1.5, 2), (1.5, 2.8), (2.25, 2.8)])
    ph.meter(c, (2.25, 2.8), (3, 2.8), "V", r=0.18, label=None)
    ph.wire(c, [(3, 2.8), (3, 2)])
    ph.current(c, (4.5, 2), (4.5, 0), "I", t=0.2)
