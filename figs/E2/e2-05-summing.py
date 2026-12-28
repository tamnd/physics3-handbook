"""E2, Chapter 5, fig:opa-summing. The summing amplifier: each input drives its own current into the virtual ground,
v_1 / R_1 and v_2 / R_2, their sum flows through R_f, and v_out = -R_f (v_1 / R_1 + v_2 / R_2) (eq:opa-summing). The
node stays at 0 V, so one input does not reach the other.

The mixer of the text: R_f = 10 kohm; a microphone of 0.10 V through R_1 = 1 kohm (gain -10) and a phone of 1.0 V
through R_2 = 10 kohm (gain -1) give 0.10 mA and 0.10 mA, -1.0 V each.
"""

from _e2_01 import ground, terminal
from _e2_05 import opamp

from phb.figlib import figure
from phb.figlib import physics as ph

R_F, R_1, R_2 = 10e3, 1e3, 10e3
assert abs(-R_F * (0.10 / R_1) + 1.0) < 1e-12 and abs(-R_F * (1.0 / R_2) + 1.0) < 1e-12

ALT = ("A circuit. Two inputs, v 1 and v 2, on the left, drive currents v 1 over R 1 and v 2 over R 2 through the "
       "resistors R 1 and R 2 into one node, marked 0 volts, at the minus input of an op-amp. The plus input is "
       "grounded. A resistor R f runs from the node over the top to the output, v out, and carries the sum of the two "
       "currents.")


@figure("e2-05-summing", size=(4.25, 2.3), alt=ALT)
def summing(c):
    p = opamp(c, (2.05, 0.95))
    ym, yp = p["-"][1], p["+"][1]
    xn = 1.5
    for y, v, r, i in ((1.65, "v_1", "R_1", r"v_1/R_1"), (0.5, "v_2", "R_2", r"v_2/R_2")):
        terminal(c, (0.1, y), v, pos="left")
        ph.wire(c, [(0.1, y), (0.3, y)])
        ph.resistor(c, (0.3, y), (1.1, y), r, size=0.55, side=1)
        ph.current(c, (0.3, y), (1.1, y), i, side=-1, length=0.3, off=0.2, color="accent")
        ph.wire(c, [(1.1, y), (xn, y)])
    ph.wire(c, [(xn, 1.65), (xn, 0.5)])
    ph.wire(c, [(xn, ym), p["-"]])
    ph.junction(c, (xn, ym))
    c.label((xn, ym), r"0\ \mathrm{V}", pos="left", size="footnotesize", color="accent", gap=3)
    yf, xo = 2.1, 3.15
    ph.wire(c, [(xn, 1.65), (xn, yf), (1.85, yf)])
    ph.junction(c, (xn, 1.65))
    ph.resistor(c, (1.85, yf), (2.85, yf), r"R_\mathrm{f}", size=0.55, side=1)
    ph.current(c, (1.85, yf), (2.85, yf), r"v_1/R_1 + v_2/R_2", side=-1, length=0.3, off=0.2)
    ph.wire(c, [(2.85, yf), (xo, yf), (xo, 0.95)])
    ph.wire(c, [p["out"], (3.5, 0.95)])
    ph.junction(c, (xo, 0.95))
    terminal(c, (3.5, 0.95), r"v_\mathrm{out}", pos="right")
    ph.wire(c, [p["+"], (1.8, yp), (1.8, 0.5)])
    ground(c, (1.8, 0.5))
