"""E2, Chapter 4, fig:trn-model. The small-signal model of a bipolar transistor at its operating point: r_pi from the
base to the emitter, a current source g_m v_be from the collector to the emitter, and r_o across it.

For the stage of fig:trn-bias, I_C = 0.877 mA gives g_m = I_C/V_T = 34.1 mS, r_pi = beta/g_m = 4.40 kohm with
beta = 150, and r_o = (V_A + V_CE)/I_C = 141 kohm with V_A = 120 V and V_CE = 4.0 V.
"""

from _e2_01 import current_source, terminal
from _e2_04 import BETA, V_A, V_T

from phb.figlib import figure
from phb.figlib import physics as ph

IC, VCE = 0.877e-3, 4.0
GM = IC / V_T
R_PI, R_O = BETA / GM, (V_A + VCE) / IC
assert abs(GM - 34.1e-3) < 0.1e-3 and abs(R_PI - 4.40e3) < 0.01e3 and abs(R_O - 141e3) < 1e3

ALT = ("A circuit model. On the left, a terminal B; from it a resistor r pi goes down to a bottom wire, with a plus "
       "sign at its top and a minus sign at its bottom and the label v b e between them. On the right, a terminal C; "
       "from it a current source g m v b e, a circle with an arrow pointing down, goes down to the bottom wire, and a "
       "resistor r o stands beside it, also from C to the bottom wire. The bottom wire ends in a terminal E.")


@figure("e2-04-model", size=(3.2, 1.7), alt=ALT)
def model(c):
    top, bot = 1.35, 0.15
    xb, xp, xg, xo, xc = 0.0, 0.55, 1.75, 2.45, 2.9
    terminal(c, (xb, top))
    c.text((xb - 0.04, top), "B", pos="left", size="footnotesize")
    ph.wire(c, [(xb, top), (xp, top)])
    ph.resistor(c, (xp, top), (xp, bot), r"r_\pi", size=0.5, side=1)
    c.label((xp - 0.12, top - 0.18), "+", pos="left", size="footnotesize")
    c.label((xp - 0.12, bot + 0.18), "-", pos="left", size="footnotesize")
    c.label((xp - 0.14, (top + bot) / 2), r"v_\mathrm{be}", pos="left", size="footnotesize")
    terminal(c, (xc, top))
    c.text((xc + 0.04, top), "C", pos="right", size="footnotesize")
    ph.wire(c, [(xg, top), (xc, top)])
    ph.junction(c, (xo, top))
    current_source(c, (xg, top), (xg, bot), r"g_\mathrm{m}v_\mathrm{be}", side=-1)
    ph.resistor(c, (xo, top), (xo, bot), r"r_\mathrm{o}", size=0.5, side=1)
    ph.junction(c, (xo, bot))
    ph.wire(c, [(xb, bot), (xc, bot)])
    ph.junction(c, (xp, bot))
    ph.junction(c, (xg, bot))
    terminal(c, (xc, bot))
    terminal(c, (xb, bot))
    c.text((xc + 0.04, bot), "E", pos="right", size="footnotesize")
    c.text((xb - 0.04, bot), "E", pos="left", size="footnotesize")
