"""E1, Chapter 6, fig:cur-rc-circuit. The RC circuit: a source, a switch, a resistor and a capacitor.

With the switch at a, the source E charges C through R. With the switch at b, the source is out of the loop, and C
discharges through R. The current I is positive in the direction of the arrow, and Q is the charge on the upper
plate.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A circuit. A source script E on the left has its plus plate up. Its top wire goes to the contact a of a "
       "switch with two positions. The blade of the switch turns about a pivot; it now touches a, and a dashed "
       "line shows its other position on the contact b. The contact b is joined straight to the bottom wire. From "
       "the pivot the wire goes through the resistor R to the capacitor C, which stands between the top wire and "
       "the bottom wire. The upper plate has the charge plus Q and the lower plate minus Q. An arrow I on the wire "
       "between R and C points towards the capacitor.")


@figure("e1-06-rc-circuit", size=(FULL, 1.9), alt=ALT)
def rc_circuit(c):
    ca, cb, pivot = (0.9, 2.0), (0.9, 1.5), (1.5, 1.75)
    ph.battery(c, (0, 0.5), (0, 1.3), r"\mathcal{E}", size=0.12, plate=0.22, side=1)
    ph.wire(c, [(0, 1.3), (0, 2.0), ca])
    ph.wire(c, [(0, 0.5), (0, 0.0), (3.6, 0.0)])
    ph.wire(c, [cb, (0.9, 0.0)])
    ph.junction(c, (0.9, 0.0))
    c.path([pivot, (0.93, 1.99)], color="ink", width=1.0)
    c.path([pivot, (0.95, 1.52)], color="muted", width=style.CONSTR, dash="dashed")
    c.point(ca, r=1.6)
    c.point(cb, r=1.6)
    c.point(pivot, r=1.6)
    c.label(ca, "a", pos="above")
    c.label(cb, "b", pos="left")
    ph.wire(c, [pivot, (1.9, 1.75), (1.9, 2.0), (2.2, 2.0)])
    ph.resistor(c, (2.2, 2.0), (3.0, 2.0), "R", size=0.7, side=1)
    ph.wire(c, [(3.0, 2.0), (3.6, 2.0)])
    ph.capacitor(c, (3.6, 2.0), (3.6, 0.0), "C", size=0.16, plate=0.22, side=1)
    c.label((3.38, 1.08), "+Q", pos="left", size="footnotesize")
    c.label((3.38, 0.92), "-Q", pos="left", size="footnotesize")
    ph.current(c, (3.0, 2.0), (3.6, 2.0), "I", t=0.5, side=1)
