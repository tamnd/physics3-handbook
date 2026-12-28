"""R1, Chapter 4, fig:lrt-exr-lamps and exr:lrt-two-lamps. Two lamps 900 m apart on the ground flash at once by its
clocks, and a rocket moves from the rear lamp toward the front lamp at 0.6c. Not to scale across.
"""

from _r1_04 import lamp, rocket

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D = 3.0                           # units of the drawing for the 900 m

ALT = ("Two lamps on the ground, 900 metres apart, both flashing: the rear lamp on the left and the front lamp on "
       "the right. A rocket above the rear lamp moves to the right, toward the front lamp, at 0.6 c.")


@figure("r1-04-exr-lamps", size=(0.8 * FULL, 1.5), alt=ALT)
def exr_lamps(c):
    c.view(-0.7, D + 0.7, -0.75, 1.05)
    ph.ground(c, -0.5, D + 0.5, 0.0)
    for x, word in ((0.0, "rear lamp"), (D, "front lamp")):
        c.segment((x, 0.0), (x, 0.2), color="ink", width=style.VECTOR)
        lamp(c, (x, 0.27))
        c.text((x, 0.0), word, pos="below", gap=12)
    ph.dimension(c, (0.0, -0.52), (D, -0.52), r"900\ \mathrm{m}", offset=-0.0001, ext=False)
    rocket(c, 0.35, 0.75, length=0.6, h=0.2)
    c.arrow((0.45, 0.75), (1.15, 0.75), color="ink", width=style.VECTOR, label=r"0.6c", pos="right")
