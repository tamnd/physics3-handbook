"""T1, Chapter 10, fig:fre-ice-water. The Gibbs energy of a kilogram of ice and of water near 0 °C.

Straight lines with the slopes -s: ice 2.295 kJ/(kg K) and water 2.295 + 1.2207 = 3.516 kJ/(kg K), counted from the
common value at 0 °C. The melting entropy is from Feistel and Wagner 2006. The entropy of water at 0 °C, 63.3 J/(mol K),
comes from 69.95 at 25 °C (Cox and others 1989). At -10 °C and at 10 °C the lines are 12.2 kJ apart. Asserted.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

MELT = 1.2207
S_WATER = (69.95 - 75.4 * math.log(298.15 / 273.15)) / 18.015
S_ICE = S_WATER - MELT
assert round(S_WATER, 2) == 3.52 and round(S_ICE, 1) == 2.3 and round(10 * MELT, 1) == 12.2

ALT = ("A graph of the Gibbs energy of one kilogram, from minus 80 to 80 kilojoules, against the temperature from "
       "minus 20 to 20 degrees Celsius. Two straight lines fall from left to right and cross at 0 degrees. The line "
       "of water falls faster than the line of ice. To the left of the crossing the line of ice is lower, to the "
       "right the line of water is lower, and the lower line is drawn strong on each side.")


@figure("t1-10-ice-water", size=(WIDE, 2.8), alt=ALT)
def ice_water(c):
    f = ph.Frame(c, (-20, 20), (-80, 80), box=(0, 0, 3.4, 2.3))
    f.axes(r"\theta", "G - G_0", r"^\circ\mathrm{C}", "kJ", xticks=[-20, -10, 0, 10, 20], yticks=[-80, -40, 0, 40, 80],
           grid=True, over=0.12)
    f.curve(lambda t: -S_ICE * t, -20, 0, color="accent", width=1.8 * style.CURVE)
    f.curve(lambda t: -S_ICE * t, 0, 20, color="ink", width=style.CTRL)
    f.curve(lambda t: -S_WATER * t, -20, 0, color="ink", width=style.CTRL)
    f.curve(lambda t: -S_WATER * t, 0, 20, color="accent", width=1.8 * style.CURVE)
    f.point(0, 0, r=2.0, color="ink")
    c.text(f(-13, 13 * S_ICE), "ice", pos="below left", gap=4)
    c.text(f(-13, 13 * S_WATER), "water", pos="above right", gap=4)
    c.text(f(14, -14 * S_ICE), "ice", pos="above right", gap=4)
    c.text(f(13, -13 * S_WATER), "water", pos="below left", gap=4)
    c.text(f(0, 0), "melting point", pos="above right", gap=6, size="footnotesize")
