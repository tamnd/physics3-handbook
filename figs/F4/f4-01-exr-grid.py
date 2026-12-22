"""F4, Chapter 1, fig:anf-exr-grid. A small square and its image under an unnamed map (exr:anf-read-map).

(a) The square of side 0.2 centred on z0 = 1 + i, with its bottom side h1 (arrow), on a grid of 0.1. (b) Its image
under w = 1/z, on a grid of 0.05: a near-square of side close to 0.1 centred near (1 - i)/2, turned a quarter turn
counterclockwise, since f'(z0) = -1/z0^2 = i/2 (asserted). The image of h1 is drawn as an arrow. The map is not named
in the figure; the exercise asks the reader to find it.
"""

import numpy as np
from _f4_01 import seg, square, xy

from phb.figlib import WIDE, figure, style

Z0, S = 1 + 1j, 0.2
assert abs(-1 / Z0 ** 2 - 0.5j) < 1e-15 and abs(1 / Z0 - (0.5 - 0.5j)) < 1e-15
CORNERS = square(Z0, S)


def f(z):
    return 1 / z


ALT = ("(a) A small shaded square on a fine grid, centred on the point 1 + i, with an arrow along its bottom side "
       "from left to right. (b) Its image on a finer grid: a shaded shape that is nearly a square of half the size, "
       "centred near 0.5 minus 0.5i, with the arrow of the bottom side now pointing up.")


@figure("f4-01-exr-grid", size=(WIDE, 1.9), panels=2, share=False, alt=ALT)
def exr_grid(a, b):
    a.view(0.8, 1.2, 0.8, 1.2)
    a.grid(0.8, 1.2, 0.8, 1.2, step=0.1)
    for v in (0.8, 1.0, 1.2):
        a.label((v, 0.8), f"{v:g}", pos="below", size="footnotesize", tick=True)
    for v in (0.8, 1.0, 1.2):
        a.label((0.8, v), f"{v:g}", pos="left", size="footnotesize", tick=True)
    a.region(xy(CORNERS), color="accent", k=0.75, edge="ink")
    a.arrow((CORNERS[0].real, CORNERS[0].imag), (CORNERS[1].real, CORNERS[1].imag), color="ink",
            width=style.CURVE)
    a.point((Z0.real, Z0.imag), r=1.6)
    a.caption = "the z plane"

    b.view(0.4, 0.6, -0.6, -0.4)
    b.grid(0.4, 0.6, -0.6, -0.4, step=0.05)
    for v in (0.4, 0.5, 0.6):
        b.label((v, -0.6), f"{v:g}", pos="below", size="footnotesize", tick=True)
    for v in (-0.6, -0.5, -0.4):
        b.label((0.4, v), f"{v:g}", pos="left", size="footnotesize", tick=True)
    pts = np.concatenate([seg(p, q, 20) for p, q in zip(CORNERS, CORNERS[1:] + CORNERS[:1])])
    b.region(xy(f(pts)), color="accent", k=0.75, edge="ink")
    w0, w1 = f(CORNERS[0]), f(CORNERS[1])
    b.arrow((w0.real, w0.imag), (w1.real, w1.imag), color="ink", width=style.CURVE)
    b.caption = "the w plane"
