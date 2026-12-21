"""E1, Chapter 3, exr:gau-linear-field. The field E = (E1 x/a, 0, 0) and a cube of side a with one face on the plane
x = 0 (side view). Each arrow is centred on its point and has a length in proportion to E1 x/a: zero on the left
face, three times as long at x = 1.5a as at x = 0.5a.
The flux through the cube is E1 a^2 (the right face minus the left face, assert), so the cube holds charge."""

import numpy as np

from phb.figlib import figure, style, tint

A = 1.0
YS = np.linspace(-0.125, 1.125, 6)  # no row on the top and bottom edges of the square
XS = (0.0, 0.5, 1.0, 1.5)
SCALE = 0.30


E1 = 1.0


def ex(x):
    return E1 * x / A


FLUX = ex(A) * A**2 - ex(0.0) * A**2  # right face out, left face in; the field runs along the other four faces
assert abs(FLUX - E1 * A**2) < 1e-12

ALT = ("A square, the side view of a cube with its left face on the plane x equals zero. Horizontal arrows point "
       "to the right; there is no arrow at x equals zero, and the arrows are longer the farther they are to the "
       "right.")


@figure("e1-03-exr-linear-field", size=(3.3, 2.2), alt=ALT)
def linear(c):
    c.polygon([(0, 0), (A, 0), (A, A), (0, A)], color="accent", width=style.VECTOR, fill=tint("accent", 0.85))
    for x in XS[1:]:
        for y in YS:
            c.arrow((x - SCALE * ex(x) / 2, y), (x + SCALE * ex(x) / 2, y), color="ink", width=style.CTRL)
    c.path([(-0.3, -0.45), (2.1, -0.45)], color="ink", width=style.AXIS, arrow="->")
    c.label((2.1, -0.45), "x", pos="right")
    for x, t in ((0, "0"), (A, "a")):
        c.path([(x, -0.5), (x, -0.4)], color="ink", width=style.AXIS)
        c.label((x, -0.5), t, pos="below")
    c.label((1.5, YS[-1] + 0.12), r"\mathbf{E} = E_1 (x/a)\,\hat{\mathbf{x}}", pos="above")
