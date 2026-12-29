"""E2, Chapter 6, fig:fbk-relaxation. (a) A relaxation oscillator: the Schmitt trigger of fig:fbk-schmitt with
R_1 = R_2 = 100 kohm (beta_f = 1/2), and R = 10 kohm from the output to C = 100 nF at the inverting input. (b) Its
steady cycle (_e2_06.relaxation, ex:fbk-relaxation): the capacitor runs between 3.7375 V and 1.2625 V; each half lasts
RC ln 3 = 1.10 ms, and the frequency is 455 Hz. The output swings from 0.025 V to 4.975 V.
"""

import math

from _e2_01 import ground, terminal
from _e2_05 import opamp
from _e2_06 import relaxation, thresholds

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, C = 10e3, 100e-9
PTS, T_H, T_L = relaxation(R, C, 0.5, 4.4e-3, n=880)
T_P, T_M = thresholds(0.5)
assert abs(T_H - R * C * math.log(3)) < 1e-12 and abs(T_L - T_H) < 1e-12 and abs(1 / (T_H + T_L) - 455) < 0.5

ALT = ("Two drawings. The first is a circuit. An op-amp has its plus input fed from a point between a resistor R 1 to "
       "a terminal marked V ref and a resistor R 2 to the output. Its minus input is joined to a capacitor C that goes "
       "down to the ground, and from there a resistor R runs over the top of the op-amp back to the output, v out. "
       "The second drawing is a graph of voltage against time from 0 to 4.4 milliseconds. The output, in ink, is a "
       "square wave between 0 and 5 volts, high and low for 1.10 milliseconds each. The capacitor voltage, in colour, "
       "rises along a curve that bends over from 1.26 to 3.74 volts while the output is high, and falls along a "
       "mirror curve back to 1.26 volts while it is low. Dashed lines mark the two thresholds.")


@figure("e2-06-relaxation", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def relax(a, b):
    p = opamp(a, (1.4, 1.0), minus_top=True)
    ym, yp = p["-"][1], p["+"][1]
    xo, yt = 2.6, 1.85
    ph.wire(a, [p["out"], (2.9, 1.0)])
    terminal(a, (2.9, 1.0), r"v_\mathrm{out}", pos="right")
    ph.junction(a, (xo, 1.0))
    # R over the top to the capacitor at the inverting input
    xc = 0.85
    ph.wire(a, [p["-"], (xc, ym), (xc, yt), (1.4, yt)])
    ph.resistor(a, (1.4, yt), (2.2, yt), "R", size=0.5, side=1)
    ph.wire(a, [(2.2, yt), (xo, yt), (xo, 1.0)])
    ph.junction(a, (xc, ym))
    xg = 0.45
    ph.wire(a, [(xc, ym), (xg, ym)])
    ph.capacitor(a, (xg, ym), (xg, 0.6), "C", side=-1, size=0.12, plate=0.16)
    ground(a, (xg, 0.6))
    a.label((xc, ym), r"v_C", pos="above left", size="footnotesize", color="accent", gap=2)
    # the divider of R_1 and R_2 at the non-inverting input
    xn, yn = 1.05, 0.35
    ph.wire(a, [p["+"], (xn, yp), (xn, yn)])
    ph.junction(a, (xn, yn))
    ph.resistor(a, (xn, yn), (xn, -0.35), r"R_1", size=0.4, side=-1)
    terminal(a, (xn, -0.35), r"V_\mathrm{ref}", pos="below")
    ph.wire(a, [(xn, yn), (1.5, yn)])
    ph.resistor(a, (1.5, yn), (2.25, yn), r"R_2", size=0.5, side=-1)
    ph.wire(a, [(2.25, yn), (xo, yn), (xo, 1.0)])
    a.caption = "the oscillator"
    f = ph.Frame(b, (0, 4.4), (0, 5), box=(0, 0, 2.4, 1.6))
    f.axes("t", "v", "ms", "V", xticks=[0, 1, 2, 3, 4], yticks=[0, T_M, T_P, 5],
           yticklabels=["0", "1.26", "3.74", "5"], grid=False)
    for v in (T_M, T_P):
        b.path([f(0, v), f(4.4, v)], color="muted", dash="dashed", width=style.CTRL)
    out = []
    for i, (t, vc, vo) in enumerate(PTS):
        if i and vo != PTS[i - 1][2]:
            out.append(f(t, PTS[i - 1][2]))
        out.append(f(t, vo))
    b.path(out, color="ink", width=style.CTRL)
    b.path([f(t, vc) for t, vc, _ in PTS], color="accent", width=style.CURVE)
    th = T_H * 1e3
    ph.dimension(b, f(th, 5.35), f(2 * th, 5.35), rf"{th:.2f}\ \mathrm{{ms}}")
    b.label(f(0.3, 3.1), r"v_C", pos="center", size="footnotesize", color="accent")
    b.label(f(2.75, 5.0), r"v_\mathrm{out}", pos="above", size="footnotesize", gap=2)
    b.caption = "the waveforms"
