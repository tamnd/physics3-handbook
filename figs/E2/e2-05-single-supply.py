"""E2, Chapter 5, fig:opa-single-supply. The inverting amplifier of ex:opa-minus-ten on the 5.0 V of USB.

Two resistors of 100 kohm make V_ref = 2.5 V, and 10 uF across the lower one keeps the noise of the supply out: with
the Thevenin resistance of 50 kohm the corner is 1 / (2 pi 50 kohm 10 uF) = 0.32 Hz. The non-inverting input sits at
V_ref. A capacitor of 10 uF couples the source in through R_in = 10 kohm (a high-pass at 1 / (2 pi 10 kohm 10 uF) =
1.6 Hz), and R_f = 100 kohm sets the gain to -10. A capacitor of 0.1 uF from pin 8 to pin 4 follows the data sheet
[microchip2020mcp6002].
"""

import math

from _e2_01 import ground, terminal
from _e2_02 import ac_source
from _e2_05 import V_REF, opamp

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

R_DIV, C_REF, C_IN, R_IN, R_F = 100e3, 10e-6, 10e-6, 10e3, 100e3
assert abs(V_REF - 2.5) < 1e-12 and abs(-R_F / R_IN + 10) < 1e-12
assert abs(1 / (2 * math.pi * R_DIV / 2 * C_REF) - 0.32) < 0.005
assert abs(1 / (2 * math.pi * R_IN * C_IN) - 1.6) < 0.01

ALT = ("A circuit on one supply. A source v in, on the left, feeds a capacitor of 10 microfarads and then a resistor R "
       "in of 10 kilohms into the minus input of an op-amp. A resistor R f of 100 kilohms runs over the top from the "
       "minus input to the output, v out. Below, a resistor of 100 kilohms runs from plus 5.0 volts to a point marked "
       "V ref equals 2.5 volts, and a second resistor of 100 kilohms and a capacitor of 10 microfarads go from that "
       "point down to the ground. The point feeds the plus input. At the top right, a capacitor of 0.1 microfarads "
       "goes from plus 5.0 volts at pin 8 to the ground at pin 4.")


@figure("e2-05-single-supply", size=(FULL, 2.4), alt=ALT)
def single_supply(c):
    p = opamp(c, (2.9, 1.05))
    ym, yp = p["-"][1], p["+"][1]
    # the signal path
    ac_source(c, (0.2, 0.0), (0.2, ym), r"v_\mathrm{in}", side=1)
    ph.wire(c, [(0.2, ym), (0.4, ym)])
    ph.capacitor(c, (0.4, ym), (0.85, ym), r"10\ \mu\mathrm{F}", side=1)
    ph.wire(c, [(0.85, ym), (1.05, ym)])
    ph.resistor(c, (1.05, ym), (1.85, ym), r"R_\mathrm{in} = 10\ \mathrm{k}\Omega", size=0.55, side=1)
    xn, yf, xo = 2.3, 1.95, 3.95
    ph.wire(c, [(1.85, ym), p["-"]])
    ph.junction(c, (xn, ym))
    ph.wire(c, [(xn, ym), (xn, yf), (2.6, yf)])
    ph.resistor(c, (2.6, yf), (3.6, yf), r"R_\mathrm{f} = 100\ \mathrm{k}\Omega", size=0.55, side=1)
    ph.wire(c, [(3.6, yf), (xo, yf), (xo, 1.05)])
    ph.wire(c, [p["out"], (4.4, 1.05)])
    ph.junction(c, (xo, 1.05))
    terminal(c, (4.4, 1.05))
    # the reference at half the supply
    xr = 2.0
    terminal(c, (1.0, yp), r"+5.0\ \mathrm{V}", pos="left")
    ph.resistor(c, (1.0, yp), (1.75, yp), r"100\ \mathrm{k}\Omega", size=0.5, side=-1)
    ph.wire(c, [(1.75, yp), p["+"]])
    ph.junction(c, (xr, yp))
    ph.junction(c, (2.45, yp))
    ph.resistor(c, (xr, yp), (xr, 0.0), r"100\ \mathrm{k}\Omega", size=0.45, side=-1)
    ph.capacitor(c, (2.45, yp), (2.45, 0.0), r"10\ \mu\mathrm{F}", side=1, size=0.12, plate=0.16)
    c.label((2.2, yp), r"V_\mathrm{ref}", pos="above", size="footnotesize", color="accent", gap=3)
    # the bottom wire
    ph.wire(c, [(0.2, 0.0), (4.4, 0.0)])
    ph.junction(c, (xr, 0.0))
    ph.junction(c, (2.45, 0.0))
    terminal(c, (4.4, 0.0))
    ground(c, (1.1, 0.0))
    c.label((4.45, 0.52), r"v_\mathrm{out}", pos="right", size="footnotesize")
    # the supply pins and their bypass capacitor
    xb = 4.7
    terminal(c, (xb, 2.3), r"+5.0\ \mathrm{V}", pos="left")
    ph.capacitor(c, (xb, 2.3), (xb, 1.7), r"0.1\ \mu\mathrm{F}", side=1, size=0.12, plate=0.16)
    ground(c, (xb, 1.7))
    c.text((xb + 0.12, 2.3), "pin 8", pos="right", size="footnotesize")
    c.text((xb + 0.12, 1.62), "pin 4", pos="right", size="footnotesize")
