"""F4, Chapter 1, fig:anf-joukowski. The Joukowski map takes circles to a segment, an ellipse and a wing.

w = z + a^2/z of eq:anf-joukowski, in units with a = 1. (a) The circles |z| = a (accent), |z| = 1.25a (dashed) and
the circle through z = a with its centre at (-0.1 + 0.1i)a, of radius |1.1 - 0.1i| a = 1.104536a (ink); the dots are
z = -a and z = a, where w' = 1 - a^2/z^2 = 0. (b) Their images: the segment from -2a to 2a, traced twice (accent),
the ellipse with the half-axes 1.25a + 0.8a = 2.05a and 1.25a - 0.8a = 0.45a (dashed), and the wing (ink), with its
sharp back edge at w = 2a, its front near -2.03a, and its highest point near 0.39a (asserted). The dots are -2a and 2a,
the images of -a and a.
"""

import numpy as np
from _f4_01 import zaxes

from phb.figlib import FULL, figure, style

C0 = -0.1 + 0.1j
R0 = abs(1 - C0)
T = np.linspace(0.0, 2 * np.pi, 721)


def w(z):
    return z + 1 / z


Z1, Z2, Z3 = np.exp(1j * T), 1.25 * np.exp(1j * T), C0 + R0 * np.exp(1j * T)
W1, W2, W3 = w(Z1), w(Z2), w(Z3)
assert round(R0, 6) == 1.104536
assert np.allclose(W1.imag, 0.0) and np.isclose(W1.real.max(), 2) and np.isclose(W1.real.min(), -2)
assert np.isclose(W2.real.max(), 2.05) and np.isclose(W2.imag.max(), 0.45)
assert abs(w(1.0) - 2.0) < 1e-12 and np.isclose(np.abs(Z3 - 1).min(), 0.0, atol=1e-2)
assert -2.05 < W3.real.min() < -2.02 and np.isclose(W3.real.max(), 2.0, atol=1e-4)
assert 0.38 < W3.imag.max() < 0.40 and W3.imag.min() > -0.14

ALT = ("(a) A plane with axes x and y and three circles round the origin: a coloured circle of radius a, a dashed "
       "circle a little larger, and a circle a little off centre, moved up and to the left, that passes through "
       "the dot at a on the right and round the dot at minus a on the left. "
       "(b) Their images in a second plane with axes u and v: the coloured circle becomes a flat segment from "
       "minus 2a to 2a, the dashed circle a flat ellipse round it, and the off-centre circle a wing shape, rounded "
       "at the front on the left, arched upward, and sharp at the back on the right, at 2a.")


@figure("f4-01-joukowski", size=(FULL, 2.0), panels=2, ratios=(0.4, 0.6), share=False, alt=ALT)
def joukowski(a, b):
    a.view(-1.65, 1.65, -1.5, 1.5)
    zaxes(a, -1.5, 1.5, -1.4, 1.4)
    a.path(np.stack([Z2.real, Z2.imag], 1), color="muted", width=style.CTRL, dash="dashed")
    a.path(np.stack([Z1.real, Z1.imag], 1), color="accent", width=style.CURVE)
    a.path(np.stack([Z3.real, Z3.imag], 1), color="ink", width=style.VECTOR)
    a.point((-1.0, 0.0), "-a", pos="below left", r=2.0)
    a.point((1.0, 0.0), "a", pos="below right", r=2.0)
    a.caption = "the z plane"

    b.view(-2.5, 2.5, -1.5, 1.5)
    zaxes(b, -2.35, 2.35, -0.9, 0.9, names=("u", "v"))
    b.path(np.stack([W2.real, W2.imag], 1), color="muted", width=style.CTRL, dash="dashed")
    b.path(np.stack([W1.real, W1.imag], 1), color="accent", width=style.CURVE)
    b.path(np.stack([W3.real, W3.imag], 1), color="ink", width=style.VECTOR)
    b.point((-2.0, 0.0), "-2a", pos="below left", r=2.0)
    b.point((2.0, 0.0), "2a", pos="below right", r=2.0)
    b.caption = "the w plane"
