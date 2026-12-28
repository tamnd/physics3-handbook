"""E2, Chapter 3, fig:dio-log-curve. The forward curve of the 1N4148 at 25 degC on a log scale of the current.

The points are those of the data sheet [vishay2024diode] (see _e2_03.SHEET). The solid line is the model of _e2_03:
the law of Shockley with n = 2.0 and I_S = 6.8 nA, with a series resistance of 0.2 ohm that bends it at the top. Its
straight part rises by n V_T ln 10 = 118 mV for each factor of ten in the current, drawn as a step from 1 to 10 mA.
The dashed line, through the point at 1 mA, has the slope of an ideal diode, n = 1: 59 mV for each factor of ten.
"""

import math

from _e2_03 import N_ID, SHEET, V_T, v_of_i

from phb.figlib import figure, style
from phb.figlib import physics as ph

DEC = N_ID * V_T * math.log(10)
DEC1 = V_T * math.log(10)
assert abs(DEC - 0.1183) < 0.0005 and abs(DEC1 - 0.0592) < 0.0005
NAMES = {-6: r"1\ \mu\mathrm{A}", -5: r"10\ \mu\mathrm{A}", -4: r"0.1\ \mathrm{mA}", -3: r"1\ \mathrm{mA}",
         -2: r"10\ \mathrm{mA}", -1: r"100\ \mathrm{mA}"}

ALT = ("A graph of the forward voltage of a small diode, from 0.2 to 1.0 volt, across, against its current on a "
       "logarithmic scale from 1 microampere to 100 milliamperes, up. Four points from the data sheet lie on a "
       "solid line that is straight over most of the range and bends a little at the top. A step drawn on it "
       "marks a rise of 118 millivolts for a factor of ten in current. A dashed line through the point at 1 "
       "milliampere rises twice as steeply in current, 59 millivolts for each factor of ten: the ideal diode.")


@figure("e2-03-log-curve", size=(4.8, 2.4), alt=ALT)
def log_curve(c):
    f = ph.Frame(c, (0.2, 1.0), (-6, -1), box=(0, 0, 3.6, 2.0))
    f.axes(r"V_\mathrm{D}", r"I_\mathrm{D}", "V", "", xticks=[0.2, 0.4, 0.6, 0.8, 1.0],
           xticklabels=["0.2", "0.4", "0.6", "0.8", "1.0"], yticks=list(range(-6, 0)),
           yticklabels=[NAMES[k] for k in range(-6, 0)])
    for k in range(-6, -1):
        for m in range(2, 10):
            c.tick(f(0.2, k + math.log10(m)), (1, 0), length=1.6)
    lgs = [-6 + 5.05 * k / 300 for k in range(301)]
    f.curve(([v_of_i(10 ** lg) for lg in lgs], lgs))
    for i, v in SHEET:
        f.point(v, math.log10(i * 1e-3), r=1.8, color="ink")
    v1 = v_of_i(1e-3)
    f.curve(lambda v: -3 + (v - v1) / DEC1, v1 - 3 * DEC1, v1 + 2 * DEC1, color="ink", width=style.VECTOR,
            dash="dashed")
    # half way between the grid lines of 10 mA and 100 mA, left of the dashed line, clear of the 0.6 V line
    c.label(f(v1 + 1.5 * DEC1 - 0.004, -1.5), r"n = 1", pos="left", size="footnotesize")
    # the step of one decade on the straight part, from 1 mA to 10 mA
    va, vb = v_of_i(1e-3), v_of_i(1e-3) + DEC
    c.path([f(va, -3), f(vb, -3), f(vb, -2)], color="muted", width=style.CTRL)
    c.label(f((va + vb) / 2, -3), r"118\ \mathrm{mV}", pos="below", size="footnotesize")
    c.label(f(0.43, -4.3), r"n = 2.0", pos="left", size="footnotesize", color="accent")
