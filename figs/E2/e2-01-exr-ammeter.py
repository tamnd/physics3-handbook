"""E2, Chapter 1, fig:ckt-exr-ammeter. The circuit of Exercise exr:ckt-ammeter.

(a) Three cells, E = 4.5 V and r = 0.60 ohm in all, drive 22 ohm through an ammeter with R_in = 1.0 ohm: the reading
is 4.5/23.6 A = 191 mA, against 199 mA with no meter. (b) The same circuit with no ammeter and a voltmeter of 10 Mohm
across the resistor: it reads 4.38 V, and 4.38 V/22 ohm = 199 mA.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert round(1000 * 4.5 / 23.6) == 191 and round(1000 * 4.5 / 22.6) == 199 and abs(4.5 * 22 / 22.6 - 4.38) < 0.005

ALT = ("Two circuits. In the first, a battery of three cells, 4.5 volts with 0.60 ohms inside, drives a current "
       "round a loop through an ammeter with an input resistance of 1.0 ohm and a resistor of 22 ohms. In the "
       "second, the ammeter is taken out, and a voltmeter is joined across the 22 ohm resistor.")


def battery(c):
    ph.battery(c, (0, 0.5), (0, 1.5), r"4.5\ \mathrm{V}", cells=3, size=0.1, plate=0.2, side=1)
    c.label((-0.3, 0.7), r"r = 0.60\ \Omega", pos="left", size="footnotesize")
    ph.wire(c, [(0, 1.5), (0, 2.0)])
    ph.wire(c, [(0, 0.5), (0, 0.0), (1.8, 0.0), (1.8, 0.4)])
    ph.resistor(c, (1.8, 1.6), (1.8, 0.4), r"22\ \Omega", size=0.6, side=-1)


@figure("e2-01-exr-ammeter", size=(FULL, 2.0), panels=2, alt=ALT)
def exr_ammeter(a, b):
    # (a) with the ammeter
    battery(a)
    ph.wire(a, [(0, 2.0), (0.6, 2.0)])
    ph.meter(a, (0.6, 2.0), (1.2, 2.0), "A", r=0.2)
    ph.wire(a, [(1.2, 2.0), (1.8, 2.0), (1.8, 1.6)])
    a.label((0.9, 2.2), r"R_\mathrm{in} = 1.0\ \Omega", pos="above", size="footnotesize")
    a.caption = "with an ammeter"
    # (b) with a voltmeter
    battery(b)
    ph.wire(b, [(0, 2.0), (1.8, 2.0), (1.8, 1.6)])
    ph.wire(b, [(1.8, 1.6), (2.6, 1.6), (2.6, 1.3)])
    ph.wire(b, [(1.8, 0.4), (2.6, 0.4), (2.6, 0.7)])
    ph.meter(b, (2.6, 1.3), (2.6, 0.7), "V", r=0.2)
    ph.junction(b, (1.8, 1.6))
    ph.junction(b, (1.8, 0.4))
    b.caption = "with a voltmeter"
