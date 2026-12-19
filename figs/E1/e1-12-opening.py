"""E1, Chapter 12, fig:mxw-opening. A capacitor with round plates while a current I charges it, in an oblique view
along the wire. A loop C of radius 1.25 (the plates have radius 0.95) goes round the wire. S1 is the flat disc on
C, which the wire crosses. S2 is a bag on the same edge: a tube of the radius of C that passes outside the left
plate, closed by a flat disc in the middle of the gap, so that no wire crosses it."""

from _e1_12 import K, disc, plate, ring

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A wire comes from the left and ends on the round left plate of a capacitor; a second wire leaves the right "
       "plate. An arrow on the wire marks the current I. A loop C goes round the wire. A shaded flat disc S1 fills "
       "the loop, and the wire passes through it. A second surface S2 starts on the same loop, runs to the right as "
       "a tube round the left plate, and closes with a flat disc in the gap between the plates. No wire passes "
       "through S2.")

XC, RC = 2.2, 1.25          # the loop C
XL, XR, RP = 5.6, 6.1, 0.95  # the plates
XG = 0.5 * (XL + XR + 0.06)  # the middle of the gap


@figure("e1-12-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    c.view(-0.4, 9.2, -1.75, 1.75)
    # the bag S2: a tube from C to the gap, closed by a disc in the gap
    c.region([(XC, RC), (XG, RC), (XG, -RC), (XC, -RC)], color="muted", k=0.9)
    disc(c, XG, RC, fill="muted", tone=0.86, edge="muted", width=style.CTRL)
    c.segment((XC, RC), (XG, RC), color="muted", width=style.VECTOR)
    c.segment((XC, -RC), (XG, -RC), color="muted", width=style.VECTOR)
    # the plates and the wires
    ph.wire(c, [(-0.3, 0), (XL, 0)])
    plate(c, XL, RP, +1)
    plate(c, XR, RP, -1)
    ph.wire(c, [(XR + 0.06, 0), (9.0, 0)])
    c.label((XL - K * RP, RP), "+Q", pos="above left", color="accent")
    c.label((XR + K * RP, RP), "-Q", pos="above right")
    # the flat surface S1 on C
    disc(c, XC, RC, fill="accent", tone=0.72, edge="accent", width=style.CURVE)
    c.segment((XC - 0.02, 0), (XC + K * RC + 0.4, 0), color="ink", width=style.VECTOR)
    c.point((XC, 0), r=1.4)
    ring(c, XG, RC, color="muted", width=style.CTRL, back_dash="dashed")
    ph.current(c, (0.0, 0), (1.4, 0), label="I", side=1, t=0.5, length=0.55)
    ph.current(c, (7.2, 0), (8.8, 0), label="I", side=1, t=0.5, length=0.55)
    c.label((XC - K * RC * 0.7, RC * 0.75), "C", pos="above left", color="accent")
    c.label((XC, -RC), "S_1", pos="below", color="accent")
    c.label(((XC + XG) / 2 + 0.6, RC), "S_2", pos="above", color="mutedtext")
    c.text((XG, -RC - 0.05), "gap", pos="below", color="mutedtext")
