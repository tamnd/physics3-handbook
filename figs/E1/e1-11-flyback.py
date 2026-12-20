"""E1, Chapter 11, fig:lac-flyback. (a) A switch opens in a circuit with a coil: the current cannot stop at once, so
the coil drives it on through the air of the gap, as a spark. (b) A diode across the coil, pointing up (it blocks the
battery): when the switch opens, the current of the coil goes round through the diode and dies away in the resistance
of the coil, with no spark."""

from _e1_11 import diode

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two circuits, each with a battery, a switch and a coil with its resistance. In the first the switch has "
       "opened, and a jagged spark jumps across the gap of the switch. In the second a diode sits across the coil, "
       "and the current of the coil goes round through the diode, shown by arrows, while the switch is open.")


def circuit(c):
    ph.battery(c, (0, 0), (0, 1.8), r"\mathcal{E}", side=1)
    ph.switch(c, (0, 1.8), (1.2, 1.8), "S", side=1)
    ph.wire(c, [(1.2, 1.8), (2.4, 1.8)])
    ph.inductor(c, (2.4, 1.8), (2.4, 0.9), "L", size=0.7, loops=5, side=-1)
    ph.resistor(c, (2.4, 0.9), (2.4, 0), "R", size=0.6, side=-1)
    ph.wire(c, [(2.4, 0), (0, 0)])


@figure("e1-11-flyback", size=(FULL, 2.0), panels=2, alt=ALT)
def flyback(a, b):
    circuit(a)
    xs = [0.92, 0.98, 1.02, 1.08, 1.12, 1.18]
    ys = [1.8, 1.92, 1.76, 1.95, 1.8, 1.85]
    a.path(list(zip(xs, ys, strict=True)), color="accent", width=style.CURVE)
    a.text((1.05, 2.2), "spark", pos="above", size="small", color="accent")
    a.caption = "no diode"

    circuit(b)
    ph.wire(b, [(1.8, 1.8), (1.8, 1.4)])
    diode(b, (1.8, 0.4), (1.8, 1.4))
    ph.wire(b, [(1.8, 0.4), (1.8, 0)])
    ph.junction(b, (1.8, 1.8))
    ph.junction(b, (1.8, 0))
    ph.current(b, (2.4, 1.6), (2.4, 0.2), "I", t=0.5, side=1, off=0.35)
    ph.current(b, (1.8, 0.2), (1.8, 0.6), None, t=0.5, side=1)
    b.caption = "with a diode"
