"""B1, Chapter 7, fig:bol-heating-curve, Section 2 (the heating curve of a kettle). The temperature of 1.00 kg of
water from 20 °C in a kettle of 2.0 kW, if all the power goes into the water (ex:bol-boil-away): it warms along a
straight line with c = 4184 J/(kg K) for 167 s, then stays at 100 °C while L_v = 2256 kJ/kg boils it away in
1128 s. The dashed line goes on at the rate of the warming. The asserts check the times and energies of the example."""

from phb.figlib import figure
from phb.figlib import physics as ph

M, C, LV, P, T0, TB = 1.00, 4184.0, 2256e3, 2000.0, 20.0, 100.0
Q1, Q2 = M * C * (TB - T0), M * LV
T1, T2 = Q1 / P, Q2 / P
assert (round(Q1 / 1e3), round(Q2 / 1e3)) == (335, 2256)
assert (round(T1), round(T2), round(T1 + T2), round((T1 + T2) / 60, 1)) == (167, 1128, 1295, 21.6)
assert round(T2 / T1, 1) == 6.7
RATE = (TB - T0) / T1

ALT = ("A graph of the temperature in degrees Celsius, from 0 to 120, against the time in seconds, from 0 to 1500. "
       "A line rises from 20 °C at 0 s to 100 °C at 167 s, then runs flat at 100 °C until 1295 s, where it ends. "
       "A dashed line goes on from the corner at 167 s with the slope of the rise and leaves the top of the graph. "
       "Labels mark the parts: warming, 167 s, and boiling, 1128 s.")


@figure("b1-07-heating-curve", size=(4.2, 2.4), aspect="auto", alt=ALT)
def heating_curve(c):
    ph.plot_frame(c, 0, 1500, 0, 120, x="t", xunit="s", y="T", yunit="°C",
                  xticks=[0, 300, 600, 900, 1200, 1500], yticks=[0, 20, 40, 60, 80, 100, 120])
    tx = T1 + (120 - TB) / RATE
    c.segment((T1, TB), (tx, 120), color="muted", width=0.8, dash="dashed")
    c.polyline([(0, T0), (T1, TB), (T1 + T2, TB)], color="accent", width=1.4)
    c.point((T1, TB), color="accent", r=1.8)
    c.point((T1 + T2, TB), color="accent", r=1.8)
    c.segment((T1, 0), (T1, TB), color="muted", width=0.5, dash="dotted")
    c.segment((T1 + T2, 0), (T1 + T2, TB), color="muted", width=0.5, dash="dotted")
    c.text((T1 + 25, 55), "warming, 167 s", pos="right")
    c.text(((T1 + T1 + T2) / 2, TB), "boiling, 1128 s", pos="below")
