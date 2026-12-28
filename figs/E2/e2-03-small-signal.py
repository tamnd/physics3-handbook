"""E2, Chapter 3, fig:dio-small-signal. The curve of the 1N4148 near 1 mA and its tangent at the operating point.

The operating point of 5.0 V through 4.3 kohm: 0.613 V and 1.020 mA (see _e2_03.operating_point). The tangent there
has the slope 1/r_d with r_d = n V_T / I_D = 50 ohm. Over +-5 mV the curve and its tangent part by less than 0.1 of
a tick; at +-25 mV they part clearly.
"""

from _e2_03 import N_ID, V_T, i_of_v, operating_point

from phb.figlib import figure, style
from phb.figlib import physics as ph

VQ, IQ = operating_point(5.0, 4300.0)
RD = N_ID * V_T / IQ
assert abs(VQ - 0.613) < 0.001 and abs(IQ - 1.020e-3) < 0.005e-3 and abs(RD - 50.4) < 0.5
# the tangent is good to 5 percent of the current over 5 mV
assert abs(i_of_v(VQ + 5e-3) - (IQ + 5e-3 / RD)) < 0.05 * 5e-3 / RD * 2

ALT = ("A graph of the diode current, from 0 to 2 milliamperes, against its voltage, from 0.55 to 0.66 volts, on "
       "linear scales. The curve of the diode rises and bends upward. A straight tangent touches it at the operating "
       "point, 0.613 volts and 1.02 milliamperes, with the slope 1 over r d, where r d is 50 ohms. Near the point "
       "the curve and the tangent cannot be told apart; farther away the curve bends above the tangent.")


@figure("e2-03-small-signal", size=(4.8, 2.3), alt=ALT)
def small_signal(c):
    f = ph.Frame(c, (0.55, 0.66), (0, 2.0), box=(0, 0, 3.6, 1.9))
    f.axes(r"V_\mathrm{D}", r"I_\mathrm{D}", "V", "mA", xticks=[0.56, 0.58, 0.60, 0.62, 0.64, 0.66],
           xticklabels=["0.56", "0.58", "0.60", "0.62", "0.64", "0.66"], yticks=[0, 0.5, 1.0, 1.5, 2.0])
    f.curve(lambda v: 1e3 * i_of_v(v), 0.55, 0.648, n=300)
    lo, hi = VQ - IQ * RD, 0.66
    f.curve(lambda v: 1e3 * (IQ + (v - VQ) / RD), max(lo, 0.55), hi, color="ink", width=style.VECTOR)
    c.path([f(VQ, 0), f(VQ, 1e3 * IQ)], color="muted", width=style.CONSTR, dash="dotted")
    f.point(VQ, 1e3 * IQ)
    c.label(f(VQ, 1e3 * IQ), r"(0.613\ \mathrm{V},\ 1.02\ \mathrm{mA})", pos="above left", size="footnotesize")
    c.label(f(0.645, 1e3 * (IQ + 0.032 / RD)), r"\text{slope } 1/r_\mathrm{d}", pos="below right",
            size="footnotesize")
    c.text(f(0.636, 1.8), "curve", pos="left", size="footnotesize", color="accent")
