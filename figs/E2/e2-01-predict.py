"""E2, Chapter 1, fig:ckt-predict. A closed box with two terminals, read open and with a load.

Inside the box are batteries and resistors that cannot be seen. (a) A voltmeter alone across the terminals reads
6.0 V. (b) With a resistor of 1.0 kohm across the terminals as well, it reads 4.0 V. Section sec:ckt-thevenin finds
the box: 6.0 V in series with 0.50 kohm, so the load takes 6.0 V x 1.0/1.5 = 4.0 V.
"""

from _e2_01 import BOX_R, BOX_V, black_box, terminal

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

assert abs(BOX_V * 1.0 / (BOX_R + 1.0) - 4.0) < 1e-12

ALT = ("Two panels. In each, a closed grey box marked with a question mark has two terminals on its right side. "
       "In the first, a voltmeter alone across the terminals reads 6.0 volts. In the second, a resistor of 1.0 "
       "kilohm is also joined across the terminals, and the voltmeter reads 4.0 volts.")


def panel(c, reading: str, load: bool):
    black_box(c, 0, 0, 1.0, 1.6)
    c.label((0.5, 0.8), "?", pos="center", size="Large")
    terminal(c, (1.0, 1.3))
    terminal(c, (1.0, 0.3))
    ph.wire(c, [(1.0, 1.3), (1.45, 1.3)])
    ph.wire(c, [(1.0, 0.3), (1.45, 0.3)])
    ph.meter(c, (1.45, 1.3), (1.45, 0.3), "V", side=-1)
    c.label((1.45, 1.55), reading, pos="above", size="footnotesize")
    if load:
        ph.wire(c, [(1.45, 1.3), (2.5, 1.3)])
        ph.wire(c, [(1.45, 0.3), (2.5, 0.3)])
        ph.junction(c, (1.45, 1.3))
        ph.junction(c, (1.45, 0.3))
        ph.resistor(c, (2.5, 1.3), (2.5, 0.3), r"1.0\ \mathrm{k}\Omega", size=0.6, side=-1)


@figure("e2-01-predict", size=(WIDE, 1.8), panels=2, alt=ALT)
def predict(a, b):
    panel(a, r"6.0\ \mathrm{V}", False)
    a.caption = "open"
    panel(b, r"4.0\ \mathrm{V}", True)
    b.caption = "with a load"
