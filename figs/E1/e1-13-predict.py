"""E1, Chapter 13, fig:emw-predict. Two guesses for the fields of a wave of light, for the Predict question.

Along the z axis, E_x = cos(kz) (ink arrows, up and down). B_y is drawn as marks across the page whose radius is
proportional to |B|: a dot in a circle out of the page, a cross in a circle into it. (a) B in phase with E, the
right answer for a wave that moves one way (section 2). (b) B a quarter wavelength behind, B = sin(kz): the wrong
guess, true only for a standing wave (exr:emw-standing).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_13 import mark

L = 4.0                                   # the wavelength in drawing units
Z = np.linspace(0, 2 * L, 17)

ALT = ("Two panels, each a line of arrows along a horizontal axis, with an arrow at the right end that shows the "
       "wave moving to the right. Vertical arrows of the electric field follow a sine wave, up, zero, down, zero, up. "
       "Circles with a dot or a cross show the magnetic field out of or into the page, larger where the field is "
       "larger. In the first panel the largest circles sit at the places of the longest arrows. In the second panel "
       "the largest circles sit where the arrows are zero.")


def wave(c, shift):
    c.view(-0.3, 2 * L + 0.9, -1.25, 1.25)
    c.arrow((-0.2, 0), (2 * L + 0.6, 0), color="muted", width=style.AXIS)
    c.label((2 * L + 0.6, 0), "z", pos="below")
    zz = np.linspace(0, 2 * L, 200)
    c.path(np.stack([zz, np.cos(2 * math.pi * zz / L)], axis=1), color="ink", width=style.CTRL, dash="dashed")
    for z in Z:
        e = math.cos(2 * math.pi * z / L)
        if abs(e) > 0.05:
            c.arrow((z, 0), (z, e), color="ink", width=style.VECTOR)
        b = math.cos(2 * math.pi * z / L - shift)
        if abs(b) > 0.2:
            mark(c, (z, 0), 1 if b > 0 else -1, r=0.06 + 0.12 * abs(b), color="accent", width=style.CTRL)
    c.label((0, 1.0), "\\mathbf{E}", pos="left")
    zb = next(z for z in Z if abs(math.cos(2 * math.pi * z / L - shift)) > 0.9)
    c.label((zb, -0.2), "\\mathbf{B}", pos="below", color="accent")
    c.arrow((2 * L - 0.2, 1.05), (2 * L + 0.6, 1.05), color="ink", width=style.VECTOR)
    c.label((2 * L + 0.2, 1.05), "c", pos="above")


@figure("e1-13-predict", size=(FULL, 2.4), panels=2, cols=1, alt=ALT)
def predict(a, b):
    wave(a, 0.0)
    a.caption = "B largest where E is largest"
    wave(b, math.pi / 2)
    b.caption = "B largest where E is zero"
