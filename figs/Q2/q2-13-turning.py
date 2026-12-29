"""Q2, Chapter 13, fig:tdp-turning. A spin and a weak field from above, with a field that stands still and with one that turns.
"""

import math

from phb.figlib import FULL, figure, style

ANGLES = (90, 0, -90, -180)  # a proton runs clockwise when it is seen from above
assert ANGLES[0] - ANGLES[2] == 180
ALT = ("Two rows of four circles, a spin seen from above at four moments of one turn. In each row the black arrow of the spin points up, "
       "right, down and left. In row a the red arrow of the weak field always points to the right, so the angle between the two is 90, 0, 90 and 180 degrees. In row b "
       "the red arrow points right, down, left and up, and the angle is always 90 degrees.")


@figure("q2-13-turning", size=(FULL, 3.0), panels=2, cols=1, alt=ALT)
def turning(a, b):
    for c, turns in ((a, False), (b, True)):
        for k, s in enumerate(ANGLES):
            m = (2.9 * k, 0)
            c.circle(m, 1.0, color="muted", width=style.AXIS)
            f = math.radians(s - 90 if turns else 0)
            c.arrow(m, (m[0] + 0.62 * math.cos(f), 0.62 * math.sin(f)), color="accent", width=1.4 * style.CURVE)
            f = math.radians(s)
            c.arrow(m, (m[0] + math.cos(f), math.sin(f)), color="ink", width=style.CURVE)
            c.label((m[0], -1.0), ("0", r"\tfrac14", r"\tfrac12", r"\tfrac34")[k], pos="below", gap=5)
        c.arc((0, 0), 1.18, 38, 80, color="muted", width=style.AXIS, arrow="<-")
        c.view(-1.3, 10.0, -1.55, 1.3)
    a.caption, b.caption = "the field stands still", "the field turns with the spin"
