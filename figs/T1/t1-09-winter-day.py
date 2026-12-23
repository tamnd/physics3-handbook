"""T1, Chapter 9, fig:frg-winter-day. A model of a heat pump through a winter day.

The model of sec:frg-real, not readings: the outside air at T_out = -2 + 4 cos(2 pi (t - 15)/24) °C, with t the hour,
so warmest at three in the afternoon; a house at 21 °C that loses 250 W for each kelvin; water to the floors at
35 °C, the hot side of the fluid 5 K warmer and the cold coils 6 K colder than the air; and a machine at 45 % of its
Carnot limit, K = 0.45 T_hot/(T_hot - T_coils). (a) The heat that the house needs, 250 (21 - T_out) W, and the
electrical power, the heat over K. (b) K through the day. Asserted: 138 kWh of heat and 47.3 kWh of electrical
energy over the day, a mean of 2.9, and K from 2.71 to 3.20.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

UA, TIN, FLOW, SHARE, MEAN, AMP = 250.0, 21.0, 35.0, 0.45, -2.0, 4.0


def outside(t):
    return MEAN + AMP * math.cos(2 * math.pi * (t - 15) / 24)


def need(t):
    return UA * (TIN - outside(t)) / 1000


def cop(t):
    hot, coils = FLOW + 5 + 273.15, outside(t) - 6 + 273.15
    return SHARE * hot / (hot - coils)


def power(t):
    return need(t) / cop(t)


N = 24 * 60
MID = [(i + 0.5) * 24 / N for i in range(N)]
HEAT = sum(need(t) for t in MID) * 24 / N
ELEC = sum(power(t) for t in MID) * 24 / N
assert (round(HEAT), round(ELEC, 1), round(HEAT / ELEC, 1)) == (138, 47.3, 2.9)
assert (round(cop(3), 2), round(cop(15), 2)) == (2.71, 3.20)

ALT = ("A model, not readings: two graphs against the hour of the day, from 0 to 24. (a) Two curves in kilowatts. "
       "The heat that the house needs is highest, 6.75, at three in the morning and lowest, 4.75, at three in the "
       "afternoon. The electrical power of the heat pump follows the same shape lower down, from 2.5 at night to "
       "1.5 in the afternoon. (b) The coefficient of performance rises from 2.71 at three in the morning to 3.20 at "
       "three in the afternoon and falls again.")


@figure("t1-09-winter-day", size=(FULL, 2.3), panels=2, alt=ALT)
def winter_day(a, b):
    f = ph.Frame(a, (0, 24), (0, 8), box=(0, 0, 2.0, 1.6))
    f.axes("t", "P", "h", r"\mathrm{kW}", xticks=[0, 6, 12, 18, 24], yticks=[0, 2, 4, 6, 8], grid=True, over=0.12)
    f.curve(need, 0, 24, color="series5")
    f.curve(power, 0, 24, color="series1")
    a.text(f(15, need(12)), "heat needed", pos="above", gap=3)
    a.text(f(15, power(12)), "electrical", pos="above", gap=3)
    a.caption = "power"
    g = ph.Frame(b, (0, 24), (2, 3.5), box=(0, 0, 2.0, 1.6))
    g.axes("t", r"K_\mathrm{hp}", "h", "", xticks=[0, 6, 12, 18, 24], yticks=[2, 2.5, 3, 3.5], grid=True,
           over=0.12)
    g.curve(cop, 0, 24, color="series1")
    for t in (3, 15):
        g.point(t, cop(t), color="series1", r=1.8)
    b.label(g(3, cop(3)), "2.71", pos="below", gap=3)
    b.label(g(15, cop(15)), "3.20", pos="above", gap=3)
    b.caption = "coefficient"
