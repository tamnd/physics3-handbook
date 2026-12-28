"""E2, Chapter 5, fig:opa-lab-setup. The circuit of lab:opa-integrator: pin 8 of the board gives a square wave
through R = 100 kohm into the inverting input (pin 2) of one half of an MCP6002; C = 100 nF and R_p = 1 Mohm run
from pin 2 to the output (pin 1), which the input A0 reads; two resistors of 10 kohm, with a ceramic capacitor of
100 nF across the lower one, halve the 5 V of the board to make V_ref at pin 3, which a wire takes to the input A1;
the chip takes its supply at its
pins 8 and 4 from the pins 5V and GND of the board.
"""

import math

from _e2_01 import ground, terminal
from _e2_05 import opamp

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

R, C, R_P = 100e3, 100e-9, 1e6
assert abs(R * C - 10e-3) < 1e-12 and abs(1 / (2 * math.pi * R_P * C) - 1.59) < 0.01

ALT = ("A circuit. On the left, a terminal marked board pin 8 feeds a resistor of 100 kilohms into pin 2, the minus input "
       "of an op-amp. From that node a capacitor of 100 nanofarads, and above it a resistor of 1 megohm, run over "
       "the top of the op-amp to its output, pin 1, which goes on to a terminal marked A0. Below, two resistors of "
       "10 kilohms in series run from a terminal marked 5V down to the ground, with a capacitor of 100 nanofarads "
       "across the lower one; their middle, V ref, goes to pin 3, the plus input, and on along the bottom to a "
       "terminal marked A1. The op-amp takes its supply from 5V at its pin 8 and from the ground at its pin 4.")


@figure("e2-05-lab-setup", size=(WIDE, 2.7), alt=ALT)
def lab_setup(c):
    p = opamp(c, (2.4, 1.5), supply=True)
    ym, yp = p["-"][1], p["+"][1]
    xn, xo = 1.75, 3.5
    terminal(c, (0.0, ym))
    c.label((0.0, ym), r"\mathrm{board\ pin}\ 8", pos="left", size="footnotesize", gap=4)
    ph.wire(c, [(0.0, ym), (0.3, ym)])
    ph.resistor(c, (0.3, ym), (1.3, ym), r"100\ \mathrm{k}\Omega", size=0.55, side=1)
    ph.wire(c, [(1.3, ym), p["-"]])
    ph.junction(c, (xn, ym))
    # C and R_p over the top
    yc, yr = 2.3, 2.9
    ph.wire(c, [(xn, ym), (xn, yr), (2.25, yr)])
    ph.resistor(c, (2.25, yr), (3.05, yr), r"1\ \mathrm{M}\Omega", size=0.55, side=1)
    ph.wire(c, [(3.05, yr), (xo, yr), (xo, 1.5)])
    ph.wire(c, [(xn, yc), (2.5, yc)])
    ph.capacitor(c, (2.5, yc), (2.8, yc), r"100\ \mathrm{nF}", side=1)
    ph.wire(c, [(2.8, yc), (xo, yc)])
    for pt in ((xn, yc), (xo, yc), (xo, 1.5)):
        ph.junction(c, pt)
    ph.wire(c, [p["out"], (3.9, 1.5)])
    terminal(c, (3.9, 1.5))
    c.label((3.9, 1.5), r"\mathrm{A0}", pos="right", size="footnotesize", gap=4)
    # the pin numbers of the chip
    c.label(p["-"], "2", pos="above left", size="scriptsize", gap=1)
    c.label(p["+"], "3", pos="below left", size="scriptsize", gap=1)
    c.label(p["out"], "1", pos="below", size="scriptsize", gap=2)
    # the supply of the chip
    c.label(p["top"], r"8,\ \mathrm{to}\ 5\mathrm{V}", pos="right", size="scriptsize", gap=2)
    c.label(p["bot"], "4", pos="right", size="scriptsize", gap=3)
    ground(c, p["bot"])
    # the divider and its capacitor
    xd, yn = 1.2, 0.9
    terminal(c, (xd, 1.4))
    c.label((xd, 1.4), r"5\mathrm{V}", pos="left", size="footnotesize", gap=4)
    ph.resistor(c, (xd, 1.35), (xd, 0.97), r"10\ \mathrm{k}\Omega", size=0.35, side=-1)
    ph.wire(c, [(xd, 0.97), (xd, 0.85)])
    ph.junction(c, (xd, yn))
    ph.resistor(c, (xd, 0.85), (xd, 0.4), r"10\ \mathrm{k}\Omega", size=0.35, side=1)
    ground(c, (xd, 0.4))
    ph.wire(c, [(xd, yn), (0.55, yn), (0.55, 0.78)])
    ph.capacitor(c, (0.55, 0.78), (0.55, 0.52), r"100\ \mathrm{nF}", side=-1)
    ground(c, (0.55, 0.52))
    ph.wire(c, [(xd, yn), (1.95, yn), (1.95, yp), p["+"]])
    c.label((1.95, yn), r"V_\mathrm{ref}", pos="below right", size="footnotesize", gap=2)
    # V_ref also goes to the input A1, which reads it with the same converter as A0
    ya = 0.45
    ph.junction(c, (1.95, yn))
    ph.wire(c, [(1.95, yn), (1.95, ya), (3.9, ya)])
    terminal(c, (3.9, ya))
    c.label((3.9, ya), r"\mathrm{A1}", pos="right", size="footnotesize", gap=4)
