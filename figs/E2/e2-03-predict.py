"""E2, Chapter 3, fig:dio-predict. The question of the chapter opening: a 1N4148 in series with a resistor and an
adjustable source, an ammeter in the loop and a voltmeter across the diode. At 1.0 mA the voltmeter reads about
0.6 V; the source is turned up until the current is 10 mA. The answer, 0.73 V from the data sheet, is not drawn.
"""

from _e2_01 import diode

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A circuit loop. On the left, a battery with an arrow drawn across it, which marks a source that can be "
       "adjusted. Along the top, an ammeter and a resistor. On the right, a diode that points down, from the top "
       "wire to the bottom wire, with a voltmeter joined across it. Beside the ammeter, the readings 1.0 and 10 "
       "milliamperes; beside the voltmeter, 0.6 volts and a question mark.")


@figure("e2-03-predict", size=(3.4, 1.9), alt=ALT)
def predict(c):
    ph.battery(c, (0, 0.5), (0, 1.1), r"V_\mathrm{s}", size=0.12, plate=0.22, side=1)
    c.arrow((-0.3, 0.55), (0.3, 1.05), width=0.6)
    ph.wire(c, [(0, 1.1), (0, 1.6), (0.3, 1.6)])
    ph.meter(c, (0.3, 1.6), (0.9, 1.6), "A", side=1)
    ph.wire(c, [(0.9, 1.6), (1.1, 1.6)])
    ph.resistor(c, (1.1, 1.6), (1.9, 1.6), "R", size=0.55, side=1)
    ph.wire(c, [(1.9, 1.6), (2.1, 1.6)])
    diode(c, (2.1, 1.6), (2.1, 0.0), side=1)
    ph.wire(c, [(2.1, 0.0), (0, 0.0), (0, 0.5)])
    ph.junction(c, (2.1, 1.3))
    ph.junction(c, (2.1, 0.3))
    ph.wire(c, [(2.1, 1.3), (2.8, 1.3), (2.8, 1.1)])
    ph.meter(c, (2.8, 1.1), (2.8, 0.5), "V", side=-1)
    ph.wire(c, [(2.8, 0.5), (2.8, 0.3), (2.1, 0.3)])
    c.label((0.6, 1.9), r"1.0\ \mathrm{mA} \to 10\ \mathrm{mA}", pos="above", size="footnotesize")
    c.label((3.05, 0.8), r"0.6\ \mathrm{V} \to\ ?", pos="right", size="footnotesize", color="accent")
