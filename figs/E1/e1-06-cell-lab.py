"""E1, Chapter 6, fig:cur-cell-lab. The set-up of Lab lab:cur-cell-resistance.

A multimeter, set to DC volts, stays across the two ends of an AA cell. A push switch joins a resistor R of a few ohms (1 W)
across the cell for a few seconds. With the switch open the meter reads E; with the switch closed it reads the
terminal voltage V. Then r = (E/V - 1) R.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A circuit. An AA cell, drawn as a cell symbol, has a voltmeter V joined across its two ends. A second loop "
       "from the same two ends holds a push switch and a resistor R. A note says to close the switch only "
       "for a few seconds.")


@figure("e1-06-cell-lab", size=(WIDE, 2.2), alt=ALT)
def cell_lab(c):
    ph.battery(c, (0, 0.5), (0, 1.3), r"\text{AA cell}", size=0.12, plate=0.22, side=-1)
    ph.wire(c, [(0, 1.3), (0, 1.8), (2.0, 1.8)])
    ph.wire(c, [(0, 0.5), (0, 0.0), (2.8, 0.0)])
    ph.junction(c, (1.3, 1.8))
    ph.junction(c, (1.3, 0.0))
    ph.wire(c, [(1.3, 1.8), (1.3, 1.3)])
    ph.meter(c, (1.3, 1.3), (1.3, 0.5), "V", side=1)
    ph.wire(c, [(1.3, 0.5), (1.3, 0.0)])
    ph.switch(c, (2.0, 1.8), (2.8, 1.8), None, side=1)
    c.label((2.4, 1.8), r"\text{switch}", pos="below", size="footnotesize")
    ph.wire(c, [(2.8, 1.8), (2.8, 1.3)])
    ph.resistor(c, (2.8, 1.3), (2.8, 0.5), r"R", size=0.6, side=1)
    ph.wire(c, [(2.8, 0.5), (2.8, 0.0)])
    c.text((1.9, -0.15), "close the switch for a few seconds only", pos="below", size="footnotesize")
