"""E3, Chapter 1, fig:lit-into-water. Red light enters water at a right angle to its surface.

A snapshot of the field of a plane wave of 650 nm (461 THz) that goes from air (left) into water (right, shaded). The
index of water for this light is 1.331 [hecht2017], so the wavelength in the water is 650/1.331 = 488 nm (asserted),
drawn to scale against the wavelength in air. The frequency is the same on both sides. The reflected wave (2 percent of
the irradiance) is left out.
"""

import numpy as np

from _e3_01 import C
from phb.figlib import FULL, figure, style

N_W, LAM = 1.331, 650e-9
assert round(LAM / N_W * 1e9) == 488 and round(C / LAM / 1e12) == 461
L_AIR, L_W = 1.0, 1 / N_W                       # wavelengths in the drawing
X0, X1 = -3.0, 4.0
YA = 0.55


def wave(x):
    return np.where(x < 0, YA * np.sin(2 * np.pi * x / L_AIR), YA * np.sin(2 * np.pi * x / L_W))


ALT = ("A wave travels from left to right. The left part is in air and the right part, shaded, is water. In the air "
       "the wave has a wavelength of 650 nanometres; in the water the crests are closer together, 488 nanometres "
       "apart. Labels on both sides give the same frequency, 461 terahertz.")


@figure("e3-01-into-water", size=(FULL * 0.9, 1.7), alt=ALT)
def into_water(c):
    c.view(X0 - 0.2, X1 + 0.6, -1.5, 1.5)
    c.region([(0.0, -1.2), (X1, -1.2), (X1, 1.2), (0.0, 1.2)], color="accent", k=0.88)
    c.segment((0.0, -1.2), (0.0, 1.2), color="ink", width=style.VECTOR)
    xs = np.linspace(X0, X1, 1400)
    c.path(np.stack([xs, wave(xs)], 1), color="accent", width=style.CURVE)
    c.segment((X0, 0.0), (X1, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow((X1, 0.0), (X1 + 0.5, 0.0), color="ink", width=style.VECTOR)
    c.brace((-2.75, 0.7), (-1.75, 0.7), r"\lambda = 650\ \mathrm{nm}")
    c.brace((1.25 * L_W, 0.7), (2.25 * L_W, 0.7), r"\lambda/n = 488\ \mathrm{nm}")
    c.text((-1.5, -1.2), "air", pos="above")
    c.text((2.0, -1.2), "water", pos="above")
    c.label((-1.5, -1.2), r"\nu = 461\ \mathrm{THz}", pos="below")
    c.label((2.0, -1.2), r"\nu = 461\ \mathrm{THz}", pos="below")
