"""B2, Chapter 3, fig:ghg-emission-height, Section 4 (the emission height). The temperature of the standard air
against height, T(z) = T_s - Gamma z (eq:ghg-profile), with T_s = 288 K and Gamma = 6.5 K/km up to 11 km, and
216.65 K above (refs/ussa1976). The profile meets T_e = 255.4 K at the emission height z_e = 5.02 km
(eq:ghg-emission-height). A doubling of carbon dioxide lifts the emission height by dz = 151 m (eq:ghg-lift with
3.7 W/m^2 and 4 sigma T_e^3 = 3.78 W/(m^2 K)); the lift is drawn ten times larger, 1.51 km, into air colder by
Gamma dz. The dashed profile has warmed by Gamma dz, so that the new emission height is back at T_e. The moving
figure interactive/ghg-emission-height draws the same picture with sliders."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import SIGMA, T_E, T_S  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

GAMMA, Z_TOP, T_STRAT = 6.5, 11.0, 216.65
LAM_P = 4 * SIGMA * T_E ** 3
DZ = 3.7 / (round(LAM_P, 2) * GAMMA)            # km, the lift of a doubling
DRAW = 10 * DZ                                 # the lift as drawn
Z_E = (T_S - T_E) / GAMMA
assert round(LAM_P, 2) == 3.78 and round(1000 * DZ) == 151 and round(Z_E, 2) == 5.02
assert round(T_S - GAMMA * Z_TOP, 2) == 216.5 and round(GAMMA * DZ, 2) == 0.98
WARM = GAMMA * DRAW                            # the warming as drawn, K

ALT = ("A graph of height in kilometres, from 0 to 12, against the temperature of the air in kelvin, from 200 to "
       "310. A solid line, labelled today, falls from 288 K at the ground to about 217 K at 11 km and goes straight "
       "up above that. A dashed line, labelled warmed, runs beside it about 10 K warmer up to 11 km. A dotted "
       "vertical line marks T e at 255.4 K. It meets the solid line at the emission height z e near 5 km. A short "
       "arrow lifts the emission height by delta z to a point on the solid line, about 10 K colder. The dashed line "
       "crosses the dotted line at that new height.")


@figure("b2-03-emission-height", size=(4.5, 3.2), aspect="auto", alt=ALT)
def emission_height(c):
    ph.plot_frame(c, 200, 310, 0, 12, x="T", xunit="K", y="z", yunit="km", xticks=[200, 220, 240, 260, 280, 300],
                  yticks=[0, 2, 4, 6, 8, 10, 12], grid=False)
    c.curve([(T_S, 0), (T_STRAT, Z_TOP), (T_STRAT, 12)], color="series1", width=1.5)
    c.curve([(T_S + WARM, 0), (T_STRAT + WARM, Z_TOP)], color="series1", width=1.2, dash="dashed")
    c.text((T_S - GAMMA * 2 - 1.5, 2), "today", pos="left", color="series1")
    c.text((T_S + WARM - GAMMA * 2 + 1.5, 2), "warmed", pos="right", color="series1")
    c.segment((T_E, 0), (T_E, 12), color="muted", width=0.6, dash="dotted")
    c.label((T_E, 11.6), r"T_\mathrm{e}", pos="right", color="muted")
    z1 = Z_E + DRAW
    c.point((T_E, Z_E), color="ink")
    c.label((T_E, Z_E), r"z_\mathrm{e}", pos="right")
    c.point((T_E - WARM, z1), color="ink")
    c.point((T_E, z1), color="ink", hollow=True)
    c.segment((200, Z_E), (T_E, Z_E), color="muted", width=0.4, dash="dotted")
    c.segment((200, z1), (T_E - WARM, z1), color="muted", width=0.4, dash="dotted")
    c.arrow((T_E - WARM - 7, Z_E), (T_E - WARM - 7, z1), color="ink", width=0.8)
    c.label((T_E - WARM - 7, Z_E + DRAW / 2), r"\Delta z", pos="left")
    c.brace((T_E - WARM, z1 + 0.25), (T_E, z1 + 0.25))
    c.label((T_E + 1.0, z1 + 0.55), r"\Gamma\Delta z", pos="right")    # clear of the dashed line
