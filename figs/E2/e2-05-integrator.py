"""E2, Chapter 5, fig:opa-integrator. The inverting integrator of eq:opa-integrator on one supply: the non-inverting
input sits at V_ref, the input drives v_in / R into the inverting input, and the current goes on into the capacitor C.
The resistor R_p across C, drawn in grey, stops the drift of a real op-amp.

The numbers of ex:opa-slope and of the drift: R = 10 kohm, C = 100 nF (RC = 1.0 ms), R_p = 1 Mohm, whose corner
1 / (2 pi R_p C) = 1.6 Hz; ten times that, 16 Hz, is where the circuit integrates within half a per cent.
"""

import math

from _e2_01 import terminal
from _e2_05 import opamp

from phb.figlib import figure
from phb.figlib import physics as ph

R, C, R_P = 10e3, 100e-9, 1e6
assert abs(R * C - 1.0e-3) < 1e-12
assert abs(1 / (2 * math.pi * R_P * C) - 1.59) < 0.01
assert abs(1 - 1 / math.sqrt(1 + (1 / 10) ** 2) - 0.005) < 0.0003   # at 10 f_p the size is 0.5 % low

ALT = ("A circuit. An input terminal v in, on the left, feeds a resistor R into the minus input of an op-amp, with an "
       "arrow of the current v in over R. From that node a capacitor C runs over the top of the op-amp to its "
       "output, and above it a resistor R p, drawn in grey, runs the same way. The plus input goes down to a "
       "terminal marked V ref. The output, on the right, is marked v out.")


@figure("e2-05-integrator", size=(4.25, 2.3), alt=ALT)
def integrator(c):
    p = opamp(c, (2.05, 0.85))
    ym, yp = p["-"][1], p["+"][1]
    terminal(c, (0.25, ym))
    c.label((0.25, ym), r"v_\mathrm{in}", pos="left", size="footnotesize", gap=4)
    ph.wire(c, [(0.25, ym), (0.45, ym)])
    ph.resistor(c, (0.45, ym), (1.25, ym), "R", size=0.55, side=1)
    ph.current(c, (0.45, ym), (1.25, ym), r"v_\mathrm{in}/R", side=-1, length=0.3, off=0.2)
    xn, xo = 1.55, 3.15
    ph.wire(c, [(1.25, ym), p["-"]])
    ph.junction(c, (xn, ym))
    # the capacitor over the top, and R_p above it in grey
    yc, yr = 1.5, 2.05
    ph.wire(c, [(xn, ym), (xn, yc), (2.15, yc)])
    ph.capacitor(c, (2.15, yc), (2.55, yc), "C", side=1)
    ph.wire(c, [(2.55, yc), (xo, yc), (xo, 0.85)])
    ph.junction(c, (xn, yc))
    ph.junction(c, (xo, yc))
    ph.wire(c, [(xn, yc), (xn, yr), (1.95, yr)], color="mutedtext")
    ph.resistor(c, (1.95, yr), (2.75, yr), r"R_\mathrm{p}", size=0.55, side=1, color="mutedtext")
    ph.wire(c, [(2.75, yr), (xo, yr), (xo, yc)], color="mutedtext")
    # the output
    ph.wire(c, [p["out"], (3.6, 0.85)])
    ph.junction(c, (xo, 0.85))
    terminal(c, (3.6, 0.85))
    c.label((3.6, 0.85), r"v_\mathrm{out}", pos="right", size="footnotesize", gap=4)
    # the non-inverting input at the reference
    ph.wire(c, [p["+"], (1.75, yp), (1.75, 0.2)])
    terminal(c, (1.75, 0.2))
    c.label((1.75, 0.2), r"V_\mathrm{ref}", pos="below", size="footnotesize", gap=4)
