"""E2, Chapter 5, fig:opa-rules. The golden rules at work in the amplifier of fig:opa-predict with the typical MCP6002,
A_0 = 398 000 [microchip2020mcp6002].

With beta_f = 1/11 the output is 2.19994 V (ex:opa-sixteen), and the divider gives the inverting input
2.19994 V / 11 = 0.1999945 V, 5.5 uV below the 0.2000000 V of the non-inverting input. The divider carries
0.1999945 V / 10 kohm = 20 uA through both resistors; the inputs take about 1 pA, a millionth of it.
"""

from _e2_01 import ground
from _e2_05 import A_TYP, I_BIAS, noninv, opamp

from phb.figlib import figure, style
from phb.figlib import physics as ph

V_IN, RF, RG = 0.20, 100e3, 10e3
V_OUT = V_IN * noninv(A_TYP, RG / (RF + RG))
V_MINUS = V_OUT * RG / (RF + RG)
assert abs(V_OUT - 2.19994) < 0.00001 and abs(V_MINUS - 0.1999945) < 0.00000005
assert abs((V_IN - V_MINUS) - 5.5e-6) < 0.05e-6 and abs(V_MINUS / RG - 20e-6) < 0.01e-6
assert abs(I_BIAS / (V_MINUS / RG) - 5e-8) < 0.01e-8

ALT = ("The circuit of the non-inverting amplifier again, with its numbers. The plus input is at 0.2000000 volts "
       "and the minus input at 0.1999945 volts, and a small double arrow between them reads 5.5 microvolts. Above the "
       "op-amp, the currents into the two inputs are about 1 picoampere. The output is at 2.19994 volts. An arrow "
       "of 20 microamperes runs back along the resistor of 100 kilohms, from the output towards the minus input, "
       "and a second arrow of 20 microamperes runs down the resistor of 10 kilohms to the ground.")


@figure("e2-05-rules", size=(4.25, 2.5), alt=ALT)
def rules(c):
    p = opamp(c, (1.9, 1.15), minus_top=False)
    xs = 0.0
    ph.wire(c, [p["+"], (xs, p["+"][1]), (xs, 0.6)])
    ph.battery(c, (xs, 0.0), (xs, 0.6), r"0.20\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ground(c, (xs, 0.0))
    c.label((0.95, p["+"][1]), r"0.2000000\ \mathrm{V}", pos="above", size="footnotesize")
    xj, yj = 1.5, 0.15
    ph.wire(c, [p["-"], (xj, p["-"][1]), (xj, yj)])
    ph.junction(c, (xj, yj))
    c.label((xj, p["-"][1]), r"0.1999945\ \mathrm{V}", pos="left", size="footnotesize")
    ph.wire(c, [(xj, yj), (1.75, yj)])
    ph.resistor(c, (1.75, yj), (2.75, yj), r"100\ \mathrm{k}\Omega", size=0.55, side=-1)
    ph.current(c, (2.75, yj), (1.75, yj), r"20\ \mu\mathrm{A}", side=-1, length=0.3, off=0.22)
    xo = 3.05
    ph.wire(c, [(2.75, yj), (xo, yj), (xo, 1.15)])
    ph.wire(c, [p["out"], (3.3, 1.15)])
    ph.junction(c, (xo, 1.15))
    c.label((3.3, 1.15), r"2.19994\ \mathrm{V}", pos="right", size="footnotesize")
    ph.resistor(c, (xj, yj), (xj, -0.5), r"10\ \mathrm{k}\Omega", size=0.45, side=-1)
    ph.current(c, (xj, yj), (xj, -0.5), r"20\ \mu\mathrm{A}", t=0.75, side=1, length=0.22, off=0.15)
    ground(c, (xj, -0.5))
    # the two rules: the inputs differ by microvolts and take picoamperes
    xa = 1.68
    c.path([(xa, p["-"][1]), (xa, p["+"][1])], color="muted", width=style.CTRL, arrow="<->")
    c.label((xa, 1.15), r"5.5\ \mu\mathrm{V}", pos="left", size="footnotesize", color="accent", halo=True)
    c.label((2.25, 1.75), r"i_+ \approx i_- \approx 1\ \mathrm{pA}", pos="center", size="footnotesize",
            color="mutedtext")
