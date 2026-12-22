"""E1, Chapter 6, fig:cur-meters. How to join an ammeter and a voltmeter.

A battery drives a current through R1 and R2 in series. The ammeter A is in series with R1, so the current of R1
goes through it. The voltmeter V is in parallel with R2, joined to its two ends.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A circuit. A battery on the left drives a current I round a loop. Along the top wire are an ammeter, a "
       "circle with the letter A, and then the resistor R1, one after the other, so the current goes through "
       "both. On the right the resistor R2 goes down from the top wire to the bottom wire, and a voltmeter, a "
       "circle with the letter V, is joined across R2 by two wires from its two ends. The ammeter is in series; "
       "the voltmeter is in parallel.")


@figure("e1-06-meters", size=(WIDE, 1.9), alt=ALT)
def meters(c):
    ph.battery(c, (0, 0.4), (0, 1.2), r"\mathcal{E}", size=0.12, plate=0.22, side=1)
    ph.wire(c, [(0, 1.2), (0, 1.6), (0.35, 1.6)])
    ph.meter(c, (0.35, 1.6), (1.05, 1.6), "A", side=1)
    ph.wire(c, [(1.05, 1.6), (1.25, 1.6)])
    ph.resistor(c, (1.25, 1.6), (2.25, 1.6), "R_1", size=0.7, side=1)
    ph.wire(c, [(2.25, 1.6), (3.6, 1.6), (3.6, 1.2)])
    ph.resistor(c, (2.8, 1.6), (2.8, 0.0), "R_2", size=0.7, side=1)
    ph.meter(c, (3.6, 1.2), (3.6, 0.4), "V", side=-1)
    ph.wire(c, [(3.6, 0.4), (3.6, 0.0), (0, 0.0), (0, 0.4)])
    ph.junction(c, (2.8, 1.6))
    ph.junction(c, (2.8, 0.0))
    ph.current(c, (2.8, 0.0), (0, 0.0), "I", t=0.5, side=1, off=0.16)
    c.text((0.7, 1.85), "in series", pos="above", size="footnotesize", color="muted")
    c.text((3.6, -0.15), "in parallel", pos="below", size="footnotesize", color="muted")
