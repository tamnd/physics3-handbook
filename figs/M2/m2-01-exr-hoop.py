"""M2, Chapter 1, fig:sho-exr-hoop, for exr:sho-hoop. Two physical pendulums of radius R.

(a) A thin hoop hangs on a nail at its top; its centre of mass is at its centre, at the distance R below the nail.
(b) A uniform disc hangs on a pin through a hole at its rim; its centre of mass is also R below the pin.
"""

from _m2_01 import BODY

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R = 0.9

ALT = ("(a) A thin ring hangs on a nail at its top. Its centre is marked as the centre of mass, and a line from the "
       "nail to the centre is labelled R. (b) A flat disc of the same radius hangs on a pin through a hole at its "
       "edge, with its centre marked as the centre of mass and a line from the pin to the centre labelled R.")


@figure("m2-01-exr-hoop", size=(FULL * 0.8, 2.4), panels=2, alt=ALT)
def hoop(a, b):
    for c, disc in ((a, False), (b, True)):
        ctr = (0.0, -R)
        if disc:
            c.circle(ctr, R, color="ink", width=style.CURVE, fill=BODY)
        else:
            c.circle(ctr, R, color="ink", width=ph.PART)
        c.circle((0.0, 0.0), 0.04, color=None, fill="ink")
        c.segment((0.0, 0.0), ctr, color="ink", width=style.CTRL)
        c.label((0.0, -R / 2), "R", pos="right", gap=2)
        ph.cm_mark(c, ctr, r=0.08)
    a.caption = "a hoop"
    b.caption = "a disc"
