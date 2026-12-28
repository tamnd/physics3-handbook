"""E2, Chapter 5, fig:opa-tia-compare. The output against the light for a BPW34 [vishay2011bpw34], 75 uA for each klx
of the standard illuminant A, on log scales.

A resistor of 1 Mohm by itself across the diode: the junction takes most of the current, and the voltage solves
I = V / R + I_S (exp(V / V_T) - 1), 0.24 V at 1 uA (13 lx) and only 0.36 V at 75 uA (1 klx). The transimpedance
amplifier gives V = I R_f, a line of slope 1, until the MCP6002 stops at 4.975 V [microchip2020mcp6002]: at 66 lx with
1 Mohm; with 62 kohm the line reaches 1 klx at 4.65 V. The dotted line is one step of the converter of the board,
5 V / 1024 = 4.9 mV.
"""

import math

from _e2_05 import LUX_PER_A, V_HI, bare_v, clip

from phb.figlib import figure, style
from phb.figlib import physics as ph

A_PER_LX = 1 / LUX_PER_A                     # 75 nA for each lux
STEP = 5.0 / 1024
assert abs(A_PER_LX - 75e-9) < 1e-15 and abs(1e-6 / A_PER_LX - 13.3) < 0.05
assert abs(bare_v(1e-6, 1e6) - 0.244) < 0.002 and abs(bare_v(1e3 * A_PER_LX, 1e6) - 0.362) < 0.002
assert abs(V_HI / (1e6 * A_PER_LX) - 66.3) < 0.1 and abs(1e3 * A_PER_LX * 62e3 - 4.65) < 1e-9
assert abs(STEP - 4.88e-3) < 0.01e-3

ALT = ("A graph of the output voltage, from 1 millivolt to 10 volts on a log scale, against the illuminance, from 0.1 "
       "lux to 10 kilolux on a log scale. A dashed curve, the resistor of 1 megaohm by itself, rises at first and then "
       "bends over: it gives 0.24 volts at 13 lux and only 0.36 volts at 1 kilolux. A solid line, the transimpedance "
       "amplifier with 1 megaohm, rises straight with slope 1 until it stops at 5 volts at 66 lux. A second solid "
       "line, with 62 kilohms, runs parallel to it, lower, and stops near 1 kilolux. A dotted line across the bottom "
       "marks 4.9 millivolts, one step of the converter.")


@figure("e2-05-tia-compare", size=(4.25, 2.6), alt=ALT)
def tia_compare(c):
    f = ph.Frame(c, (-1, 4), (-3, 1), box=(0, 0, 3.2, 2.1))
    names = {-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: r"10\,000"}
    f.axes(r"E_\mathrm{v}", "V", "lx", "V", xticks=list(range(-1, 5)), xticklabels=[names[k] for k in range(-1, 5)],
           yticks=[-3, -2, -1, 0, 1], yticklabels=["0.001", "0.01", "0.1", "1", "10"])
    lgs = [-1 + 5 * k / 500 for k in range(501)]
    for r, color, width in ((1e6, "accent", style.CURVE), (62e3, "ink", style.VECTOR)):
        pts = [(lg, math.log10(clip(10 ** lg * A_PER_LX * r))) for lg in lgs]
        pts = [q for q in pts if q[1] >= -3]
        f.curve(([q[0] for q in pts], [q[1] for q in pts]), color=color, width=width)
    f.curve(lambda lg: math.log10(bare_v(10 ** lg * A_PER_LX, 1e6)), -1, 4, n=200, color="ink", width=style.VECTOR,
            dash="dashed")
    c.path([f(-1, math.log10(STEP)), f(4, math.log10(STEP))], color="muted", width=style.CTRL, dash="dotted")
    c.label(f(3.0, math.log10(STEP)), r"4.9\ \mathrm{mV}", pos="above", size="footnotesize", gap=2, halo=True)
    c.label(f(0.3, math.log10(2e-1)), r"1\ \mathrm{M}\Omega", pos="above left", size="footnotesize",
            color="accent", halo=True)
    c.label(f(2.6, math.log10(1.86)), r"62\ \mathrm{k}\Omega", pos="below right", size="footnotesize", halo=True)
    c.text(f(3.0, math.log10(0.37)), "resistor by itself", pos="below", size="footnotesize", halo=True)
    f.point(math.log10(1e-6 / A_PER_LX), math.log10(bare_v(1e-6, 1e6)), r=1.6, color="ink")
    f.point(math.log10(V_HI / (1e6 * A_PER_LX)), math.log10(V_HI), r=1.6)
