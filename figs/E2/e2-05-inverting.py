"""E2, Chapter 5, fig:opa-inverting. The inverting amplifier: the non-inverting input is grounded, feedback holds the
inverting input at 0 V (a virtual ground), the input drives v_in / R_in into that node, and the current goes on
through R_f, so that v_out = -(R_f / R_in) v_in (eq:opa-inverting).

The numbers of ex:opa-minus-ten: R_in = 10 kohm, R_f = 100 kohm, 0.20 V in gives 20 uA and -2.0 V out.
"""

from _e2_01 import ground, terminal
from _e2_02 import ac_source
from _e2_05 import A_TYP, inv, opamp

from phb.figlib import figure
from phb.figlib import physics as ph

V_IN, R_IN, R_F = 0.20, 10e3, 100e3
assert abs(V_IN / R_IN - 20e-6) < 1e-12 and abs(-R_F / R_IN * V_IN + 2.0) < 1e-12
assert abs(V_IN * inv(A_TYP, R_F, R_IN) + 1.99994) < 0.00001

ALT = ("A circuit. A source v in, on the left, drives a current of 20 microamperes through a resistor R in into the "
       "minus input of an op-amp. That node is marked 0 volts. The plus input is joined to the "
       "ground. A resistor R f runs from the node over the top of the op-amp to its output, and the same 20 "
       "microamperes flows on through it. The output, v out, is marked minus 2.0 volts for 0.20 volts in.")


@figure("e2-05-inverting", size=(4.25, 2.1), alt=ALT)
def inverting(c):
    p = opamp(c, (2.05, 0.85))
    ym, yp = p["-"][1], p["+"][1]
    ac_source(c, (0.2, 0.0), (0.2, ym), r"v_\mathrm{in}", side=1)
    ph.wire(c, [(0.2, ym), (0.45, ym)])
    ph.resistor(c, (0.45, ym), (1.25, ym), r"R_\mathrm{in}", size=0.55, side=1)
    ph.current(c, (0.45, ym), (1.25, ym), r"20\ \mu\mathrm{A}", side=-1, length=0.3, off=0.2)
    xn = 1.55
    ph.wire(c, [(1.25, ym), p["-"]])
    ph.junction(c, (xn, ym))
    c.label((xn, ym), r"0\ \mathrm{V}", pos="below", size="footnotesize", color="accent", gap=3)
    # the feedback resistor over the top
    yf, xo = 1.75, 3.15
    ph.wire(c, [(xn, ym), (xn, yf), (1.8, yf)])
    ph.resistor(c, (1.8, yf), (2.85, yf), r"R_\mathrm{f}", size=0.55, side=1)
    ph.current(c, (1.8, yf), (2.85, yf), r"20\ \mu\mathrm{A}", side=-1, length=0.3, off=0.22)
    ph.wire(c, [(2.85, yf), (xo, yf), (xo, 0.85)])
    ph.wire(c, [p["out"], (3.6, 0.85)])
    ph.junction(c, (xo, 0.85))
    terminal(c, (3.6, 0.85))
    # the grounded non-inverting input and the bottom wire
    ph.wire(c, [p["+"], (1.75, yp), (1.75, 0.0)])
    ph.wire(c, [(0.2, 0.0), (3.6, 0.0)])
    ph.junction(c, (1.75, 0.0))
    terminal(c, (3.6, 0.0))
    ground(c, (1.0, 0.0))
    c.label((3.65, 0.42), r"v_\mathrm{out}", pos="right", size="footnotesize")
    c.label((3.6, 0.85), r"-2.0\ \mathrm{V}", pos="above", size="footnotesize", color="accent", gap=4)
    c.label((0.45, ym), r"0.20\ \mathrm{V}", pos="above left", size="footnotesize", color="accent")
