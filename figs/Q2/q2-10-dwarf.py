"""Q2, Chapter 10, fig:idp-dwarf. Sirius B beside the Earth, and the radius of a white dwarf against its mass.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near  # noqa: E402

HBAR, ME, U, G, SUN = 1.054572e-34, 9.109384e-31, 1.660539e-27, 6.6743e-11, 1.98841e30
EARTH, MASS, RADIUS = 6.371, 1.018, 5.634   # radii in 1000 km, Sirius B from Bond and others, 2017


def radius(m):
    return (9 * math.pi / 4) ** (2 / 3) * HBAR ** 2 / (G * ME * (2 * U) ** (5 / 3) * (m * SUN) ** (1 / 3)) / 1e6


assert near(radius(1), 7.25, 0.01) and near(radius(MASS), 7.2, 0.01)
ALT = ("Picture a: two discs side by side, Sirius B in red with a radius of 5600 kilometres and the Earth with 6400. Picture b: the "
       "radius in thousands of kilometres against the mass in units of the Sun. The curve falls from 12 at 0.2 to 6.5 at 1.4. "
       "A red dot at the mass 1.02 and the radius 5.6 lies below the curve.")


@figure("q2-10-dwarf", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def dwarf(a, b):
    k = 1.15 / EARTH
    for x, r, color, name in ((1.1, RADIUS, "accent", "Sirius B"), (3.6, EARTH, "ink", "Earth")):
        disc = [(x + k * r * math.cos(t * math.pi / 60), 1.5 + k * r * math.sin(t * math.pi / 60)) for t in range(120)]
        a.region(disc, color=color)
        a.circle((x, 1.5), k * r, color=color, width=style.CURVE)
        a.text((x, 0.2), name, color=color, pos="below")
    g = ph.Frame(b, (0, 1.5), (0, 14), box=(0, 0, 4.4, 3.0))
    g.axes(r"M/M_\odot", "R", "", r"1000\,km", xticks=(0, 0.5, 1, 1.5), yticks=(0, 4, 8, 12), over=(0.12, 0.3))
    g.curve(radius, 0.18, 1.45, color="ink")
    g.point(MASS, RADIUS, color="accent", r=2.8)
    b.text(g(MASS, RADIUS), "Sirius B", pos="below", color="accent", gap=5)
    a.caption, b.caption = "to scale", "radius and mass"
