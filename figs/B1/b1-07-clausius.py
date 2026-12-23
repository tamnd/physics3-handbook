"""B1, Chapter 7, fig:bol-clausius, Section 3 (the Clausius-Clapeyron equation). The natural logarithm of the
saturation vapour pressure of water in kPa against 1/T, from every tenth row of data/B1/water-properties (dots), and
the line of eq:bol-cc from the boiling point 99.97 °C at 101.325 kPa with L_v = 2256 kJ/kg (_b1_07). The asserts
check that the line stays within 2 percent of the data from 80 °C to 120 °C, that it gives 2.84 kPa at 20 °C, 21
percent too high, and the two slopes at 100 °C, 3.56 and 3.62 kPa/K."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import LV0, M_W, P0, R, SAT, TB0, cc_pressure, saturation

assert max(abs(cc_pressure(80 + 0.5 * k) / saturation(80 + 0.5 * k) - 1) for k in range(81)) < 0.02
assert round(cc_pressure(20), 2) == 2.84 and round(100 * (cc_pressure(20) / saturation(20) - 1)) == 21
assert round(LV0 * 1e3 * M_W * P0 / (R * (TB0 + 273.15) ** 2), 2) == 3.56
assert round(saturation(100.5) - saturation(99.5), 2) == 3.62
DOTS = [(1e3 / (r["T_C"] + 273.15), math.log(r["p_kPa"])) for r in SAT[::10]]
assert len(DOTS) == 25


def x(t_c):
    return 1e3 / (t_c + 273.15)


ALT = ("A graph of the natural logarithm of the saturation vapour pressure, from -1 to 7, against 1/T in units of "
       "10^-3 per kelvin, from 2.3 to 3.7. Twenty-five dots fall from about 6.15 at the left, 150 °C, to about -0.49 "
       "at the right, 0 °C, along a line that bends a little. A straight line passes through the dots near 100 °C "
       "and lies a little above them at the right. Labels mark 0 °C, 20 °C, 100 °C and 150 °C.")


@figure("b1-07-clausius", size=(4.4, 2.6), aspect="auto", alt=ALT)
def clausius(c):
    ph.plot_frame(c, 2.3, 3.7, -1, 7, x="1/T", xunit=r"10^{-3}\,K^{-1}", y=r"\ln(p_\mathrm{s}/\mathrm{kPa})",
                  xticks=[2.4, 2.6, 2.8, 3.0, 3.2, 3.4, 3.6], yticks=[-1, 0, 1, 2, 3, 4, 5, 6, 7])
    c.segment((x(150), math.log(cc_pressure(150))), (x(0.01), math.log(cc_pressure(0.01))), color="muted",
              width=1.0, dash="dashed")
    for p in DOTS:
        c.point(p, color="accent", r=1.6)
    for t, side in ((0.01, "left"), (20, "above right"), (100, "above right"), (149.58, "above right")):
        c.text((x(t), math.log(saturation(t))), f"{round(t)} °C", pos=side)
