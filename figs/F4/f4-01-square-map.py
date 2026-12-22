"""F4, Chapter 1, fig:anf-square-map. The grid of the first quadrant under w = z^2.

(a) The lines x = 0.25 to 1.5 and y = 0.25 to 1.5, in steps of 0.25, of the z plane, with x = 1 in the accent, the small
square of side 0.1 centred on z0 = 1 + 0.5i (shaded) and the ray at 30 degrees (dashed). (b) Their images: the line
x = c goes to the parabola u = c^2 - v^2/(4c^2) and the line y = c to u = v^2/(4c^2) - c^2 (asserted on samples);
x = 1 goes to u = 1 - v^2/4, through -3 + 4i, the image of 1 + 2i (ex:anf-square-line), here drawn for 0 <= y <= 1.5.
The square goes to a small near-square at z0^2 = 0.75 + i, and the ray at 30 degrees to the ray at 60 degrees.
"""

import numpy as np
from _f4_01 import image, seg, square, zaxes

from phb.figlib import FULL, figure, style

Z0, S = 1 + 0.5j, 0.1
VALS = [0.25 * k for k in range(1, 7)]
TOP = 1.5


def f(z):
    return z * z


for cc in VALS:
    w = f(cc + 1j * np.linspace(0, TOP, 7))
    assert np.allclose(w.real, cc * cc - w.imag ** 2 / (4 * cc * cc))
    w = f(np.linspace(0, TOP, 7) + 1j * cc)
    assert np.allclose(w.real, w.imag ** 2 / (4 * cc * cc) - cc * cc)
assert f(1 + 2j) == -3 + 4j and f(Z0) == 0.75 + 1j

ALT = ("(a) The z plane, with a square grid in the first quadrant from 0 to 1.5 in steps of 0.25. The vertical line "
       "x = 1 is in colour, a small shaded square sits on it at the height 0.5, and a dashed ray leaves the origin "
       "at 30 degrees. (b) The w plane, with the images of the grid lines: two families of parabolas that open to "
       "the left and to the right and cross each other, filling the upper half of the plane. The image of x = 1 is "
       "the coloured parabola from 1 on the real axis up to the left. The small square becomes a small near-square "
       "at 0.75 + i, larger and turned, and the dashed ray now leaves the origin at 60 degrees.")


@figure("f4-01-square-map", size=(FULL, 2.6), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def square_map(a, b):
    a.view(-0.3, 1.85, -0.3, 1.85)
    zaxes(a, 0.0, 1.6, 0.0, 1.6, xticks=[0.5, 1, 1.5], yticks=[0.5, 1, 1.5])
    for cc in VALS:
        col, wd = ("accent", style.CURVE) if cc == 1.0 else ("muted", style.CTRL)
        a.path(np.stack([[cc, cc], [0, TOP]], 1), color=col, width=wd)
        a.path(np.stack([[0, TOP], [cc, cc]], 1), color="muted", width=style.CTRL)
    ray = seg(0, 1.6 * np.exp(1j * np.pi / 6), 50)
    a.path(image(lambda z: z, ray), color="ink", width=style.VECTOR, dash="dashed")
    a.region(image(lambda z: z, square(Z0, S)), color="accent", k=0.6, edge="ink")
    a.caption = "the z plane"

    b.view(-2.5, 2.6, -0.3, 4.75)
    zaxes(b, -2.3, 2.3, 0.0, 4.5, xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4], names=("u", "v"))
    for cc in VALS:
        col, wd = ("accent", style.CURVE) if cc == 1.0 else ("muted", style.CTRL)
        b.path(image(f, cc + 1j * np.linspace(0, TOP, 200)), color=col, width=wd)
        b.path(image(f, np.linspace(0, TOP, 200) + 1j * cc), color="muted", width=style.CTRL)
    b.path(image(f, ray), color="ink", width=style.VECTOR, dash="dashed")
    sq = np.concatenate([seg(p, q, 20) for p, q in zip(square(Z0, S), square(Z0, S)[1:] + square(Z0, S)[:1])])
    b.region(image(f, sq), color="accent", k=0.6, edge="ink")
    b.caption = "its image in the w plane"
