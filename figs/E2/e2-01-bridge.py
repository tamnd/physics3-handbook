"""E2, Chapter 1, fig:ckt-bridge. A Wheatstone bridge and its output against the change of one arm.

(a) Two dividers across the source V_s: R_1 above R_2 with the output a between them, and R_3 above R_4 with the
output b. The meter reads V_b - V_a (eq:ckt-bridge). (b) For V_s = 9.0 V and R_1 = R_2 = R_3 = 1.000 kohm, with
R_4 = 1.000 kohm (1 + delta): V_out = V_s delta/(2(2 + delta)) (solid), against the straight line V_s delta/4 (dashed),
for delta from -10 % to +10 %. At delta = 1 % the output is 22.4 mV, as in Example ex:ckt-bridge.
"""

from _e2_01 import ground

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VS = 9.0


def v_out(pct: float) -> float:
    """The output (mV) for a change of R_4 of pct percent."""
    d = pct / 100
    return 1000 * VS * ((1 + d) / (2 + d) - 0.5)


assert abs(v_out(1.0) - 22.39) < 0.01 and abs(v_out(10.0) - 214.3) < 0.1 and abs(VS * 0.1 / 4 * 1000 - 225) < 1e-9

ALT = ("Two panels. The first is a bridge circuit: a source V s on the left feeds two dividers side by side, R 1 "
       "above R 2 with the output a between them, and R 3 above R 4 with the output b between them. A voltmeter "
       "joins a to b. The second is a graph of the output in millivolts against the change of R 4 in percent, from "
       "minus 10 to plus 10. A solid curve through the origin bends slightly below a dashed straight line, V s "
       "delta over 4; at plus 10 percent the curve is at 214 millivolts and the line at 225. A point marks 22.4 "
       "millivolts at 1 percent.")


@figure("e2-01-bridge", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.3), alt=ALT)
def bridge(a, b):
    # (a) the bridge
    ph.wire(a, [(0, 0), (0, 0.6)])
    ph.battery(a, (0, 0.6), (0, 1.4), r"V_\mathrm{s}", size=0.12, plate=0.22, side=1)
    ph.wire(a, [(0, 1.4), (0, 2.0), (1.8, 2.0)])
    ph.wire(a, [(0, 0), (1.8, 0)])
    for x, top, bot, name, side in ((0.8, "R_1", "R_2", "a", -1), (1.8, "R_3", "R_4", "b", 1)):
        ph.resistor(a, (x, 2.0), (x, 1.0), top, size=0.6, side=side)
        ph.resistor(a, (x, 1.0), (x, 0.0), bot, size=0.6, side=side)
        ph.junction(a, (x, 1.0), name, pos="below right" if side == 1 else "below left")
    ph.junction(a, (0.8, 2.0))
    ph.junction(a, (0.8, 0.0))
    ph.meter(a, (0.8, 1.0), (1.8, 1.0), "V", side=1)
    ground(a, (0.8, 0.0))
    a.caption = "the bridge"
    # (b) the output
    f = ph.Frame(b, (-10, 10), (-250, 250), box=(0, 0, 2.8, 2.0))
    f.axes(r"\delta", r"V_\mathrm{out}", r"\%", "mV", xticks=[-10, -5, 0, 5, 10], yticks=[-200, -100, 0, 100, 200],
           yat=-10)
    f.curve(lambda p: VS * p / 400 * 1000, -10, 10, color="ink", width=style.CTRL, dash="dashed")
    f.curve(v_out, -10, 10)
    f.point(1.0, v_out(1.0))
    b.label(f(1.0, v_out(1.0)), r"22.4\ \mathrm{mV}", pos="below right", size="footnotesize")
    b.label(f(5.5, VS * 5.5 / 400 * 1000), r"V_\mathrm{s}\delta/4", pos="above left", size="footnotesize")
    b.caption = "the output"
