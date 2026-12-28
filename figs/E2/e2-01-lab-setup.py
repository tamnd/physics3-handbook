"""E2, Chapter 1, fig:ckt-lab-setup. The set-up of lab:ckt-battery-thevenin.

(a) The battery, the multimeter on DC volts across its terminals, and a load R that a push button joins for a few
seconds, long enough to read. (b) The box: the closed box of a friend in the place of the battery, with the
meter across its terminals and one load at a time.
"""

from _e2_01 import black_box, terminal

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two panels. The first is a circuit: a 9 volt battery, a voltmeter across its terminals, and a load "
       "resistor R joined across them through a push button. The second is a closed grey box with two terminals a "
       "and b; a voltmeter is across the terminals, and a load R is joined across them through a push button.")


def meter_and_load(c, x0: float):
    ph.wire(c, [(x0, 2.0), (x0 + 2.0, 2.0)])
    ph.wire(c, [(x0, 0.0), (x0 + 2.0, 0.0)])
    ph.meter(c, (x0 + 0.9, 2.0), (x0 + 0.9, 0.0), "V", side=-1)
    ph.junction(c, (x0 + 0.9, 2.0))
    ph.junction(c, (x0 + 0.9, 0.0))
    ph.switch(c, (x0 + 2.0, 2.0), (x0 + 2.0, 1.3), side=-1)
    ph.resistor(c, (x0 + 2.0, 1.3), (x0 + 2.0, 0.0), "R", size=0.7, side=-1)


@figure("e2-01-lab-setup", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.25), alt=ALT)
def lab_setup(a, b):
    # (a) the battery
    ph.battery(a, (0, 0.3), (0, 1.5), r"9\ \mathrm{V}", size=0.14, plate=0.24, side=1)
    ph.wire(a, [(0, 1.5), (0, 2.0)])
    ph.wire(a, [(0, 0.3), (0, 0.0)])
    meter_and_load(a, 0.0)
    a.caption = "the battery"
    # (b) the box of a friend
    black_box(b, -0.6, -0.2, 0.3, 2.2, "?")
    terminal(b, (0.3, 2.0), "a", pos="above right")
    terminal(b, (0.3, 0.0), "b", pos="below right")
    meter_and_load(b, 0.3)
    b.caption = "the box"
