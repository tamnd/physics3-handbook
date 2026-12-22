"""F4, Chapter 1, fig:anf-corner-map. The flow into a corner as the image of a uniform flow.

(a) The upper half of the w plane, in cm^2: the streamlines v = 1 to 6 of the uniform flow Phi = A w (ink, arrows
in the direction +u) and the lines u = -6 to 6 of phi (dashed). (b) Their images in the quarter plane under the
inverse z = sqrt(w) of w = z^2, in cm: the hyperbolas 2xy = v (ink, arrows) and x^2 - y^2 = u (dashed), asserted on
samples; the corner z = 0 (dot), where w' = 2z = 0 and the right angles of (a) are not kept.
"""

import numpy as np
from _f4_01 import zaxes

from phb.figlib import FULL, figure, style

VS = range(1, 7)
US = range(-6, 7)


def zof(w):
    return np.sqrt(np.asarray(w, dtype=complex))


for v in VS:
    z = zof(np.linspace(-30, 30, 7) + 1j * v)
    assert np.allclose(2 * z.real * z.imag, v) and np.all(z.real > 0) and np.all(z.imag > 0)
for u in US:
    z = zof(u + 1j * np.linspace(0.01, 30, 7))
    assert np.allclose(z.real ** 2 - z.imag ** 2, u)

ALT = ("(a) The upper half of a plane with axes u and v: six horizontal straight lines with arrows to the right, "
       "and dashed vertical lines, a square grid. (b) A quarter plane with axes x and y, the walls of a corner: "
       "the horizontal lines become hyperbolas that come down along the vertical wall, bend round the corner and "
       "leave along the horizontal wall, with arrows; the dashed lines become hyperbolas that cross them at right "
       "angles. A dot marks the corner.")


@figure("f4-01-corner-map", size=(FULL, 2.2), panels=2, ratios=(1.35, 0.65), share=False, alt=ALT)
def corner_map(a, b):
    a.view(-7.0, 7.4, -0.6, 7.0)
    zaxes(a, -6.6, 6.6, 0.0, 6.6, xticks=[-6, -3, 3, 6], yticks=[], names=("u", "v"))
    for u in US:
        if u != 0:
            a.segment((u, 0.0), (u, 6.5), color="muted", width=style.CTRL, dash="dashed")
    for v in VS:
        a.segment((-6.5, v), (6.5, v), color="ink", width=style.VECTOR)
        a.arrow((-4.55, v), (-4.5, v), color="ink", width=style.VECTOR)
        a.arrow((3.45, v), (3.5, v), color="ink", width=style.VECTOR)
    a.caption = "the w plane"

    b.view(-0.35, 3.3, -0.35, 3.3)
    zaxes(b, 0.0, 3.0, 0.0, 3.0, xticks=[1, 2, 3], yticks=[1, 2, 3])
    for u in US:
        z = zof(u + 1j * np.linspace(0.0, 40.0, 800))
        b.path(np.stack([z.real, z.imag], 1), color="muted", width=style.CTRL, dash="dashed")
    for v in VS:
        z = zof(np.linspace(-40.0, 40.0, 1600) + 1j * v)
        b.path(np.stack([z.real, z.imag], 1), color="ink", width=style.VECTOR)
        z0 = zof(complex(0.0, v))
        z1 = zof(complex(0.05, v))
        b.arrow((z0.real, z0.imag), (z1.real, z1.imag), color="ink", width=style.VECTOR)
    b.point((0.0, 0.0), r=2.2)
    b.caption = "the z plane"
