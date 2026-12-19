"""E1, Chapter 7, fig:mag-right-hand. F = q v x B in three dimensions.

v along x, B in the plane (x, y) at the angle theta = 55 degrees from v, and F = q v x B along +z for a positive
charge: (1, 0, 0) x (cos, sin, 0) = (0, 0, sin). The plane of v and B is shaded; F stands at a right angle to it.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

TH = math.radians(55)
V = np.array([1.5, 0.0, 0.0])
B = 1.3 * np.array([math.cos(TH), math.sin(TH), 0.0])
F = np.cross(V, B) / 1.4
assert F[2] > 0 and abs(F[0]) < 1e-12 and abs(F[1]) < 1e-12

ALT = ("A drawing in space. From a positive charge at the origin, the velocity v points along the x axis and the "
       "field B points in the same horizontal plane at the angle theta from v. The plane of v and B is shaded. The "
       "force F = q v cross B points straight up from the charge, at a right angle to the shaded plane.")


@figure("e1-07-right-hand", size=(WIDE * 0.8, 2.6), view=(-58, 24), alt=ALT)
def right_hand(c):
    o = np.zeros(3)
    pts = [(-0.3, -0.4, 0), (1.9, -0.4, 0), (1.9, 1.4, 0), (-0.3, 1.4, 0)]
    c.polygon3(pts, fill="accent", k=0.88, opacity=0.8, edge="muted")
    c.segment3(o, F, color="ink", width=1.3, arrow=True)
    c.segment3(o, V, color="ink", width=style.VECTOR, arrow=True)
    c.segment3(o, B, color="accent", width=style.VECTOR, arrow=True)
    c.label(F, r"\mathbf{F} = q\mathbf{v}\times\mathbf{B}", pos="right")
    c.label(V, r"\mathbf{v}", pos="below")
    c.label(B, r"\mathbf{B}", pos="right", color="accent")
    c.angle(o, V, B, label=r"\theta", r=16)
    c.right_angle(o, F, V, s=5)
    c.point(o, r=2.6, color="accent")
    c.label(o, "q", pos="below left", color="accent")
