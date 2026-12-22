"""F4, Chapter 4, fig:dlt-kicked. The kicked oscillator of ex:dlt-kick-ring.

The mode m = 0.10 kg, f0 = 880 Hz, Q = 50 gets the impulse J = 0.010 N s. (a) The velocity over the first 0.6 ms:
after a kick (accent) it is (J/m) exp(-gamma t)(cos omega_d t - (gamma/omega_d) sin omega_d t), which jumps to
0.100 m/s at t = 0 (asserted); after half-sine pushes of 0.30 ms (ink, dashed) and 0.10 ms (ink, dotted) it is the
convolution of that unit velocity with the push, summed on a grid of 0.25 us. (b) The ring J h(t) in um over 50 ms
(accent), with the first amplitude J/(m omega_d) = 18.087 um (asserted) and the envelope +-18.087 exp(-gamma t)
(ink, dashed); omega_0 = 5529.2 rad/s, gamma = 55.292 1/s and f_d = 879.956 Hz (asserted).
"""

import math

import numpy as np
from _f4_04 import halfsine
from _f4_04b import GAMMA, M, Q, W0, WD, ring, ring_v

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

J = 0.010
assert round(W0, 1) == 5529.2 and round(GAMMA, 3) == 55.292 and round(WD / (2 * math.pi), 3) == 879.956
A1 = J / (M * WD)
assert round(A1 * 1e6, 3) == 18.087
assert round(float(J * ring_v(np.array([1e-12]), M, W0, Q)[0]), 3) == 0.100
DT = 0.25e-6
TV = np.arange(-0.05e-3, 0.6e-3 + DT / 2, DT)
UNIT = ring_v(np.arange(0, 0.7e-3, DT), M, W0, Q)


def push_v(tau):
    f = halfsine(np.arange(0, 0.7e-3, DT), tau, J)
    v = np.convolve(f, UNIT)[: len(f)] * DT
    out = np.zeros_like(TV)
    k = TV >= 0
    out[k] = v[: k.sum()]
    return out


V3, V1 = push_v(0.30e-3), push_v(0.10e-3)
VK = J * ring_v(TV, M, W0, Q)
TR = np.linspace(0, 50e-3, 2201)
XR = J * ring(TR, M, W0, Q) * 1e6
ENV = A1 * 1e6 * np.exp(-GAMMA * TR)

ALT = ("(a) Three curves of velocity against time in milliseconds from 0 to 0.6. One jumps straight up to 0.1 metre "
       "per second at time 0 and then swings down like a cosine to about minus 0.1. A dashed curve and a dotted "
       "curve rise smoothly from 0 instead, over 0.3 and 0.1 milliseconds, and then follow the first. (b) A fast "
       "oscillation against time from 0 to 50 milliseconds that starts at about 18 micrometres and shrinks inside "
       "a dashed envelope to about 1 micrometre.")


@figure("f4-04-kicked", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def kicked(a, b):
    f = ph.Frame(a, (-0.05, 0.6), (-0.12, 0.12), box=(0, 0, 2.3, 1.6))
    f.axes("t", "v", "ms", "m/s", xticks=[0, 0.2, 0.4, 0.6], yticks=[-0.1, 0, 0.1], grid=False, xat=-0.12)
    a.path([f(-0.05, 0.0), f(0.6, 0.0)], color="muted", width=style.GRID)
    f.curve((TV * 1e3, V3), color="ink", width=style.CURVE, dash="dashed")
    f.curve((TV * 1e3, V1), color="ink", width=style.CURVE, dash="dotted")
    f.curve((TV * 1e3, VK), color="accent", width=style.CURVE)
    a.label(f(0.02, 0.105), "\\text{kick}", pos="right", size="small")
    a.caption = "the velocity"

    g = ph.Frame(b, (0, 50), (-20, 20), box=(0, 0, 2.3, 1.6))
    g.axes("t", "x", "ms", "\\mu m", xticks=[0, 10, 20, 30, 40, 50], yticks=[-20, -10, 0, 10, 20], grid=False,
           xat=-20)
    g.curve((TR * 1e3, XR), color="accent", width=style.VECTOR)
    g.curve((TR * 1e3, ENV), color="ink", width=style.CTRL, dash="dashed")
    g.curve((TR * 1e3, -ENV), color="ink", width=style.CTRL, dash="dashed")
    b.caption = "the ring $J\\,h(t)$"
