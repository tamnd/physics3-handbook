"""F4, Chapter 4, fig:dlt-exr-yukawa. The screened potential and the flux of its gradient (exr:dlt-yukawa).

lambda = 1. (a) e^(-r)/r (accent) and 1/r (ink, dashed) against r from 0.1 to 4. (b) The flux of the gradient out
of a sphere of radius R, 4 pi R^2 d/dR(e^(-R)/R) = -4 pi (1 + R) e^(-R) (accent), against R from 0 to 4, with the
line -4 pi (dashed). The divergence theorem holds: the volume integral of e^(-r)/r over the ball, minus 4 pi, equals
the flux to 1e-6 at R = 0.5, 1 and 2 (asserted, trapezoid sums).
"""

import math

import numpy as np
from _f4_04 import running

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def flux(r):
    return -4 * math.pi * (1 + r) * np.exp(-r)


for rr in (0.5, 1.0, 2.0):
    r = np.linspace(0, rr, 200001)
    vol = running(r, 4 * math.pi * r * np.exp(-r))[-1]
    assert abs(vol - 4 * math.pi - flux(rr)) < 1e-6
R = np.linspace(0.1, 4, 781)

ALT = ("(a) Two curves against r from 0 to 4 that both rise steeply near 0: a dashed one for 1 over r and a coloured "
       "one that falls much faster beyond r equals 1. (b) A coloured curve against R that starts at minus 12.6 at "
       "R equals 0 and rises towards 0, with a dashed line at minus 12.6.")


@figure("f4-04-exr-yukawa", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def exr_yukawa(a, b):
    f = ph.Frame(a, (0, 4), (0, 5.5), box=(0, 0, 2.3, 1.6))
    f.axes("r", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2, 3, 4, 5], grid=False)
    rr = np.linspace(0.18, 4, 761)
    f.curve((rr, 1 / rr), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((rr, np.exp(-rr) / rr), color="accent", width=style.CURVE)
    a.label(f(1.5, 1 / 1.5), "1/r", pos="above right", size="small")
    a.label(f(1.0, math.exp(-1.0)), "e^{-r}/r", pos="below left", size="small")
    a.caption = "the potentials"

    g = ph.Frame(b, (0, 4), (-14, 1), box=(0, 0, 2.3, 1.6))
    g.axes("R", "\\Phi", xticks=[0, 1, 2, 3, 4], yticks=[-12, -8, -4, 0], grid=False, xat=-14)
    b.path([g(0, -4 * math.pi), g(4, -4 * math.pi)], color="ink", width=style.CTRL, dash="dashed")
    r0 = np.linspace(0, 4, 801)
    g.curve((r0, flux(r0)), color="accent", width=style.CURVE)
    b.label(g(2.4, -4 * math.pi), "-4\\pi", pos="above", size="small")
    b.caption = "the flux of the gradient"
