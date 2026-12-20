"""E1, Chapter 13, fig:emw-plane-wave. The fields of a plane wave along +z at one moment, in space.

E = E0 cos(kz) x-hat (ink, in the plane of x and z), B = (E0/c) cos(kz) y-hat (accent, in the plane of y and z),
drawn with c B at the same length as E. At each point E x B is along +z: x-hat x y-hat = z-hat, and when both
fields change sign their product keeps its direction. Two wavelengths are drawn; x is up, y to the front.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

L = 3.0                     # the wavelength in drawing units
ZS = np.linspace(0, 2 * L, 400)
ARROWS = np.linspace(0, 2 * L, 25)

assert np.allclose(np.cross([1, 0, 0], [0, 1, 0]), [0, 0, 1])
# the map (x, y, z) -> (z, -y, x) has determinant +1, so it is a rotation
assert round(np.linalg.det(np.array([[0, 0, 1], [0, -1, 0], [1, 0, 0]], float).T)) == 1

ALT = ("A drawing in space of a wave that moves along a z axis toward the right. Along the axis, arrows of the "
       "electric field point up and down in a vertical plane, with their tips on a cosine curve. Arrows of the "
       "magnetic field point to the front and back in a horizontal plane, with their tips on a cosine curve of the "
       "same phase. Both fields are largest at the same places and zero at the same places. An arrow along the axis "
       "marks the direction of travel, c.")


def P(z, x, y):
    """A point in the coordinates of the drawing: z to the right, x up, y toward the viewer. The drawing axes
    (X, Y, Z) get (z, -y, x), a rotation, so the handedness is kept: x-hat x y-hat = z-hat in the picture too."""
    return (z, -y, x)


@figure("e1-13-plane-wave-3d", size=(WIDE, 2.5), view=(-70, 18), alt=ALT)
def plane_wave(c):
    c.segment3(P(-0.4, 0, 0), P(2 * L + 0.9, 0, 0), color="muted", width=style.AXIS, arrow=True)
    c.label(P(2 * L + 0.9, 0, 0), "z", pos="right")
    c.segment3(P(-0.4, 0, 0), P(-0.4, 1.3, 0), color="muted", width=style.AXIS, arrow=True)
    c.label(P(-0.4, 1.3, 0), "x", pos="above")
    c.segment3(P(-0.4, 0, 0), P(-0.4, 0, 1.3), color="muted", width=style.AXIS, arrow=True)
    c.label(P(-0.4, 0, 1.3), "y", pos="below left")
    e = np.cos(2 * math.pi * ZS / L)
    c.curve([P(z, v, 0) for z, v in zip(ZS, e, strict=True)], color="ink", width=style.VECTOR)
    c.curve([P(z, 0, v) for z, v in zip(ZS, e, strict=True)], color="accent", width=style.VECTOR)
    for z in ARROWS:
        v = math.cos(2 * math.pi * z / L)
        if abs(v) < 0.08:
            continue
        c.segment3(P(z, 0, 0), P(z, v, 0), color="ink", width=style.CTRL, arrow=True)
        c.segment3(P(z, 0, 0), P(z, 0, v), color="accent", width=style.CTRL, arrow=True)
    c.label(P(0, 1.0, 0), "\\mathbf{E}", pos="above")
    c.label(P(0, 0, 1.0), "\\mathbf{B}", pos="below", color="accent")
    c.segment3(P(2 * L + 0.2, 1.1, 0), P(2 * L + 0.9, 1.1, 0), color="ink", width=style.VECTOR, arrow=True)
    c.label(P(2 * L + 0.55, 1.1, 0), "c", pos="above")
