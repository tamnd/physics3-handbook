"""E2, Chapter 6, fig:fbk-lab-record. The simulated record of lab:fbk-555 (_e2_06): an ideal 555 with a switch of
V_d = 0.15 V on 9.30 V, R_A = 0.996 kohm, R_B = 6.79 kohm. (a) What the sound card records on the divider with the
electrolytic of 1.118 uF (t_H = 6033.7 us, t_L = 5452.4 us, 87.06 Hz): a square wave of 0.661 V and 0.009 V through
the coupling of 20 ms, at 48 000 samples a second, over 35 ms. (b) The frequency of the table over eq:fbk-555 for the
capacitor found in steps 3 and 5 of the analysis (10.3 nF, 98.4 nF, 1.118 uF), against that capacitor: the ideal line
at 1, the dashed line with the switch at 0.983, and the three points on it.
"""

import math

from _e2_02 import log_ticks
from _e2_06 import F_CARD, RA_LAB, RB_LAB, T_REC, V_D, VCC_LAB, astable, c_found, card_trace, f_ideal

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TRACE = card_trace(*T_REC[2], 35e-3)
CS = c_found()
RATIOS = [F_CARD[i] / f_ideal(CS[i]) for i in range(3)]
_th, _tl = astable(RA_LAB, RB_LAB, 1e-6, VCC_LAB, V_D)
K_SW = 1 / ((_th + _tl) * f_ideal(1e-6))     # the dashed line: the switch slows every frequency by this factor
assert abs(K_SW - 0.983) < 0.0005 and all(abs(r - K_SW) < 0.0003 for r in RATIOS)
assert abs(max(y for _, y in TRACE) - min(y for _, y in TRACE) - 0.745) < 0.01

ALT = ("Two graphs. The first shows the samples of the sound card against time from 0 to 35 milliseconds, between "
       "minus 0.4 and plus 0.4 volts. It is a square wave of three periods whose edges are sharp and vertical, about "
       "6.0 milliseconds high and 5.5 milliseconds low, but whose flat parts slope towards zero: each high part falls "
       "from about 0.36 to 0.26 volts, and each low part rises from about minus 0.39 to minus 0.30 volts. The second "
       "graph shows the frequency divided by the ideal prediction against the capacitor, on a logarithmic scale from "
       "10 to 1000 nanofarads. A solid line at 1 is the ideal chip. A dashed line at 0.983 adds the switch, and the "
       "three measured points sit on the dashed line.")


@figure("e2-06-lab-record", size=(FULL, 2.1), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def lab_record(a, b):
    f = ph.Frame(a, (0, 35), (-0.45, 0.45), box=(0, 0, 2.3, 1.5))
    f.axes("t", r"v_\mathrm{card}", "ms", "V", xticks=[0, 10, 20, 30], yticks=[-0.4, 0, 0.4],
           yticklabels=["-0.4", "0", "0.4"], grid=False, xat=-0.45)
    a.path([f(0, 0), f(35, 0)], color="light", width=style.GRID)
    a.path([f(t, y) for t, y in TRACE], color="accent", width=style.CTRL)
    a.caption = "the sound card, 1 µF"
    g = ph.Frame(b, (1, 3.1), (0.97, 1.01), box=(0, 0, 2.0, 1.5))
    g.axes("", r"f/f_\mathrm{ideal}", "", "", xticks=[], yticks=[0.97, 0.98, 0.99, 1.0, 1.01],
           yticklabels=["0.97", "0.98", "0.99", "1.00", "1.01"], grid=False)
    log_ticks(b, g, 1, 3, 0.97, {1: "10", 2: "100", 3: "1000"})
    b.label(g(3.1, 0.97) + (0.25, 0), r"C\ (\mathrm{nF})", pos="right", size="footnotesize", gap=2)
    b.path([g(1, 1.0), g(3.1, 1.0)], color="ink", width=style.CURVE)
    b.path([g(1, K_SW), g(3.1, K_SW)], color="ink", width=style.CTRL, dash="dashed")
    for cap, r in zip(CS, RATIOS):
        g.point(math.log10(cap * 1e9), r, r=2.2, color="accent")
    b.label(g(1.5, 1.0), r"V_\mathrm{d} = 0", pos="above", size="footnotesize", gap=3)
    b.label(g(1.5, K_SW), rf"V_\mathrm{{d}} = {V_D:.2f}\ \mathrm{{V}}", pos="below", size="footnotesize", gap=3)
    b.caption = "all three capacitors"
