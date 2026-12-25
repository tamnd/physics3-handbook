"""E2, Chapter 1, fig:ckt-load-line. A lamp on a source through 10 ohm: load lines and operating points.

The lamp of Example ex:ckt-lamp is rated 6.0 V and 0.30 A; its model is I = 0.30 A (V/6.0 V)^0.6, drawn as V against
I (solid). The load line V = V_s - I R with R = 10 ohm runs from V_s on the voltage axis to V_s/R on the current
axis: for V_s = 9.0 V it meets the lamp at the rated point (0.30 A, 6.0 V); for V_s = 7.5 V at (0.264 A, 4.86 V).
The dashed line through the origin is a fixed resistor of 20 ohm, the lamp at its rated point, which would take
0.25 A at 7.5 V.
"""

from _e2_01 import lamp_voltage, operating_point

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

R = 10.0
V9, I9 = operating_point(9.0, R)
V75, I75 = operating_point(7.5, R)
assert abs(V9 - 6.0) < 1e-9 and abs(I9 - 0.30) < 1e-9
assert abs(V75 - 4.86) < 0.005 and abs(I75 - 0.264) < 0.0005 and abs(7.5 / (20 + R) - 0.25) < 1e-12

ALT = ("A graph of voltage V up against current I across, from 0 to 1 ampere. A solid curve, the model of the "
       "lamp, rises steeply and bends: it passes 6.0 volts at 0.30 amperes. Two straight load lines fall from 9.0 "
       "volts and from 7.5 volts on the voltage axis to 0.90 and 0.75 amperes on the current axis. They cross the "
       "lamp curve at 0.30 amperes and 6.0 volts, and at 0.264 amperes and 4.86 volts, the operating points. A "
       "dashed line through the origin is a fixed resistor of 20 ohms.")


@figure("e2-01-load-line", size=(WIDE, 2.4), alt=ALT)
def load_line(c):
    f = ph.Frame(c, (0, 1.0), (0, 10), box=(0, 0, 3.4, 2.1))
    f.axes("I", "V", "A", "V", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 2, 4, 6, 8, 10])
    f.curve(lamp_voltage, 0, 0.375, label="", color="accent")
    c.text(f(0.355, 8.6), "lamp", pos="left", size="footnotesize", color="accent")
    f.curve(lambda i: 20 * i, 0, 0.45, color="ink", width=style.CTRL, dash="dashed")
    c.label(f(0.45, 9.0), r"20\ \Omega", pos="right", size="footnotesize")
    for vs in (9.0, 7.5):
        f.curve(lambda i, vs=vs: vs - R * i, 0, vs / R, color="ink", width=style.VECTOR)
    c.label(f(0.62, 2.8), r"V_\mathrm{s} = 9.0\ \mathrm{V}", pos="above right", size="footnotesize")
    c.label(f(0.5, 2.5), r"7.5\ \mathrm{V}", pos="below left", size="footnotesize")
    for v, i in ((V9, I9), (V75, I75)):
        c.path([f(i, 0), f(i, v)], color="muted", width=style.CONSTR, dash="dotted")
        f.point(i, v)
    c.label(f(I9, V9), r"(0.30\ \mathrm{A},\ 6.0\ \mathrm{V})", pos="right", size="footnotesize")
    c.label(f(I75 + 0.01, 0.6), r"(0.264\ \mathrm{A},\ 4.86\ \mathrm{V})", pos="right", size="footnotesize")
