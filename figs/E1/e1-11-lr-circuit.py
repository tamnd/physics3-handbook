"""E1, Chapter 11, fig:lac-lr-circuit. The LR circuit: a battery of emf E, a two-way switch, a resistor R and an
inductor L in one loop. In position 1 the battery drives the current; in position 2 the battery is out and the coil
drives the current round the loop of R and L with no battery. The arrow I is the positive direction of the current."""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A circuit loop. A battery on the left. At the top left a two-way switch: in position 1 it joins the battery "
       "to the loop, and in position 2 it joins the loop to a wire that goes straight down to the bottom, past the "
       "battery. A resistor R is along the top and an inductor L is on the right side. An arrow I shows the current "
       "going round the loop clockwise.")


@figure("e1-11-lr-circuit", size=(WIDE, 2.2), alt=ALT)
def lr_circuit(c):
    ph.battery(c, (0, 0), (0, 2), r"\mathcal{E}", side=1)
    ph.wire(c, [(0, 2), (0.7, 2)])
    p1, p2, pivot = (0.7, 2), (1.05, 1.35), (1.5, 2)
    c.point(p1, color="ink", r=1.6)
    c.point(p2, color="ink", r=1.6)
    c.point(pivot, color="ink", r=1.6)
    c.segment(pivot, (p1[0] + 0.05, p1[1] + 0.12), color="ink", width=1.0)
    c.segment(pivot, (p2[0] + 0.06, p2[1] + 0.1), color="muted", width=style.CTRL, dash="dashed")
    c.label(p1, "1", pos="above")
    c.label(p2, "2", pos="left")
    ph.wire(c, [p2, (1.05, 0)])
    ph.junction(c, (1.05, 0))
    ph.wire(c, [pivot, (2.0, 2)])
    ph.resistor(c, (2.0, 2), (3.4, 2), "R")
    ph.wire(c, [(3.4, 2), (3.8, 2)])
    ph.inductor(c, (3.8, 2), (3.8, 0), "L", size=1.0, loops=5, side=-1)
    ph.wire(c, [(3.8, 0), (0, 0)])
    ph.current(c, (3.8, 2), (3.8, 0), "I", t=0.15, side=-1)
    c.text((0.85, 2.35), "S", pos="above")
