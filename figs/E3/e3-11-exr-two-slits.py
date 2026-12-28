"""E3, Chapter 11, fig:fop-exr-two-slits (exercise exr:fop-missing-order). The pattern of two slits, computed.

Two slits A = 0.04 mm wide with their centres D = 0.16 mm apart, against a lens of F = 300 mm, in light of
LAM = 532 nm. In the focal plane, f_x = X / (LAM F), so the irradiance in units of its value at the centre is
I / I0 = sinc^2(pi A X / (LAM F)) cos^2(pi D X / (LAM F)), drawn against X (mm) from -10 to 10, with the envelope
sinc^2(pi A X / (LAM F)) of one slit dashed. The fringes are LAM F / D = 0.9975 mm apart and the envelope is zero at
X = LAM F / A = 3.99 mm; the order 4 falls there (4 LAM F / D = 3.99 mm, asserted), so 7 bright fringes lie inside
the central band, the orders -3 to 3 (asserted). No spacing or width is printed: the exercise asks for them.
"""

import math

import numpy as np

from _e3_11b import W, sinc
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, F = 532e-6, 300.0            # mm
A, D = 0.04, 0.16                 # mm
FRINGE = LAM * F / D
ZERO = LAM * F / A
assert round(4 * FRINGE, 2) == 3.99 and round(ZERO, 2) == 3.99 and abs(4 * FRINGE - ZERO) < 1e-12
assert sum(1 for m in range(-10, 11) if abs(m * FRINGE) < ZERO - 1e-9) == 7
XR = 10.0

ALT = ("A graph of the irradiance in units of its value at the centre against the distance X from the axis, from "
       "minus 10 to 10 millimetres. Narrow bright fringes, evenly spaced, stand under a dashed envelope: a central "
       "band with its zeros near plus and minus 4 millimetres and weaker side bands beyond. Inside the central band "
       "the fringes grow lower away from the centre; where the envelope is zero a fringe is missing.")


@figure("e3-11-exr-two-slits", size=(W(0.75), 1.9), alt=ALT)
def two_slits(c):
    xs = np.linspace(-XR, XR, 4001)
    env = sinc(math.pi * A * xs / (LAM * F)) ** 2
    f = ph.Frame(c, (-XR, XR), (0, 1.0), box=(0.0, 0.0, 4.6, 1.6))
    f.axes("X", r"I/I_0", "mm", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.5, 1], grid=False, over=(0.2, 0.12))
    f.curve((xs, env * np.cos(math.pi * D * xs / (LAM * F)) ** 2), color="accent", width=style.CURVE)
    f.curve((xs, env), color="ink", width=style.CURVE, dash="dashed")
