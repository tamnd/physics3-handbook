"""F4, Chapter 8, fig:stl-systems. Four systems whose modes solve a Sturm-Liouville problem.

(a) A string of two densities between two walls, the heavy half thick; w = mu steps up at the knot. (b) A hanging
chain from a ceiling, drawn as a row of links; p = x grows from zero at the lower end. (c) A rod whose section grows
along it, inside a layer of foam; p = w = A. (d) A string held to a base by five springs; q = s. Schematics only.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Four small drawings. (a) A string stretched between two walls: its left half a thin line, its right half a "
       "thick line, marked mu 1 and mu 2, with w = mu below. (b) A chain of small links hanging from a ceiling, "
       "marked p = x. (c) A rod that widens from left to right, inside a shaded layer of foam, marked p = w = A. "
       "(d) A string stretched between two walls above a hatched base, held to the base by five springs, marked "
       "q = s.")


@figure("f4-08-systems", size=(FULL, 1.5), panels=4, share=True, alt=ALT)
def systems(a, b, c, d):
    a.view(-0.3, 2.3, -0.6, 1.4)
    ph.wall(a, 0, 0.2, 1.0, side="left")
    ph.wall(a, 2, 0.2, 1.0, side="right")
    a.path([(0, 0.6), (1, 0.6)], color="ink", width=style.CTRL)
    a.path([(1, 0.6), (2, 0.6)], color="ink", width=2.2)
    a.point((1, 0.6), r=1.8)
    a.label((0.5, 0.6), "\\mu_1", pos="above", size="small", gap=3)
    a.label((1.5, 0.6), "\\mu_2", pos="above", size="small", gap=4)
    a.label((1, 0.1), "w = \\mu", pos="center", size="small")
    a.caption = "two densities"

    b.view(-0.3, 2.3, -0.6, 1.4)
    ph.ceiling(b, 0.6, 1.4, 1.3)
    for y in np.linspace(1.22, 0.0, 14):
        b.circle((1, y), 0.045, color="ink", width=style.CTRL)
    b.label((1, 0.6), "p = x", pos="right", size="small", gap=8)
    b.caption = "hanging chain"

    c.view(-0.3, 2.3, -0.6, 1.4)
    c.region([(-0.1, 0.05), (2.1, 0.05), (2.1, 1.15), (-0.1, 1.15)], color="muted")
    c.polygon([(0, 0.48), (2, 0.25), (2, 0.95), (0, 0.72)], fill="white", color="ink", width=style.VECTOR)
    c.label((1, 0.05), "p = w = A", pos="below", size="small", gap=3)
    c.caption = "growing rod"

    d.view(-0.3, 2.3, -0.6, 1.4)
    ph.wall(d, 0, 0.6, 1.2, side="left")
    ph.wall(d, 2, 0.6, 1.2, side="right")
    ph.ground(d, 0, 2, 0.15)
    d.path([(0, 0.9), (2, 0.9)], color="ink", width=style.VECTOR)
    for x in np.linspace(0.33, 1.67, 5):
        ph.spring(d, (x, 0.15), (x, 0.9), coils=4, width=0.12, lead=0.08)
    d.label((1, 0.9), "q = s", pos="above", size="small", gap=3)
    d.caption = "on springs"
