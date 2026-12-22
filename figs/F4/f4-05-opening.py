"""F4, Chapter 5, fig:lpl-opening. A switch closes on a series RLC circuit, and the capacitor rings.

(a) The circuit: a source of 5.0 V, a switch that closes at t = 0, R = 200 ohm, L = 100 mH and C = 1.0 uF in
series. (b) The capacitor voltage vstep(t) of _f4_05 over 6 ms (accent): it rises past 5 V (dashed) to the peak
6.7546 V at pi/omega_d = 1.0472 ms (asserted in _f4_05) and settles in a ring of 477.46 Hz. (c) The s plane in units
of 1000 1/s, with the two poles -1000 +- 3000i 1/s (accent crosses), the roots of LC s^2 + RC s + 1.
"""

import math

import numpy as np
from _f4_05 import ALPHA, TPEAK, VPEAK, WD, cross, splane, vstep

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(-0.3e-3, 6e-3, 1261)
V = vstep(T)
assert abs(float(V.max()) - VPEAK) < 1e-3
FD = WD / (2 * math.pi)
assert round(FD, 2) == 477.46
P = complex(-ALPHA, WD) / 1000

ALT = ("(a) A circuit diagram: a source, a switch marked t equals 0, a resistor R, a coil L and a capacitor C in one "
       "loop. (b) A graph of the capacitor voltage against time from 0 to 6 milliseconds. It rises from 0, passes "
       "the dashed level of 5 volts, peaks at a dot near 6.75 volts at about 1 millisecond, dips below 5 and rings "
       "with shrinking swings round 5 volts. (c) A plane with the axes Re s and Im s and two crosses, at minus 1 "
       "plus and minus 3 on the scale of thousands per second, left of the vertical axis.")


@figure("f4-05-opening", size=(FULL, 2.3), panels=3, ratios=(1.0, 1.45, 0.8), share=False, alt=ALT)
def opening(a, b, c):
    a.view(-0.75, 2.75, -0.55, 2.05)
    W, H = 2.2, 1.6
    ph.battery(a, (0, 0.45), (0, 1.15), label="5\\,\\mathrm{V}")
    ph.wire(a, [(0, 0.45), (0, 0)])
    ph.wire(a, [(0, 1.15), (0, H)])
    ph.switch(a, (0, H), (0.75, H), label="t = 0")
    ph.resistor(a, (0.75, H), (W, H), label="R")
    ph.inductor(a, (W, H), (W, 0), label="L")
    ph.capacitor(a, (W, 0), (0, 0), label="C")
    a.caption = "the circuit"

    f = ph.Frame(b, (-0.3, 6), (0, 8), box=(0, 0, 2.5, 1.6))
    f.axes("t", "v_C", "ms", "V", xticks=[0, 2, 4, 6], yticks=[0, 5], grid=False)
    b.path([f(-0.3, 5), f(6, 5)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((T * 1e3, V), color="accent", width=style.CURVE)
    f.point(TPEAK * 1e3, VPEAK, r=1.8)
    b.label(f(TPEAK * 1e3, VPEAK), "6.75\\,\\mathrm{V}", pos="right", size="small", gap=4)
    b.caption = "the capacitor voltage"

    c.view(-2.0, 2.1, -4.0, 4.6)
    splane(c, -1.8, 0.8, -3.7, 3.7, xticks=[-1], yticks=[-3, 3], zero="", yside="right")
    for p in (P, P.conjugate()):
        cross(c, (p.real, p.imag), 0.16)
    c.caption = "the poles, in $\\mathrm{ms^{-1}}$"
