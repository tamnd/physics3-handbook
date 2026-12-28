"""E2, Chapter 1, fig:ckt-exr-sensor. The light sensor of Exercise exr:ckt-photodiode.

(a) A photodiode in series with a source of 5.0 V and a resistor R; its cathode is towards the positive terminal, so
it has a voltage in the reverse direction, and the light makes a current flow through it from cathode to anode. The
signal is the voltage across R. (b) The model while the diode has a reverse voltage: a current source of 50 uA
beside 100 Mohm, still in series with the source and R.
"""

from _e2_01 import current_source, diode, terminal

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two circuits. In the first, a 5.0 volt source on the left, with its positive terminal at the top, is in "
       "series with a photodiode and a resistor R on the right. The photodiode is upright with its cathode at the "
       "top, towards the positive terminal, and two arrows of light fall on it. The signal is taken across R. In "
       "the second, the photodiode is replaced by a current source of 50 microamperes pointing down, beside a "
       "resistor of 100 megohms; the source and R are the same.")


def loop(c):
    ph.wire(c, [(0, 0.0), (0, 0.6)])
    ph.battery(c, (0, 0.6), (0, 1.4), r"5.0\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ph.wire(c, [(0, 1.4), (0, 2.4), (1.6, 2.4)])
    ph.wire(c, [(0, 0.0), (2.4, 0.0)])
    ph.resistor(c, (1.6, 1.1), (1.6, 0.0), "R", size=0.55, side=1)
    ph.wire(c, [(1.6, 1.1), (2.4, 1.1)])
    ph.junction(c, (1.6, 1.1))
    ph.junction(c, (1.6, 0.0))
    terminal(c, (2.4, 1.1))
    terminal(c, (2.4, 0.0))
    c.text((2.45, 0.55), "signal", pos="right", size="footnotesize")


@figure("e2-01-exr-sensor", size=(FULL, 2.2), panels=2, alt=ALT)
def exr_sensor(a, b):
    # (a) the circuit
    loop(a)
    diode(a, (1.6, 1.1), (1.6, 2.4), side=-1, light=True)
    a.caption = "the circuit"
    # (b) the model of the photodiode
    loop(b)
    ph.wire(b, [(1.6, 2.4), (2.3, 2.4), (2.3, 2.3)])
    ph.wire(b, [(1.6, 1.1), (1.6, 1.4)])
    ph.wire(b, [(1.6, 1.4), (2.3, 1.4), (2.3, 1.5)])
    current_source(b, (1.6, 2.4), (1.6, 1.4), r"50\ \mu\mathrm{A}", side=-1)
    ph.resistor(b, (2.3, 2.3), (2.3, 1.5), r"100\ \mathrm{M}\Omega", size=0.5, side=1)
    ph.junction(b, (1.6, 2.4))
    ph.junction(b, (1.6, 1.4))
    b.caption = "the model"
