"""B1, Chapter 4, fig:bdy-wind-chill, Section 4 (keeping warm). The wind chill of Environment and Climate Change
Canada (eq:bdy-wind-chill), T_wc = 13.12 + 0.6215 T - 11.37 V^0.16 + 0.3965 T V^0.16 (°C, wind V in km/h at 10 m),
valid for T <= 0 °C and V >= 5 km/h, for air at 0, -10, -20 and -30 °C, wind from 5 to 80 km/h. The dot is the
worked value -19.5 °C at -10 °C and 30 km/h."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph


def wc(t, v):
    return 13.12 + 0.6215 * t - 11.37 * v ** 0.16 + 0.3965 * t * v ** 0.16


assert round(wc(-10, 30), 1) == -19.5 and round(30 ** 0.16, 3) == 1.723
TS = [0, -10, -20, -30]
COL = ["series1", "series2", "series3", "series4"]

ALT = ("A graph of the wind chill in degrees Celsius, from minus 55 to 0, against the wind speed at 10 metres in "
       "kilometres per hour, from 0 to 80. Four curves start at 5 kilometres per hour and fall, steeply at first and "
       "then slowly, labelled 0, minus 10, minus 20 and minus 30 °C for the air temperature. At 80 kilometres per "
       "hour they reach about minus 10, minus 24, minus 38 and minus 52. A dot on the minus 10 curve marks minus "
       "19.5 at 30 kilometres per hour.")


@figure("b1-04-wind-chill", size=(4.4, 2.6), aspect="auto", alt=ALT)
def wind_chill(c):
    ph.plot_frame(c, 0, 92, -56, 2, x=r"v_{10}", xunit="km/h", y=r"T_\mathrm{wc}", yunit="°C",
                  xticks=[0, 20, 40, 60, 80], yticks=[-50, -40, -30, -20, -10, 0])
    for t, col in zip(TS, COL):
        c.curve([(v, wc(t, v)) for v in np.linspace(5, 80, 151)], color=col)
        c.label((80, wc(t, 80)), rf"{t}\ \mathrm{{°C}}", pos="right", color=col)
    c.point((30, wc(-10, 30)), r"-19.5", pos="below left", color="series2", r=2.2)
