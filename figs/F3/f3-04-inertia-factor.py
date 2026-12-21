"""F3, Chapter 4, fig:mul-inertia-factor. The Earth on the scale of the moment of inertia factor I/(MR^2).

A scale from 0 to 0.7 with a point mass at the centre (0), a uniform ball (2/5) and a thin shell (2/3), and an
inset from 0.330 to 0.332 for the three values of the Earth. PREM: I = 8.02020e37 kg m^2, M = 5.97318e24 kg and
R = 6371 km give 0.33080 (asserted). The measured factor is J2/H = 1.0826e-3/0.0032738 = 0.3307 (asserted), in the
accent. The two-layer model of ex:mul-two-layer, a core of radius 3480 km in an Earth of mean density 5513 kg/m^3, is
fitted to 0.3307: its core density, 12505 kg/m^3, gives back 0.3307 (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style

PREM = 8.02020e37 / (5.97318e24 * 6.371e6 ** 2)
MEASURED = 1.0826e-3 / 0.0032738
Q, RHOBAR, RHOC = 3480 / 6371.0, 5513.0, 12505.0
RHOM = (RHOBAR - RHOC * Q ** 3) / (1 - Q ** 3)
TWO = 0.4 * (RHOM + (RHOC - RHOM) * Q ** 5) / RHOBAR
assert round(PREM, 5) == 0.33080 and round(MEASURED, 4) == 0.3307 and round(TWO, 4) == 0.3307
assert round(100 * (PREM - MEASURED) / MEASURED, 2) == 0.03
EARTH = 0.3307                                  # the three values of the Earth, as the text prints them

L = 11.0                                        # the length of the scale from 0 to 0.7 (drawing units)
X0, X1 = 0.330, 0.332                           # the range of the inset
IL, IY = 6.0, -2.4                              # the length of the inset and its height in the drawing
IC = 7.0                                        # the centre of the inset, to the right of its range on the scale

ALT = ("A horizontal scale of the moment of inertia factor I over M R squared from 0 to 0.7, with ticks every 0.1. "
       "Marks on it: a point mass at the centre at 0, the Earth at 0.331, a uniform ball at 0.400 and a thin shell "
       "at 0.667. Two dashed lines lead from the Earth mark down to an enlarged scale from 0.330 to 0.332. On it "
       "the measured Earth sits at 0.3307 in the accent colour; the two-layer model, fitted to it, is marked at the "
       "same place, 0.3307, and PREM a hair to the right at 0.3308.")


def at(v):
    return np.array([L * v / 0.7, 0.0])


def inset(v):
    return np.array([IC - IL / 2 + IL * (v - X0) / (X1 - X0), IY])


@figure("f3-04-inertia-factor", size=(4.7, 1.9), alt=ALT)
def factor(c):
    c.arrow(at(0) - (0.2, 0), at(0.7) + (0.5, 0), color="ink", width=style.AXIS)
    c.label(at(0.7) + (0.5, 0), "I/(MR^2)", pos="right", gap=3)
    for k in range(8):
        c.tick(at(k / 10), (0, 1), length=4.0)
        c.label(at(k / 10), f"{k / 10:.1f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for v, name in ((0.0, "point mass at the centre"), (0.4, "uniform ball 0.400")):
        c.point(at(v), r=2.2)
        c.text(at(v), name, pos="above right", size="footnotesize", gap=4)
    c.point(at(2 / 3), r=2.2)                   # the shell on a raised row, clear of the label of the ball
    c.segment(at(2 / 3) + (0, 0.2), at(2 / 3) + (0, 0.85), color="muted", width=style.CONSTR)
    c.text(at(2 / 3) + (0, 0.85), "thin shell 0.667", pos="above", size="footnotesize", gap=2)
    c.point(at(EARTH), color="accent", r=2.2)
    c.text(at(EARTH), "Earth", pos="above", size="footnotesize", gap=4, color="accent")

    c.segment(inset(X0), inset(X1), color="ink", width=style.AXIS)
    for v in (X0, X1):
        c.segment(at(v) - (0, 0.35), inset(v) + (0, 0.25), color="muted", width=style.CONSTR, dash="dashed")
    for v in (0.330, 0.331, 0.332):
        c.tick(inset(v), (0, 1), length=4.0)
    for v in (X0, X1):
        c.label(inset(v), f"{v:.3f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    p, q = inset(EARTH), inset(round(PREM, 4))
    c.segment(p, p + (0, 0.75), color="ink", width=style.CONSTR)
    c.segment(q, q + (0, 0.75), color="ink", width=style.CONSTR)
    c.text(p + (0, 0.75), f"two-layer model {EARTH:.4f}", pos="left", size="footnotesize", gap=2)
    c.text(q + (0, 0.75), f"PREM {PREM:.4f}", pos="right", size="footnotesize", gap=2)
    c.point(p, color="accent", r=2.6)
    c.text(p, f"measured Earth {EARTH:.4f}", pos="below", size="footnotesize", gap=5, color="accent")
