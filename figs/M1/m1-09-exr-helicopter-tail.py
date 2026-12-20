"""M1, Chapter 9, fig:exr-helicopter-tail (exr:helicopter-tail). A helicopter seen from above: the engine turns the
main rotor at 30 rad/s with 600 kW, and the tail rotor 7.5 m from the main shaft pushes sideways."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("A helicopter seen from above. The main rotor blades turn counterclockwise round the shaft, with a curved "
       "arrow. A long tail goes to the right; at its end, 7.5 metres from the shaft, the tail rotor pushes with a "
       "force arrow F at right angles to the tail.")


@figure("m1-09-exr-helicopter-tail", size=(WIDE, 1.8), alt=ALT)
def heli(c):
    c.rounded_rect(-1.0, -0.45, 1.0, 0.45, 0.4, color="ink", width=style.VECTOR, fill=tint("muted", 0.7))
    c.polygon([(0.9, -0.12), (5.0, -0.06), (5.0, 0.06), (0.9, 0.12)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.7))
    for a in (20, 110, 200, 290):
        r = math.radians(a)
        c.segment((0, 0), (2.6 * math.cos(r), 2.6 * math.sin(r)), color="ink", width=2.6)
    c.circle((0, 0), 0.12, color="ink", width=style.CTRL, fill="white")
    c.arc((0, 0), 2.85, 30, 75, color="accent", width=style.CURVE, arrow="->")
    c.label((2.85 * math.cos(math.radians(52)), 2.85 * math.sin(math.radians(52))), r"\omega", pos="above right",
            color="accent")
    c.segment((5.0, -0.5), (5.0, 0.5), color="ink", width=2.0)
    c.arrow((5.0, 0.0), (5.0, 1.1), color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="right")
    c.helper((0, -1.0), (5.0, -1.0))
    c.label((2.5, -1.0), r"7.5\ \mathrm{m}", pos="below", size="footnotesize")
