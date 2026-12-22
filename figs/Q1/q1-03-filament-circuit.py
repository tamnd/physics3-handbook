"""Q1, Chapter 3, fig:bbr-filament-circuit. The circuit of the filament lab: one or two cells, a series resistor R_s
and the bulb in one loop. One multimeter reads the voltage V_b across the bulb, then the voltage V_s across the
resistor; the current is I = V_s/R_s.
"""

from phb.figlib import HALF, figure
from phb.figlib import physics as ph

ALT = ("A circuit of one loop. On the left a battery of two cells, labelled E. The top wire leads to a resistor "
       "labelled R s, and the right side holds a lamp, labelled bulb. A voltmeter labelled V s is connected across the "
       "resistor, above it, and a second voltmeter labelled V b across the lamp, to its right. An arrow labelled I on "
       "the bottom wire points to the left.")


@figure("q1-03-filament-circuit", size=(HALF, 2.0), alt=ALT)
def filament_circuit(c):
    ph.battery(c, (0, 0.4), (0, 1.2), r"\mathcal{E}", cells=2, side=1)
    ph.wire(c, [(0, 1.2), (0, 1.6), (0.5, 1.6)])
    ph.resistor(c, (0.5, 1.6), (1.7, 1.6), r"R_\mathrm{s}", side=-1)
    ph.wire(c, [(1.7, 1.6), (2.4, 1.6), (2.4, 1.2)])
    ph.lamp(c, (2.4, 1.2), (2.4, 0.4), None)
    c.text((2.1, 0.8), "bulb", pos="left", size="footnotesize")
    ph.wire(c, [(2.4, 0.4), (2.4, 0.0), (0, 0.0), (0, 0.4)])
    ph.wire(c, [(0.6, 1.6), (0.6, 2.2), (0.85, 2.2)])
    ph.meter(c, (0.85, 2.2), (1.35, 2.2), kind="V", label=r"V_\mathrm{s}", side=1)
    ph.wire(c, [(1.35, 2.2), (1.6, 2.2), (1.6, 1.6)])
    ph.wire(c, [(2.4, 1.4), (3.0, 1.4), (3.0, 1.05)])
    ph.meter(c, (3.0, 1.05), (3.0, 0.55), kind="V", label=r"V_\mathrm{b}", side=1)
    ph.wire(c, [(3.0, 0.55), (3.0, 0.2), (2.4, 0.2)])
    for p in ((0.6, 1.6), (1.6, 1.6), (2.4, 1.4), (2.4, 0.2)):
        ph.junction(c, p)
    ph.current(c, (1.6, 0.0), (0.8, 0.0), "I", t=0.5, side=-1)
