"""R1, Chapter 1, fig:gal-lab-setup and lab:gal-cable. The set-up of the cable lab, as a plan, not to scale: a
Raspberry Pi Pico gives out the edges of its ring oscillator on GP21 (GPOUT0). From GP21 one resistor of 50 ohm
feeds the short coaxial cable of 1 m, which ends at GP16, and another feeds the long cable of 50 m (drawn as a coil),
which ends at GP17. The cables are thick lines in the accent colour; the shields go to ground (the caption says so).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A plan of the lab. A board labelled Raspberry Pi Pico has three pins: GP21 on its right side, GP16 on its "
       "top and GP17 on its bottom. From GP21 a wire splits into two. The upper branch goes through a resistor of "
       "50 ohms into a short cable of 1 metre that loops back over the board to GP16. The lower branch goes through "
       "a second resistor of 50 ohms into a long cable of 50 metres, drawn as a coil, that loops back under the "
       "board to GP17.")

CABLE = 2.4                        # the width of a cable, in points


def resistor(c, p, q):
    """A resistor as a white box between p and q (a vertical part of a wire)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    c.polygon([p + (-0.08, 0), p + (0.08, 0), q + (0.08, 0), q + (-0.08, 0)], color="ink", width=ph.PART,
              fill="white")


@figure("r1-01-lab-setup", size=(FULL, 2.6), alt=ALT)
def lab_setup(c):
    # the board
    c.rounded_rect(0.0, 0.4, 1.7, 1.4, 0.08, color="ink", width=ph.PART, fill="white")
    c.text((0.85, 0.9), "Raspberry Pi Pico", pos="center")
    pin21, pin16, pin17 = (1.7, 0.9), (0.85, 1.4), (0.85, 0.4)
    for p in (pin21, pin16, pin17):
        c.point(p, r=2.0)
    c.text(pin21, "GP21", pos="above right", gap=3)
    c.text(pin16, "GP16", pos="below", gap=4)
    c.text(pin17, "GP17", pos="above", gap=4)
    # the wire from GP21 to the two resistors
    node = (2.2, 0.9)
    c.segment(pin21, node, color="ink", width=style.VECTOR)
    c.point(node, r=1.6)
    c.segment(node, (2.2, 1.15), color="ink", width=style.VECTOR)
    resistor(c, (2.2, 1.15), (2.2, 1.55))
    c.segment(node, (2.2, 0.65), color="ink", width=style.VECTOR)
    resistor(c, (2.2, 0.65), (2.2, 0.25))
    c.label((2.3, 1.35), r"50\ \Omega", pos="right")
    c.label((2.3, 0.45), r"50\ \Omega", pos="right")
    # the short cable, back over the board to GP16
    c.path([(2.2, 1.55), (2.2, 1.9), (0.85, 1.9), pin16], color="accent", width=CABLE)
    c.label((1.5, 1.9), r"1\ \mathrm{m}", pos="above", color="accent")
    # the long cable as a coil, back under the board to GP17
    c.path([(2.2, 0.25), (2.2, -0.1), (3.2, -0.1)], color="accent", width=CABLE)
    for k in range(5):
        c.circle((3.5 + 0.15 * k, -0.1), 0.32, color="accent", width=1.4)
    c.path([(4.1, -0.1), (4.5, -0.1), (4.5, -0.75), (0.85, -0.75), pin17], color="accent", width=CABLE)
    c.label((3.8, 0.22), r"50\ \mathrm{m}", pos="above", color="accent")
