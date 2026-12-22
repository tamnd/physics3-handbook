"""S14, Chapter 1, fig:msr-base-units. The three base units of mechanics and what sets each one (SI brochure, BIPM 2019).

(a) The second: a clock counts the waves of the light (microwaves) that caesium atoms give out. (b) The metre: the
distance that light travels in a fixed part of a second. (c) The kilogram: a balance in which an electric force on a
coil in a magnet holds up the mass, tied to the Planck constant. The drawings are pictures of the ideas, not of real
instruments, and the numbers of the definitions are in the text.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three panels. (a) An atom drawn as a dot with a ring sends a wave to a clock face. (b) A lamp sends a beam of "
       "light along a dimension line marked 1 m. (c) A balance holds a block marked 1 kg on one side and a coil "
       "between two magnets on the other side.")


@figure("s14-01-base-units", size=(FULL, 1.9), panels=3, alt=ALT)
def base_units(a, b, c):
    # (a) the second
    a.circle((0, 0), 0.32, color="ink", width=style.VECTOR)
    a.point((0, 0), color="accent", r=2.4)
    xs = np.linspace(0.45, 2.0, 200)
    a.path(np.stack([xs, 0.12 * np.sin(2 * np.pi * (xs - 0.45) / 0.13)], axis=1), color="accent", width=style.VECTOR)
    a.circle((2.5, 0), 0.42, color="ink", width=style.VECTOR, fill="white")
    a.path([(2.5, 0), (2.5, 0.3)], color="ink", width=style.VECTOR)
    a.path([(2.5, 0), (2.7, -0.1)], color="ink", width=style.VECTOR)
    a.text((0, -0.32), "caesium atom", pos="below")
    a.text((2.5, -0.42), "clock", pos="below")
    a.text((1.25, 0.75), "second", pos="center")
    # (b) the metre
    b.circle((0, 0), 0.2, color="ink", width=style.VECTOR, fill="accent!25")
    b.arrow((0.25, 0), (2.7, 0), color="accent", width=style.CURVE)
    b.text((1.45, 0), "light", pos="above")
    ph.dimension(b, (0.25, -0.55), (2.7, -0.55), r"1\,\mathrm{m}")
    b.text((0, 0.2), "lamp", pos="above")
    b.text((1.45, 0.75), "metre", pos="center")
    # (c) the kilogram
    c.path([(1.25, -1.1), (1.25, 0.35)], color="ink", width=style.VECTOR)
    c.path([(0.25, 0.35), (2.25, 0.35)], color="ink", width=style.CURVE)
    c.point((1.25, 0.35), color="ink", r=2.0)
    for x in (0.45, 2.05):
        c.path([(x, 0.35), (x, -0.05)], color="muted", width=style.CTRL)
    ph.block(c, (0.45, -0.3), w=0.75, h=0.5, label=r"1\,\mathrm{kg}")
    c.path([(1.85, -0.05), (2.25, -0.05), (2.25, -0.45), (1.85, -0.45)], color="accent", width=style.VECTOR,
           closed=True, fill="accent!25")
    for x in (1.68, 2.42):
        c.path([(x - 0.08, -0.55), (x + 0.08, -0.55), (x + 0.08, 0.05), (x - 0.08, 0.05)], color="ink",
               width=style.CTRL, closed=True, fill="muted")
    c.text((1.6, -0.6), "coil in a magnet", pos="below right")
    c.path([(0.95, -1.1), (1.55, -1.1)], color="ink", width=style.CURVE)
    c.text((1.25, 0.75), "kilogram", pos="center")
