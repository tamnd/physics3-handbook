"""E1, Chapter 3, fig:gau-div-box. The flux out of a small box with sides dx, dy, dz at the point (x, y, z), in a field
whose x part grows with x, E_x = 0.6 + 0.5 x (the sample field of the drawing). On the face at x the field enters,
flux -E_x(x) dy dz; on the face at x + dx it leaves, flux +E_x(x + dx) dy dz. The two add to (dE_x/dx) dx dy dz:
the program checks this for the sample field (assert). The arrows on the two faces have lengths in proportion to
E_x there."""

import numpy as np
from _e1_03 import box3, box_edges

from phb.figlib import WIDE, figure, style


def ex(x):
    return 0.6 + 0.5 * x


X0, X1 = 0.0, 1.0
NET = ex(X1) - ex(X0)
assert abs(NET - 0.5 * (X1 - X0)) < 1e-12

ALT = ("A small box with edges dx, dy and dz. A field that points along x enters the left face and leaves the right "
       "face; the arrows on the right face are longer, because the field grows with x. The left face is marked minus "
       "E x at x times dy dz and the right face plus E x at x plus dx times dy dz.")


@figure("e1-03-div-box", size=(WIDE, 2.4), view=(-62, 20), alt=ALT)
def divbox(c):
    faces = box3((X0, 0, 0), (X1, 1, 1))
    c.polygon3(faces[0], fill="ink", k=0.85, opacity=0.8, edge=None)
    c.polygon3(faces[1], fill="accent", k=0.75, opacity=0.8, edge=None)
    box_edges(c, (X0, 0, 0), (X1, 1, 1))
    for y in (0.3, 0.7):
        for z in (0.3, 0.7):
            c.segment3((X0 - ex(X0), y, z), (X0, y, z), color="ink", width=style.VECTOR, arrow=True)
            c.segment3((X1, y, z), (X1 + ex(X1), y, z), color="ink", width=style.VECTOR, arrow=True)
    c.label((X1 + ex(X1), 0.7, 0.7), r"\mathbf{E}", pos="right")
    c.label((X0, 0.5, 1.0), r"-E_x(x)\,\mathrm{d}y\,\mathrm{d}z", pos="above left", halo=True)
    c.label((X1, 1.0, 1.0), r"+E_x(x+\mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z", pos="above right", color="accent",
            halo=True)
    c.label((0.5, 0.0, 0.0), r"\mathrm{d}x", pos="below")
    c.label((X1, 0.5, 0.0), r"\mathrm{d}y", pos="below right")
    c.label((X0, 0.0, 0.2), r"\mathrm{d}z", pos="left")
    c.label((X0, 0.0, 0.0), r"(x, y, z)", pos="below left")
