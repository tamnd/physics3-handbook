"""R1, Chapter 4, fig:lrt-across and ex:lrt-sideways-probe. A probe sent across the line of motion
(eq:lrt-add-across).

(a) The frame of the rocket: the rocket at rest, the probe leaves at 0.6c at a right angle.
(b) The frame of the Earth: the rocket moves at 0.6c; the probe has 0.6c along the line and 0.48c across it, so it
moves at 0.768c at 38.7 degrees. The Galilean velocity (dashed) has 0.6c across, 0.849c at 45 degrees.
Velocities are drawn as arrows, with K units of the drawing for the speed c.
"""

from _r1_04 import rocket
from _r1_04b import ANGLE, SPEED, UX, UY

from phb.figlib import FULL, figure, style

K = 2.0                           # units of the drawing for the speed c
NUM = {"s": f"{SPEED:.3f}", "a": f"{ANGLE:.1f}", "y": f"{UY:.2f}"}
assert NUM == {"s": "0.768", "a": "38.7", "y": "0.48"}

ALT = ("Two panels side by side. In the first, the frame of the rocket, the rocket is at rest and points to the "
       "right. A probe leaves it straight up, at a right angle, with the speed 0.6 c. In the second, the frame of "
       "the Earth, the rocket moves to the right at 0.6 c. The velocity of the probe is an arrow up and to the "
       "right with the speed 0.768 c, at 38.7 degrees to the line of motion. Its parts are 0.6 c along the line "
       "and 0.48 c across it, drawn dashed. A dashed arrow shows the Galilean answer, 0.6 c along and 0.6 c "
       "across, at 45 degrees.")


@figure("r1-04-across", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def across(a, b):
    for c in (a, b):
        c.view(-0.9, 1.9, -0.45, 1.5)
    # (a) the frame of the rocket
    rocket(a, 0.0, 0.0, length=0.6, h=0.2)
    a.arrow((-0.15, 0.12), (-0.15, 0.12 + K * 0.6), color="accent", width=style.VECTOR, label=r"0.6c",
            pos="right")
    a.caption = "the frame of the rocket"
    # (b) the frame of the Earth
    rocket(b, 0.0, 0.0, length=0.6, h=0.2)
    b.arrow((0.08, 0.0), (0.08 + K * 0.3, 0.0), color="ink", width=style.VECTOR, label=r"0.6c", pos="below")
    o = (-0.15, 0.12)
    tip = (o[0] + K * UX, o[1] + K * UY)
    gal = (o[0] + K * 0.6, o[1] + K * 0.6)
    b.segment(o, (tip[0], o[1]), color="muted", width=style.CONSTR, dash="dashed")
    b.segment((tip[0], o[1]), tip, color="muted", width=style.CONSTR, dash="dashed")
    b.label((tip[0], o[1] + K * UY / 2), r"0.48c", pos="right", gap=3)
    b.arrow(o, gal, color="ink", width=style.CONSTR, dash="dashed")
    b.label(gal, r"0.849c", pos="above", gap=3)
    b.arrow(o, tip, color="accent", width=style.VECTOR)
    b.label(tip, NUM["s"] + "c", pos="right", color="accent", gap=3)
    b.label((o[0] + 0.55, o[1] + 0.16), NUM["a"] + r"^\circ", pos="right", gap=2)
    b.caption = "the frame of the Earth"
