"""B1, Chapter 4, fig:bdy-sweat-rate, Section 4 (keeping warm). The evaporation rate needed in a steady state,
mdot = P_evap/L_v (eq:bdy-sweat), L_v = 2.42 MJ/kg, against the air temperature. Model: skin at 35 °C, walls at the
temperature of the air, A = 1.85 m^2. Rest: 81.3 W of heat, still air, h_c + h_r = 3.4 + 4.5 = 7.9 W/(m^2 K).
Cyclist: 633 W of heat (200 W at eta = 0.24), a wind of 5 m/s, h_c = 10.3 x 5^0.6 = 27.05, plus h_r = 4.5. The
dry loss h A (35 - T_a) takes the heat below the threshold; above it the rest must evaporate."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

A, LV, TS = 1.85, 2.42e6, 35.0
CASES = [("rest", 81.3, 3.4 + 4.5, "series1"), ("cyclist", 633.0, 10.3 * 5 ** 0.6 + 4.5, "series2")]


def rate(p, h, ta):
    return max(0.0, p - h * A * (TS - ta)) / LV * 3600


def threshold(p, h):
    return TS - p / (h * A)


assert round(CASES[1][2], 1) == 31.6
assert round(threshold(81.3, 7.9), 1) == 29.4 and round(threshold(633.0, CASES[1][2]), 1) == 24.2
assert round(rate(633.0, CASES[1][2], 40), 2) == 1.38 and round(rate(633.0, CASES[1][2], 35), 3) == 0.942

ALT = ("A graph of the needed evaporation rate in kilograms per hour, from 0 to 1.6, against the air temperature in "
       "degrees Celsius, from 15 to 42. Two lines are zero at low temperatures and then rise in a straight line. The "
       "line for rest leaves zero at 29.4 °C and reaches 0.23 at 40 °C. The line for the cyclist leaves zero at "
       "24.2 °C, passes 0.94 at 35 °C and reaches 1.38 at 40 °C. A dashed vertical line marks the skin temperature "
       "of 35 °C.")


@figure("b1-04-sweat-rate", size=(4.2, 2.5), aspect="auto", alt=ALT)
def sweat_rate(c):
    ph.plot_frame(c, 15, 42, 0, 1.6, x=r"T_\mathrm{a}", xunit="°C", y=r"\dot m_\mathrm{sw}", yunit="kg/h",
                  xticks=[15, 20, 25, 30, 35, 40], yticks=[0, 0.5, 1.0, 1.5])
    c.segment((TS, 0), (TS, 1.6), color="muted", width=0.6, dash="dashed")
    c.text((TS, 1.55), "skin", pos="left")
    for name, p, h, col in CASES:
        t0 = threshold(p, h)
        c.curve([(t, rate(p, h, t)) for t in np.linspace(15, 42, 271)], color=col)
        c.point((t0, 0), f"{t0:.1f}", pos="above left", color=col, r=2.2)
    c.text((40, rate(81.3, 7.9, 40)), "rest", pos="above left", color="series1")
    c.text((38.5, rate(633.0, CASES[1][2], 38.5)), "cyclist", pos="above left", color="series2")
    c.point((40, rate(633.0, CASES[1][2], 40)), r"1.38", pos="right", color="series2", r=2.2)
