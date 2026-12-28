"""E2, Chapter 2, fig:sig-rc-filters. The RC low-pass and the RC high-pass, each driven by a source of a sine and
read at a pair of open terminals: in (a) the output is across the capacitor, in (b) across the resistor.
"""

from _e2_01 import ground, terminal
from _e2_02 import ac_source

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("Two circuits. In the first, the low-pass filter, a source of a sine V in feeds a resistor R in series and "
       "then a capacitor C to ground, and the output V out is taken across the capacitor. In the second, the "
       "high-pass filter, the capacitor comes first in series and the resistor goes to ground, and the output V out "
       "is taken across the resistor.")


def filt(c, first, second, top: str, down: str):
    ac_source(c, (0, 0), (0, 1.2), r"\hat{V}_\mathrm{in}", side=1)
    ph.wire(c, [(0, 1.2), (0.2, 1.2)])
    first(c, (0.2, 1.2), (1.1, 1.2), top, side=1)
    ph.wire(c, [(1.1, 1.2), (1.9, 1.2)])
    second(c, (1.4, 1.2), (1.4, 0.0), down, side=-1)
    ph.junction(c, (1.4, 1.2))
    ph.junction(c, (1.4, 0.0))
    ph.wire(c, [(0, 0), (1.9, 0)])
    terminal(c, (1.9, 1.2))
    terminal(c, (1.9, 0.0))
    c.label((1.9, 0.6), r"\hat{V}_\mathrm{out}", pos="right", size="footnotesize")
    ground(c, (0.7, 0.0))


def resistor(c, p, q, label, side):
    ph.resistor(c, p, q, label, size=0.6, side=side)


def capacitor(c, p, q, label, side):
    ph.capacitor(c, p, q, label, side=side)


@figure("e2-02-rc-filters", size=(WIDE, 1.8), panels=2, alt=ALT)
def rc_filters(a, b):
    filt(a, resistor, capacitor, "R", "C")
    a.caption = "low-pass"
    filt(b, capacitor, resistor, "C", "R")
    b.caption = "high-pass"
