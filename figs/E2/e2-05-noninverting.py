"""E2, Chapter 5, fig:opa-noninverting. (a) The non-inverting amplifier: the signal goes to the non-inverting input,
and the divider of R_f and R_g feeds the output back, so that the gain is 1 + R_f / R_g (eq:opa-noninverting).
(b) The voltage follower: the output is joined straight to the inverting input, beta_f = 1, and the gain is 1.
In both the source sees the input of the op-amp, 1e13 ohm for the MCP6002 [microchip2020mcp6002].
"""

from _e2_01 import ground, terminal
from _e2_05 import A_TYP, noninv, opamp

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert abs(noninv(A_TYP, 1.0) - 0.9999975) < 1e-7

ALT = ("Two circuits. In the first, the input v in goes to the plus input of an op-amp. From the output, v out, a "
       "resistor R f runs back under the op-amp to a point that joins the minus input, and a resistor R g goes from "
       "that point down to the ground. Beside it: G equals 1 plus R f over R g. In the second, the input v in goes to "
       "the plus input, and a plain wire runs from the output back under the op-amp to the minus input. Beside it: G "
       "equals 1.")


@figure("e2-05-noninverting", size=(FULL, 2.0), panels=2, ratios=(1.25, 1.0), alt=ALT)
def noninverting(a, b):
    p = opamp(a, (0.9, 1.1), minus_top=False)
    terminal(a, (0.25, p["+"][1]), r"v_\mathrm{in}", pos="left")
    ph.wire(a, [(0.25, p["+"][1]), p["+"]])
    xj, yj = 0.55, 0.35
    ph.wire(a, [p["-"], (xj, p["-"][1]), (xj, yj)])
    ph.junction(a, (xj, yj))
    ph.wire(a, [(xj, yj), (0.8, yj)])
    ph.resistor(a, (0.8, yj), (1.7, yj), r"R_\mathrm{f}", size=0.55, side=-1)
    xo = 1.95
    ph.wire(a, [(1.7, yj), (xo, yj), (xo, 1.1)])
    ph.wire(a, [p["out"], (2.3, 1.1)])
    ph.junction(a, (xo, 1.1))
    terminal(a, (2.3, 1.1), r"v_\mathrm{out}", pos="right")
    ph.resistor(a, (xj, yj), (xj, -0.3), r"R_\mathrm{g}", size=0.45, side=-1)
    ground(a, (xj, -0.3))
    a.label((1.2, -0.15), r"G = 1 + \frac{R_\mathrm{f}}{R_\mathrm{g}}", pos="right", size="footnotesize")
    a.caption = "non-inverting amplifier"
    q = opamp(b, (0.6, 1.1), minus_top=False)
    terminal(b, (0.0, q["+"][1]), r"v_\mathrm{in}", pos="left")
    ph.wire(b, [(0.0, q["+"][1]), q["+"]])
    xo = 1.65
    ph.wire(b, [q["-"], (0.3, q["-"][1]), (0.3, 0.35), (xo, 0.35), (xo, 1.1)])
    ph.wire(b, [q["out"], (2.0, 1.1)])
    ph.junction(b, (xo, 1.1))
    terminal(b, (2.0, 1.1), r"v_\mathrm{out}", pos="right")
    b.label((0.9, 0.05), "G = 1", pos="center", size="footnotesize")
    b.caption = "follower"
