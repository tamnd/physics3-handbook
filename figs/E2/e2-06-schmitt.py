"""E2, Chapter 6, fig:fbk-schmitt. (a) The Schmitt trigger: the input at the inverting input of one half of an
MCP6002 on 5.0 V; R_1 = 10 kohm to V_ref = 2.5 V and R_2 = 100 kohm to the output feed beta_f = 1/11 back to the
non-inverting input. (b) The output against the input, der:fbk-schmitt: it falls at V_T+ = 2.725 V on the way up and
rises at V_T- = 2.275 V on the way down, the swing being 0.025 V to 4.975 V.
"""

from _e2_01 import terminal
from _e2_05 import opamp
from _e2_06 import BETA_S, V_OH5, V_OL5, thresholds

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T_P, T_M = thresholds(BETA_S)
assert abs(T_P - 2.725) < 1e-9 and abs(T_M - 2.275) < 1e-9 and abs(T_P - T_M - 0.45) < 1e-9

ALT = ("Two drawings. The first is a circuit. The input comes in from the left to the minus input of an op-amp. From "
       "the plus input a wire goes down to a point. From that point a resistor R 1 goes down to a terminal marked V "
       "ref, and a resistor R 2 goes to the right and up to the output, which leaves on the right as v out. The second "
       "drawing is a graph of v out against v in from 2.0 to 3.0 volts. The output is high, near 5 volts, from the "
       "left up to V T plus at 2.725 volts, where an arrow takes it down to near 0. It is low from the right down to V "
       "T minus at 2.275 volts, where an arrow takes it up. Arrows on the upper line point right and on the lower line "
       "left, so the path is a loop that runs anticlockwise.")


@figure("e2-06-schmitt", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def schmitt(a, b):
    p = opamp(a, (1.3, 1.2), minus_top=True)
    ym = p["-"][1]
    terminal(a, (0.1, ym), r"v_\mathrm{in}", pos="left")
    ph.wire(a, [(0.1, ym), p["-"]])
    xo = 2.5
    ph.wire(a, [p["out"], (2.8, 1.2)])
    terminal(a, (2.8, 1.2), r"v_\mathrm{out}", pos="right")
    ph.junction(a, (xo, 1.2))
    xn, yn = 0.9, 0.45
    ph.wire(a, [p["+"], (xn, p["+"][1]), (xn, yn)])
    ph.junction(a, (xn, yn))
    ph.resistor(a, (xn, yn), (xn, -0.3), r"R_1", size=0.4, side=-1)
    terminal(a, (xn, -0.3), r"V_\mathrm{ref}", pos="below")
    ph.wire(a, [(xn, yn), (1.4, yn)])
    ph.resistor(a, (1.4, yn), (2.2, yn), r"R_2", size=0.5, side=-1)
    ph.wire(a, [(2.2, yn), (xo, yn), (xo, 1.2)])
    a.label((xn - 0.05, 0.62), r"v_+", pos="left", size="footnotesize", color="accent")
    a.caption = "the circuit"
    f = ph.Frame(b, (2.0, 3.0), (0, 5), box=(0, 0, 2.0, 1.6))
    f.axes(r"v_\mathrm{in}", r"v_\mathrm{out}", "V", "V", xticks=[2.0, T_M, 2.5, T_P, 3.0],
           xticklabels=["2.0", "", "2.5", "", "3.0"], yticks=[0, 5], yticklabels=["0", "5"], grid=False)
    for v, name in ((T_M, r"V_\mathrm{T-}"), (T_P, r"V_\mathrm{T+}")):
        b.path([f(v, 0), f(v, 5)], color="light", width=style.GRID)
        b.label(f(v, 5), name, pos="above", size="footnotesize", gap=3)
    w = style.CURVE
    b.path([f(2.0, V_OH5), f(T_P, V_OH5)], color="accent", width=w)
    b.path([f(T_M, V_OL5), f(3.0, V_OL5)], color="accent", width=w)
    b.arrow(f(T_P, V_OH5), f(T_P, V_OL5 + 0.05), color="accent")
    b.arrow(f(T_M, V_OL5), f(T_M, V_OH5 - 0.05), color="accent")
    b.arrow(f(2.05, V_OH5), f(2.2, V_OH5), color="accent")
    b.arrow(f(2.95, V_OL5), f(2.8, V_OL5), color="accent")
    b.caption = "the loop"
