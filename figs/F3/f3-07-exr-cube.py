"""F3, Chapter 7, fig:lsi-exr-cube. The cube of exr:lsi-cube in the field E = (E0 x / a, 0, 0).

A cube of side a with one corner at the origin and its edges along the axes. The field points along x and grows with
x: zero on the face x = 0 and E0 on the face x = a. The arrows have the length 0.45 E/E0 in units of a. With E0 = 200
N/C and a = 0.10 m the flux out of the cube is E0 a^2 = 2.0 N m^2/C, all through the face x = a (asserted).
"""

import itertools

import numpy as np

from phb.figlib import HALF, figure, style

E0, A = 200.0, 0.10
assert round(E0 * A * A - 0.0 * A * A, 6) == 2.0

ALT = ("A drawing in space of a cube with one corner at the origin and its edges along the x, y and z axes. Arrows "
       "of the field point along x. They are zero on the back face at x equal to 0 and grow toward the front face at "
       "x equal to a, where they are longest.")


@figure("f3-07-exr-cube", size=(HALF, 2.2), view=(-55, 22), alt=ALT)
def exr_cube(c):
    c.axes3(length=1.5, labels=("x", "y", "z"))
    corners = list(itertools.product((0, 1), repeat=3))
    for p, q in itertools.combinations(corners, 2):
        if sum(abs(i - j) for i, j in zip(p, q)) == 1:
            c.segment3(p, q, color="ink", width=style.CURVE)
    c.polygon3([(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], fill="accent", k=0.85, opacity=0.5, edge=None)
    for x in (0.5, 1.0):
        for y, z in ((0.25, 0.25), (0.75, 0.75), (0.25, 0.75), (0.75, 0.25)):
            c.segment3((x, y, z), (x + 0.45 * x, y, z), color="accent", width=style.VECTOR, arrow=True)
    c.label((1, 1, 0), r"a", pos="below", gap=2)
