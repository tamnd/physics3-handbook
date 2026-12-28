"""E2, Chapter 5, fig:opa-predict. An MCP6002 on 5.0 V as a non-inverting amplifier: 0.20 V at the input, a divider of
100 kohm and 10 kohm from the output to the inverting input, and a voltmeter at the output that reads 2.20 V. A chip
of the least open-loop gain has 16 times less gain than the typical one [microchip2020mcp6002]: what does it read?

The answer of ex:opa-sixteen: 2.19994 V with the typical chip, 2.1990 V with the least.
"""

from _e2_01 import ground
from _e2_05 import A_MIN, A_TYP, noninv, opamp

from phb.figlib import figure
from phb.figlib import physics as ph

V_IN, RF, RG = 0.20, 100e3, 10e3
assert abs(V_IN * (1 + RF / RG) - 2.20) < 1e-9 and abs(A_TYP / A_MIN - 15.85) < 0.01
assert abs(V_IN * noninv(A_TYP, RG / (RF + RG)) - 2.19994) < 0.00001
assert abs(V_IN * noninv(A_MIN, RG / (RF + RG)) - 2.1990) < 0.0001

ALT = ("A circuit. An op-amp marked MCP6002 has its top pin at plus 5.0 volts and its bottom pin at the ground. A "
       "battery of 0.20 volts on the left feeds its plus input. Its output, on the right, goes down through a "
       "voltmeter to the ground; the meter reads 2.20 volts. From the output a resistor of 100 kilohms runs back to "
       "the left along the bottom, to a point that joins the minus input; from there a resistor of 10 kilohms goes "
       "down to the ground. Beside the meter: A zero divided by 16, and a question mark.")


@figure("e2-05-predict", size=(4.25, 2.5), alt=ALT)
def predict(c):
    p = opamp(c, (1.6, 1.15), minus_top=False, supply=True)
    c.text((1.2, 1.7), "MCP6002", pos="center", size="footnotesize")
    c.point(p["top"], None, hollow=True, r=2.0)
    c.label(p["top"], r"+5.0\ \mathrm{V}", pos="right", size="footnotesize")
    ground(c, p["bot"])
    # the source
    xs = 0.35
    ph.wire(c, [p["+"], (xs, p["+"][1]), (xs, 0.6)])
    ph.battery(c, (xs, 0.0), (xs, 0.6), r"0.20\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ground(c, (xs, 0.0))
    # the divider
    xj, yj = 1.2, 0.15
    ph.wire(c, [p["-"], (xj, p["-"][1]), (xj, yj)])
    ph.junction(c, (xj, yj))
    ph.wire(c, [(xj, yj), (1.45, yj)])
    ph.resistor(c, (1.45, yj), (2.45, yj), r"100\ \mathrm{k}\Omega", size=0.55, side=-1)
    xo = 2.75
    ph.wire(c, [(2.45, yj), (xo, yj), (xo, 1.15)])
    ph.wire(c, [p["out"], (3.2, 1.15)])
    ph.junction(c, (xo, 1.15))
    ph.resistor(c, (xj, yj), (xj, -0.5), r"10\ \mathrm{k}\Omega", size=0.45, side=-1)
    ground(c, (xj, -0.5))
    # the voltmeter at the output
    ph.meter(c, (3.2, 1.15), (3.2, 0.35), "V", side=-1)
    ground(c, (3.2, 0.35))
    c.label((3.45, 0.85), r"2.20\ \mathrm{V}", pos="right", size="footnotesize")
    c.label((3.45, 0.55), r"A_0/16:\ ?", pos="right", size="footnotesize", color="accent")
