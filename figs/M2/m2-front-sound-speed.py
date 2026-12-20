"""M2, front matter, fig:m2-sound-speed. The speed of sound in air at 101325 Pa against the temperature, from 0 to
30 C, in dry air and at the relative humidity 50 and 100 percent: the table extract/speed.csv of the data set
speed-of-sound-air (the formula of Cramer 1993). At 20 C dry air gives 343.36 m/s, so the speed changes by about
0.6 m/s for each degree, and the humidity adds at most about 1.3 m/s at 20 C.
"""

import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "M2", "speed-of-sound-air", "extract")
TAB = ph.read_table(os.path.join(DATA, "speed.csv"))
T_C, DRY, RH50, RH100 = TAB["t_C"], TAB["c_dry"], TAB["c_rh50"], TAB["c_rh100"]
I20 = list(T_C).index(20)
assert abs(DRY[I20] - 343.36) < 1e-9 and abs(RH100[I20] - DRY[I20] - 1.25) < 1e-9
SLOPE = (DRY[-1] - DRY[0]) / (T_C[-1] - T_C[0])
assert abs(SLOPE - 0.59) < 1e-9  # (349.15 - 331.45)/30, about 0.6 m/s for each degree

ALT = ("A graph of the speed of sound in metres per second against the temperature in degrees Celsius, from 0 to "
       "30 degrees. Three nearly straight lines rise from about 331.5 to between 349 and 351.5 metres per second: "
       "dry air at the bottom, air with 50 percent humidity in the middle and air with 100 percent humidity at the "
       "top. A dot on the line of dry air marks 343.4 metres per second at 20 degrees.")


@figure("m2-front-sound-speed", size=(FULL, 1.8), aspect="auto", alt=ALT)
def sound_speed(c):
    f = ph.Frame(c, (0, 30), (330, 352), box=(0, 0, 7.0, 2.4))
    f.axes("\\theta", "v", "^\\circ C", "m/s", xticks=[0, 10, 20, 30], yticks=[330, 335, 340, 345, 350])
    f.curve((T_C, RH100), color="ink", width=style.CONSTR)
    f.curve((T_C, RH50), color="muted", width=style.CONSTR, dash="dashed")
    f.curve((T_C, DRY), color="accent")
    # The three lines end only 1.2 m/s apart, so their names are spread out and joined to the ends by short lines.
    for end, name, at in ((RH100[-1], "100\\,\\%", 353.6), (RH50[-1], "50\\,\\%", 350.3), (DRY[-1], "dry", 347.0)):
        c.path([f(30, end), f(31.5, at)], color="muted", width=style.CONSTR)
        c.text(f(31.7, at), name, pos="right")
    f.point(20, DRY[I20], color="accent", r=2.4)
    c.label(f(20, DRY[I20]), "343.4\\ \\mathrm{m/s}", pos="below right", gap=4)
