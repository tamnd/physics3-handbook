"""A1, Chapter 5, fig:spc-exr-kirchhoff-cloud. A hot star inside a cloud of thin gas, cooler than the star, and three observers who
look along the arrows (exr:spc-kirchhoff-cloud), a sketch not to scale. Observer 1 looks at the star through the
cloud, observer 2 at the cloud beside the star, with dark sky behind it, and observer 3 at the star along a path
that leaves the cloud out (a hole in the cloud).
"""

import numpy as np

from _a1_05 import not_to_scale, sun

from phb.figlib import WIDE, figure, style

ALT = ("A sketch, not to scale. A sun-like star sits in the middle of a large pale cloud of gas, which has a narrow "
       "gap on the upper right. Three arrows point to three observers. Arrow 1 goes from the star to the left, "
       "through the cloud. Arrow 2 starts in the cloud below the star, away from the star, and goes down to the "
       "lower right. Arrow 3 goes from the star up to the right through the gap in the cloud.")


@figure("a1-05-exr-kirchhoff-cloud", size=(WIDE, 2.4), alt=ALT)
def exr_kirchhoff_cloud(c):
    t = np.linspace(np.radians(52), np.radians(38) + 2 * np.pi, 140)
    pts = [(4.0 + 1.9 * np.cos(a), 2.2 + 1.3 * np.sin(a)) for a in t]
    gap_in = [(4.0 + 0.55 * np.cos(a), 2.2 + 0.4 * np.sin(a)) for a in np.linspace(np.radians(38), np.radians(52), 5)]
    c.region(pts + gap_in, color="muted", k=0.82, edge="muted", width=style.CTRL)
    sun(c, (4.0, 2.2), r=0.28)
    c.text((3.9, 3.05), "thin gas", pos="center", gap=0)
    c.arrow((3.55, 2.2), (0.4, 2.2), color="ink", width=style.VECTOR)
    c.text((0.4, 2.2), "1", pos="left", gap=3)
    c.arrow((4.3, 1.3), (6.6, 0.15), color="ink", width=style.VECTOR)
    c.text((6.6, 0.15), "2", pos="right", gap=3)
    c.arrow((4.25, 2.37), (6.74, 4.05), color="ink", width=style.VECTOR)
    c.text((6.74, 4.05), "3", pos="right", gap=3)
    not_to_scale(c, (0.9, 0.3), pos="center")
