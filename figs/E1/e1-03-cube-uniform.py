"""E1, Chapter 3, fig:gau-cube-uniform. A cube of side a in a uniform field E along x (the example ex:gau-cube-field).
The field enters the face at x = 0, flux -E a^2, and leaves the face at x = a, flux +E a^2; it runs along the other
four faces, flux 0. The six fluxes are computed from E . n A (assert): their sum is zero."""

import numpy as np
from _e1_03 import box3, box_edges

from phb.figlib import WIDE, figure, style

E = np.array([1.0, 0.0, 0.0])
NORMALS = [(-1, 0, 0), (1, 0, 0), (0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1)]
FLUX = [float(E @ np.array(n)) for n in NORMALS]
assert FLUX == [-1.0, 1.0, 0.0, 0.0, 0.0, 0.0] and sum(FLUX) == 0

ALT = ("A cube in a uniform field E that points along x. Field lines enter the left face and leave the right face. "
       "The left face has the flux minus E a squared, the right face plus E a squared, and the other four faces, "
       "along which the field runs, have zero flux.")


@figure("e1-03-cube-uniform", size=(WIDE, 2.3), view=(-62, 20), alt=ALT)
def cube(c):
    faces = box3((0, 0, 0), (1, 1, 1))
    c.polygon3(faces[0], fill="ink", k=0.85, opacity=0.8, edge=None)
    c.polygon3(faces[1], fill="accent", k=0.75, opacity=0.8, edge=None)
    box_edges(c, (0, 0, 0), (1, 1, 1))
    for y in (0.25, 0.75):
        for z in (0.25, 0.75):
            c.segment3((-1.0, y, z), (0.0, y, z), color="ink", width=style.CTRL, arrow=True)
            c.segment3((0.0, y, z), (1.0, y, z), color="ink", width=style.CTRL, dash="hidden")
            c.segment3((1.0, y, z), (2.0, y, z), color="ink", width=style.CTRL, arrow=True)
    c.label((2.0, 0.75, 0.75), r"\mathbf{E}", pos="right")
    c.segment3((1.0, 0.5, 0.5), (1.55, 0.5, 0.5), color="accent", width=style.VECTOR, arrow=True)
    c.label((1.55, 0.5, 0.5), r"\hat{\mathbf{n}}", pos="below", color="accent")
    c.label((0.0, 0.5, 1.0), r"-Ea^2", pos="above left", halo=True)
    c.label((1.0, 0.5, 1.0), r"+Ea^2", pos="above right", color="accent", halo=True)
    c.label((0.5, 0.5, 1.0), r"0", pos="center", halo=True)
    c.label((0.5, 0.0, 0.12), r"0", pos="center", halo=True)
    c.label((0.5, 0.0, 0.0), r"a", pos="below")
