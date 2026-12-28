"""E2, Chapter 4, fig:trn-predict. The question of the chapter opening: a 2N3904 with an adjustable source between its
base and its emitter, a voltmeter across them, and an ammeter in the collector, fed from 5.0 V. At V_BE = 0.60 V the
ammeter reads 0.14 mA; the source is turned up by a tenth, to 0.66 V. The answer, about ten times the current (1.4 mA
by the exponential law), is not drawn.
"""

import math

from _e2_04 import I_S, V_T, npn

from phb.figlib import figure
from phb.figlib import physics as ph

assert abs(1e3 * I_S * math.exp(0.60 / V_T) - 0.14) < 0.005

ALT = ("A circuit. An npn transistor sits in the middle. On the left, a battery with an arrow drawn across it, a "
       "source that can be adjusted, feeds the base, and a voltmeter across the base and the emitter reads 0.60 "
       "volts, then 0.66 volts. On the right, the collector goes up through an ammeter to a battery of 5.0 volts. "
       "Beside the ammeter, the reading 0.14 milliamperes and a question mark.")


@figure("e2-04-predict", size=(3.6, 2.2), alt=ALT)
def predict(c):
    t = npn(c, (1.6, 0.9), s=0.6)
    xb, xc = t["B"][0], t["C"][0]
    ph.wire(c, [t["B"], (0.6, 0.9), (0.6, 0.75)])
    ph.battery(c, (0.6, 0.25), (0.6, 0.75), r"V_\mathrm{BE}", size=0.12, plate=0.22, side=1)
    c.arrow((0.38, 0.22), (0.72, 0.72), width=0.6)
    ph.wire(c, [(0.6, 0.25), (0.6, 0.0), (3.2, 0.0)])
    ph.wire(c, [t["E"], (xc, 0.0)])
    ph.junction(c, (xc, 0.0))
    ph.junction(c, (1.0, 0.9))
    ph.junction(c, (1.0, 0.0))
    ph.wire(c, [(1.0, 0.9), (1.0, 0.75)])
    ph.meter(c, (1.0, 0.75), (1.0, 0.15), "V", side=-1)
    ph.wire(c, [(1.0, 0.15), (1.0, 0.0)])
    ph.wire(c, [t["C"], (xc, 1.75), (2.4, 1.75)])
    ph.meter(c, (2.4, 1.75), (3.0, 1.75), "A", side=1)
    ph.wire(c, [(3.0, 1.75), (3.2, 1.75), (3.2, 1.15)])
    ph.battery(c, (3.2, 0.55), (3.2, 1.15), r"5.0\ \mathrm{V}", size=0.12, plate=0.22, side=-1)
    ph.wire(c, [(3.2, 0.55), (3.2, 0.0)])
    c.label((1.0, -0.05), r"0.60\ \mathrm{V} \to 0.66\ \mathrm{V}", pos="below", size="footnotesize")
    c.label((2.7, 2.0), r"0.14\ \mathrm{mA} \to\ ?", pos="above", size="footnotesize", color="accent")
