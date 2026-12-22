"""F3, Chapter 14, fig:fsr-phasors. A cosine as two arrows that turn in opposite directions.

c_1 e^{i w t} and c_{-1} e^{-i w t} with c_{-1} the complex conjugate of c_1: the two arrows are mirror images in the
real axis, and their sum lies on the real axis, 2 |c_1| cos(w t + phi). Here |c_1| = 1 and the angle w t + phi is
50 degrees, so the sum is 2 cos 50 deg = 1.286 (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style

ANG = 50.0
Z = np.exp(1j * math.radians(ANG))
P, Q = np.array([Z.real, Z.imag]), np.array([Z.real, -Z.imag])
assert abs((Z + Z.conjugate()).real - 1.286) < 1e-3 and abs((Z + Z.conjugate()).imag) < 1e-12

ALT = ("The complex plane with a unit circle. An arrow from the origin at 50 degrees above the real axis, c 1 e to "
       "the i omega t, turning anticlockwise, and its mirror image 50 degrees below, c minus 1 e to the minus i "
       "omega t, turning clockwise. Dashed lines complete the parallelogram, and the sum, an accent arrow along "
       "the real axis, has the length 1.29.")


@figure("f3-14-phasors", size=(2.8, 2.2), alt=ALT)
def phasors(c):
    c.axes(-1.25, 1.75, -1.25, 1.25, xlabel=r"\mathrm{Re}", ylabel=r"\mathrm{Im}", xticks=(), yticks=(), over=0.2)
    c.circle((0, 0), 1.0, color="light", width=style.GRID)
    c.arrow((0, 0), P, label=r"c_1 e^{i\omega t}", pos="above left")
    c.arrow((0, 0), Q, label=r"c_{-1} e^{-i\omega t}", pos="below left")
    c.path([P, P + Q], color="muted", width=style.CTRL, dash="dashed")
    c.path([Q, P + Q], color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0, 0), P + Q, color="accent", width=style.CURVE, label=r"\text{sum}", pos="below right")
    c.arc((0, 0), 0.35, 0, ANG, color="ink", width=style.CTRL, arrow="->")
    c.arc((0, 0), 0.35, 0, -ANG, color="ink", width=style.CTRL, arrow="->")
