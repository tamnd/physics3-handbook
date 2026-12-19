"""E1, Chapter 7, fig:mag-loudspeaker. The voice coil of a loudspeaker in a radial field.

(a) A section through the axis: a ring magnet between two iron plates and an iron core, the narrow gap between the
core and the front plate, the voice coil in the gap (its section as crosses on one side and dots on the other), and
the cone. B points along the radius across the gap. (b) The coil seen from the front (along the axis, toward the
listener = out of the page): B outward along the radius, the current with the clock. At the top, dl = +x and B = +y:
dl x B = +z, out of the page, at every piece.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from _e1_07 import outof

assert np.cross([1.0, 0, 0], [0, 1.0, 0])[2] > 0

ALT = ("Two panels. The first is a loudspeaker cut in half: a ring magnet between iron plates, an iron core in the "
       "middle, a narrow gap between the core and the front plate, a voice coil in the gap, and a cone fixed to "
       "the coil. Arrows across the gap show the field along the radius. The second shows the coil from the front: "
       "a circle with the current going round in the sense of a clock and short arrows of the field pointing "
       "outward from the centre. Dots in circles at the pieces of the coil show that every force points out of "
       "the page, toward the listener.")

IRON = tint("ink", 0.7)
MAG = tint("accent", 0.75)


@figure("e1-07-loudspeaker", size=(FULL * 0.95, 2.4), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def speaker(a, b):
    # (a) section, axis horizontal (y = 0), the front toward +x
    for s in (1, -1):
        # back plate, magnet ring, front plate
        a.polygon([(-1.2, s * 0.0), (-1.0, s * 0.0), (-1.0, s * 1.4), (-1.2, s * 1.4)], fill=IRON, color="ink",
                  width=style.CTRL)
        a.polygon([(-1.0, s * 0.6), (-0.4, s * 0.6), (-0.4, s * 1.4), (-1.0, s * 1.4)], fill=MAG, color="ink",
                  width=style.CTRL)
        a.polygon([(-0.4, s * 0.48), (-0.2, s * 0.48), (-0.2, s * 1.4), (-0.4, s * 1.4)], fill=IRON, color="ink",
                  width=style.CTRL)
        # the voice coil in the gap: crosses above, dots below (the current with the clock seen from the front)
        a.polygon([(-0.45, s * 0.34), (0.1, s * 0.34), (0.1, s * 0.42), (-0.45, s * 0.42)], fill="white",
                  color="ink", width=style.CTRL)
        # the cone from the coil out to the rim
        a.path([(0.1, s * 0.38), (1.3, s * 1.5)], color="ink", width=1.2)
    # the core along the axis
    a.polygon([(-1.0, -0.3), (-0.2, -0.3), (-0.2, 0.3), (-1.0, 0.3)], fill=IRON, color="ink", width=style.CTRL)
    for s in (1, -1):
        a.arrow((-0.3, s * 0.3), (-0.3, s * 0.48), color="accent", width=style.CTRL)
    a.text((-0.7, 1.0), "magnet", pos="center", size="footnotesize")
    a.text((-0.6, 0.0), "iron", pos="center", size="footnotesize")
    a.text((0.9, 1.0), "cone", pos="right", size="small")
    a.text((0.1, 0.38), "coil", pos="above right", size="small")
    a.arrow((1.5, 0), (2.0, 0), color="ink", width=style.VECTOR, label=r"\mathbf{F}", pos="above")
    a.caption = "cut in half"

    # (b) the coil from the front
    R = 1.0
    b.circle((0, 0), R, color="ink", width=1.6)
    b.circle((0, 0), 0.62, color="muted", width=style.CONSTR, fill=tint("ink", 0.85))
    for k in range(8):
        t = math.radians(45 * k + 22.5)
        u = np.array([math.cos(t), math.sin(t)])
        b.arrow(0.7 * u, 1.35 * u, color="accent", width=style.CTRL)
    for k in range(4):
        t = math.radians(90 * k)
        u = np.array([math.cos(t), math.sin(t)])
        outof(b, 1.0 * u, r=0.08, color="ink")
    b.label((1.35 * math.cos(math.radians(22.5)), 1.35 * math.sin(math.radians(22.5))), r"\mathbf{B}",
            pos="right", color="accent")
    # the current with the clock, an arc arrow outside the coil
    t = np.radians(np.linspace(150, 100, 30))
    b.path(np.stack([1.18 * np.cos(t), 1.18 * np.sin(t)], axis=1), color="ink", width=style.VECTOR, arrow="->")
    b.label((1.18 * math.cos(math.radians(150)), 1.18 * math.sin(math.radians(150))), "I", pos="left")
    b.caption = "the coil from the front"
