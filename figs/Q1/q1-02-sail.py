"""Q1, Chapter 2, fig:fst-sail. A flat sail that reflects sunlight, seen from the side, tilted so that its normal
makes 35 degrees with the light (near the tilt of exr:fst-tilted-sail that gives the largest sideways push). The
light comes in along +x and leaves in the direction of a mirror reflection; the force on the sail is the difference
of the two momenta and lies along the normal. A sketch, not to scale."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

TH = math.radians(35.0)
N = np.array([math.cos(TH), -math.sin(TH)])         # the normal of the sail, on the side away from the light
D = np.array([1.0, 0.0])                             # the direction of the light that comes in
OUT = D - 2 * float(D @ N) * N                       # the direction of the reflected light
T = np.array([math.sin(TH), math.cos(TH)])           # along the sail
F = D - OUT                                          # the force, along N
assert abs(float(F @ T)) < 1e-12 and float(F @ N) > 0
assert OUT[0] < 0 and OUT[1] > 0                     # up and to the left

ALT = ("A square sail seen from the side, tilted, with sunlight coming from the left as parallel rays. An arrow at "
       "right angles to the sail shows the force of the light on it. A small arrow on the left of the sail shows the "
       "momentum of the light that comes in, and a small arrow up and to the left shows the momentum of the light "
       "that is reflected.")


@figure("q1-02-sail", size=(WIDE, 2.6), alt=ALT)
def sail(c):
    o = np.zeros(2)
    half = 1.1
    c.segment(o - half * T, o + half * T, color="ink", width=2.2)
    c.text(o + half * T, "sail", pos="above right", size="footnotesize")
    for s in (-0.8, -0.4, 0.0, 0.4, 0.8):
        p = o + s * T
        c.arrow((-2.6, p[1]), p - (0.05, 0), color="series2", width=style.CTRL)
    c.text(o + (-2.9, 1.2), "sunlight", pos="right", size="footnotesize", color="series2")
    c.arrow(o, o + 1.3 * N, color="series5", width=style.CURVE, label=r"\mathbf{F}", pos="right")
    pin = o + (-1.5, -0.45)
    c.arrow(pin, pin + 0.7 * D, color="series1", width=style.VECTOR, label=r"\mathbf{p}_\mathrm{in}", pos="below")
    pout = o + 0.25 * T
    c.arrow(pout, pout + 0.7 * OUT, color="series1", width=style.VECTOR, label=r"\mathbf{p}_\mathrm{out}",
            pos="left")
