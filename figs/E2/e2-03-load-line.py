"""E2, Chapter 3, fig:dio-load-line. A 1N4148 on 5.0 V through 1.0 kohm: the load line and the operating point.

The load line V_D = 5.0 V - I_D x 1.0 kohm runs from 5.0 mA on the current axis to 5.0 V on the voltage axis. It meets
the curve of the diode (the model of _e2_03) at 0.687 V and 4.31 mA. The ideal diode is the vertical line V_D = 0,
which meets the load line at 5.0 mA; the fixed drop is the vertical line at 0.7 V, which meets it at 4.30 mA.
"""

from _e2_03 import i_of_v, operating_point, v_of_i

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

VS, R = 5.0, 1.0                              # V, kohm
VQ, IQ = operating_point(VS, R * 1e3)
IQ *= 1e3                                     # mA
assert abs(VQ - 0.687) < 0.001 and abs(IQ - 4.31) < 0.01

ALT = ("A graph of the diode current, from 0 to 6 milliamperes, against the diode voltage, from 0 to 5 volts. The "
       "curve of the diode lies on the voltage axis and then rises almost straight up near 0.7 volts. A straight "
       "load line falls from 5.0 milliamperes on the current axis to 5.0 volts on the voltage axis. It crosses the "
       "curve at the operating point, 0.69 volts and 4.31 milliamperes. A dashed vertical line at 0.7 volts is the "
       "fixed drop; the current axis itself, at zero volts, is the ideal diode, which meets the load line at 5.0 "
       "milliamperes.")


@figure("e2-03-load-line", size=(WIDE, 2.2), alt=ALT)
def load_line(c):
    f = ph.Frame(c, (0, 5.0), (0, 6.0), box=(0, 0, 3.4, 1.8))
    f.axes(r"V_\mathrm{D}", r"I_\mathrm{D}", "V", "mA", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 1, 2, 3, 4, 5, 6])
    f.curve(lambda v: 1e3 * i_of_v(v), 0, v_of_i(6.0e-3), n=400)
    c.text(f(v_of_i(6.0e-3), 6.0), "diode", pos="right", size="footnotesize", color="accent")
    f.curve(lambda v: (VS - v) / R, 0, VS, color="ink", width=style.VECTOR)
    c.text(f(2.6, (VS - 2.6) / R), "load line", pos="above right", size="footnotesize")
    c.path([f(0.7, 0), f(0.7, 6.0)], color="ink", width=style.CTRL, dash="dashed")
    c.label(f(0.7, 6.0), r"0.7\ \mathrm{V}", pos="above right", size="footnotesize")
    f.point(0, VS, r=1.6, color="ink")
    c.label(f(0, VS), r"5.0\ \mathrm{mA}", pos="above right", size="footnotesize")
    c.path([f(VQ, 0), f(VQ, IQ)], color="muted", width=style.CONSTR, dash="dotted")
    f.point(VQ, IQ)
    c.label(f(VQ, IQ), r"(0.69\ \mathrm{V},\ 4.31\ \mathrm{mA})", pos="above right", size="footnotesize")
