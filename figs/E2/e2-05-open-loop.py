"""E2, Chapter 5, fig:opa-open-loop. The output of an MCP6002 on 5.0 V against the difference of its inputs, with no
feedback, for the typical open-loop gain, 112 dB = 398 000, and the least, 88 dB = 25 100 [microchip2020mcp6002].

The output can move from 0.025 V to 4.975 V, a range of 4.95 V. The typical chip crosses it in 4.95 V / 398 000 =
12.4 uV, the chip of least gain in 4.95 V / 25 100 = 197 uV = 0.20 mV. Both lines go through the middle of the
supply at zero difference, as for a chip with no offset.
"""

from _e2_05 import A_MIN, A_TYP, V_HI, V_LO, V_REF, clip

from phb.figlib import figure, style
from phb.figlib import physics as ph

W_TYP, W_MIN = (V_HI - V_LO) / A_TYP * 1e6, (V_HI - V_LO) / A_MIN * 1e6   # uV
assert abs(W_TYP - 12.4) < 0.05 and abs(W_MIN - 197) < 0.5 and abs(4500 / W_TYP - 363) < 1

ALT = ("A graph of the output, from 0 to 5 volts, against the difference of the inputs, from minus 150 to plus 150 "
       "microvolts. Two lines run flat along the bottom at the left and flat along the top at the right. Between, "
       "each climbs through 2.5 volts at zero. The steep line, marked 398 000, climbs the whole way within 12 "
       "microvolts, so it looks like a vertical step. The less steep line, marked 25 100, needs 0.20 millivolts, from "
       "about minus 100 to plus 100 microvolts.")


@figure("e2-05-open-loop", size=(4.6, 2.3), alt=ALT)
def open_loop(c):
    f = ph.Frame(c, (-150, 150), (0, 5), box=(0, 0, 3.4, 1.9))
    f.axes(r"v_+ - v_-\;(\mu\mathrm{V})", r"v_\mathrm{out}", "", "V", xticks=[-150, -100, -50, 0, 50, 100, 150],
           yticks=[0, 2.5, 5], yticklabels=["0", "2.5", "5"])
    xs = [-150 + 300 * k / 3000 for k in range(3001)]
    f.curve((xs, [clip(V_REF + A_MIN * x * 1e-6) for x in xs]), color="ink", width=style.VECTOR)
    f.curve((xs, [clip(V_REF + A_TYP * x * 1e-6) for x in xs]))
    c.label(f(8, 4.0), r"398\,000", pos="right", color="accent", size="footnotesize", halo=True)
    c.label(f(70, 3.4), r"25\,100", pos="right", size="footnotesize", halo=True)
    # the widths of the two windows
    c.path([f(-W_MIN / 2, 0.7), f(W_MIN / 2, 0.7)], color="muted", width=style.CTRL, arrow="<->")
    c.label(f(-55, 0.7), r"0.20\ \mathrm{mV}", pos="below", size="footnotesize", halo=True)
    c.label(f(-4, 4.6), r"12\ \mu\mathrm{V}", pos="left", size="footnotesize", color="accent", halo=True)
