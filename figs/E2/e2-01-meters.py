"""E2, Chapter 1, fig:ckt-meters. The models of a multimeter on volts and on amps.

(a) On DC volts: between the probe sockets, a resistor R_in = 10 Mohm, with an ideal meter that reads the voltage
across it and takes no current. (b) On amps: a small R_in, the shunt and the fuse, between the sockets, so that the
current of the circuit goes through it; the ideal meter reads the voltage across the shunt, and the current is that
voltage over the shunt. The two models have the same shape and differ in the size of R_in.
"""

from _e2_01 import terminal

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels, each a dashed box, the multimeter, with two probe sockets on its left. In the first, on volts, "
       "a resistor R in of 10 megohms joins the two sockets, and an ideal voltmeter is across it. In the second, on "
       "amps, a small resistor R in, the shunt and the fuse, joins the sockets, a current I goes in at the top "
       "socket and out at the bottom, and an ideal voltmeter is across the shunt.")


def body(c, label: str, amps: bool):
    xm = 2.55
    ph.wire(c, [(0, 1.6), (xm, 1.6)])
    ph.wire(c, [(0, 0.2), (xm, 0.2)])
    ph.resistor(c, (0.8, 1.6), (0.8, 0.2), label, size=0.6, side=1)
    ph.meter(c, (xm, 1.6), (xm, 0.2), "V", side=-1)
    ph.junction(c, (0.8, 1.6))
    ph.junction(c, (0.8, 0.2))
    c.path([(0.3, -0.05), (xm + 0.55, -0.05), (xm + 0.55, 1.85), (0.3, 1.85)], color="muted", width=style.CTRL,
           dash="dashed", closed=True)
    if amps:
        terminal(c, (0, 1.6), "A", pos="above")
        terminal(c, (0, 0.2), r"\mathrm{COM}", pos="below")
        ph.wire(c, [(-1.1, 1.6), (-0.05, 1.6)])
        ph.wire(c, [(-1.1, 0.2), (-0.05, 0.2)])
        ph.current(c, (-1.0, 1.6), (-0.45, 1.6), "I", side=1)
        ph.current(c, (-0.45, 0.2), (-1.0, 0.2), "I", side=1)
    else:
        terminal(c, (0, 1.6), "V", pos="left")
        terminal(c, (0, 0.2), r"\mathrm{COM}", pos="left")
    c.text(((0.3 + xm + 0.55) / 2, 1.85), "multimeter", pos="above", size="footnotesize")


@figure("e2-01-meters", size=(FULL, 2.0), panels=2, alt=ALT)
def meters(a, b):
    body(a, r"R_\mathrm{in} = 10\ \mathrm{M}\Omega", False)
    a.caption = "on DC volts"
    body(b, r"R_\mathrm{in}", True)
    b.caption = "on amps"
