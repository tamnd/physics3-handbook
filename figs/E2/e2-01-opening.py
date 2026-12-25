"""E2, Chapter 1, fig:ckt-opening. A 9 V battery read with a voltmeter, with no load and with five loads.

(a) The set-up: the battery, a voltmeter across its terminals, and a load R that a switch joins for a few seconds.
(b) The reading against the current. The readings are simulated from the model of fig:ckt-real-source,
E = 9.40 V and r = 4.0 ohm, so I = E/(R + r) and V = E - I r. The loads 1000, 470, 220, 100 and 47 ohm give
9.36, 9.32, 9.23, 9.04 and 8.66 V at 9.4, 19.8, 42.0, 90.4 and 184 mA. They fall on a straight line.
"""

from _e2_01 import EMF, LOADS, R_INT

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CURRENTS = [EMF / (r + R_INT) for r in LOADS]                 # A
READINGS = [EMF - i * R_INT for i in CURRENTS]                # V
assert abs(CURRENTS[3] - 0.0904) < 1e-4 and abs(READINGS[3] - 9.04) < 0.005
assert abs(READINGS[-1] - 8.663) < 0.001 and abs(READINGS[0] - 9.363) < 0.001

ALT = ("Two panels. The first is a circuit: a 9 volt battery, a voltmeter across its two terminals, and a load "
       "resistor R joined across them through a switch. The second is a graph of the voltmeter reading against the "
       "current, marked simulated. Six points: 9.40 volts with no load, then 9.36, 9.32, 9.23, 9.04 and 8.66 volts "
       "for loads of 1000, 470, 220, 100 and 47 ohms, at currents from 9 to 184 milliamperes. The points lie on a "
       "straight line that falls with the current.")


@figure("e2-01-opening", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def opening(a, b):
    # (a) the set-up
    ph.battery(a, (0, 0.3), (0, 1.5), r"9\ \mathrm{V}", size=0.14, plate=0.24, side=1)
    ph.wire(a, [(0, 1.5), (0, 2.0), (2.0, 2.0)])
    ph.wire(a, [(0, 0.3), (0, 0.0), (2.0, 0.0)])
    ph.meter(a, (0.9, 2.0), (0.9, 0.0), "V", side=-1)
    ph.junction(a, (0.9, 2.0))
    ph.junction(a, (0.9, 0.0))
    ph.switch(a, (2.0, 2.0), (2.0, 1.3), side=-1)
    ph.resistor(a, (2.0, 1.3), (2.0, 0.0), "R", size=0.7, side=-1)
    a.caption = "the set-up"
    # (b) the readings
    f = ph.Frame(b, (0, 200), (8.5, 9.5), box=(0, 0, 3.0, 2.0))
    f.axes("I", "V", "mA", "V", xticks=[0, 50, 100, 150, 200], yticks=[8.5, 9.0, 9.5])
    f.curve(lambda i: EMF - i / 1000 * R_INT, 0, 200, color="muted", width=style.CTRL, dash="dashed")
    f.point(0, EMF)
    for r, i, v in zip(LOADS, CURRENTS, READINGS, strict=True):
        f.point(1000 * i, v)
        b.label(f(1000 * i, v), rf"{r:.0f}\ \Omega", pos="above right" if r > 500 else "below left" if r < 200 else "below", size="footnotesize")
    b.text(f(120, 9.38), "simulated", pos="center", size="footnotesize", color="muted")
    b.caption = "the reading against the current"
