"""E1, Chapter 3, fig:gau-cube-charge. (a) A charge q at the centre of a cube: by symmetry each of the six faces has
the flux q/(6 eps0). (b) A charge q at a corner of a cube: eight such cubes round the corner make one large cube with
q at its centre. Each large face is four small faces, so each of the three far faces of the small cube has the flux
q/(24 eps0); the field runs along its three near faces, flux 0. The face fluxes are summed numerically (assert)."""

import math

import numpy as np
from _e1_03 import box3, box_edges

from phb.figlib import FULL, figure, style


def face_flux(q_at, x0, n=400):
    """The flux / (q/eps0) through the square face x = x0, 0 < y, z < 1 (normal +x) of a charge at q_at, by the
    midpoint rule: E.n dA / (q/eps0) = (x0 - qx) / (4 pi r^3) dA."""
    s = (np.arange(n) + 0.5) / n
    y, z = np.meshgrid(s, s)
    dx, dy, dz = x0 - q_at[0], y - q_at[1], z - q_at[2]
    r = np.sqrt(dx * dx + dy * dy + dz * dz)
    return float((dx / (4 * math.pi * r**3)).sum() / n**2)


assert abs(face_flux((0.5, 0.5, 0.5), 1.0) - 1 / 6) < 1e-4
assert abs(face_flux((0.0, 0.0, 0.0), 1.0) - 1 / 24) < 1e-4

ALT = ("(a) A cube with a positive charge at its centre; each of the six faces has one sixth of q over epsilon zero. "
       "(b) A cube with the charge at one corner, drawn inside a cube twice as large made of eight such cubes. The "
       "three far faces of the small cube each have one twenty-fourth of q over epsilon zero, and the three faces "
       "that meet at the charge have none.")


def dot(c, p):
    c.point(p, color="accent", r=3.2)
    c.label(p, "+", pos="center", color="white", gap=0)


@figure("e1-03-cube-charge", size=(FULL, 2.5), panels=2, view=(-58, 22), alt=ALT)
def cube(a, b):
    box_edges(a, (0, 0, 0), (1, 1, 1))
    for f in box3((0, 0, 0), (1, 1, 1)):
        a.polygon3(f, fill="accent", k=0.9, opacity=0.5, edge=None)
    dot(a, (0.5, 0.5, 0.5))
    a.label((0.5, 0.5, 0.5), "q", pos="above", gap=3.5, halo=True)
    a.label((1.0, 0.5, 0.5), r"\frac{q}{6\varepsilon_0}", pos="right", color="accent", halo=True)
    a.label((0.5, 0.5, 1.0), r"\frac{q}{6\varepsilon_0}", pos="above", color="accent", halo=True)
    a.caption = "the charge at the centre"

    box_edges(b, (-1, -1, -1), (1, 1, 1), color="muted", width=style.CONSTR)
    for p, q in (((-1, 0, 0), (1, 0, 0)), ((0, -1, 0), (0, 1, 0)), ((0, 0, -1), (0, 0, 1))):
        b.path([p, q], color="muted", width=style.CONSTR, dash="hidden")
    faces = [[(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)],
             [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]]
    for f in faces:
        b.polygon3(f, fill="accent", k=0.75, opacity=0.8, edge=None)
    box_edges(b, (0, 0, 0), (1, 1, 1))
    dot(b, (0, 0, 0))
    b.label((0, 0, 0), "q", pos="below left", gap=6)
    b.label((1.0, 0.5, 0.5), r"\frac{q}{24\varepsilon_0}", pos="right", color="accent", halo=True)
    b.label((0.5, 0.5, 1.0), r"\frac{q}{24\varepsilon_0}", pos="above", color="accent", halo=True)
    b.caption = "the charge at a corner"
