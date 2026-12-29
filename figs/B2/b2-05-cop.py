"""B2, Chapter 5, fig:bld-cop, Section 1. The coefficient K_fr against the outdoor temperature, for a room at 27 °C.
The upper curve is the Carnot limit of the room and the street, 300.15/(t - 27), cut at 30. The middle curve is the
limit of the coils, with the coil indoors at 10 °C and the coil outdoors 10 K above the street (coil_limit() of
_b2_05.py), from 14.2 at 20 °C to 7.1 at 40 °C. The dots are the rows of tbl:bld-daikin (refs/daikin2024, p. 19);
the hollow dot at 46 °C is a row at reduced speed. The asserts of _b2_05.py check 0.38 and 0.46 of the limit."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import TABLE, carnot, coil_limit  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

YMAX = 30
T_CUT = 27 + 300.15 / YMAX
assert round(T_CUT, 1) == 37.0 and round(carnot(T_CUT), 6) == YMAX

ALT = ("A graph of the coefficient of performance, from 0 to 30, against the outdoor temperature, from 20 to "
       "48 °C. The Carnot limit of the room and the street enters at the top at 37 °C and falls steeply to about 14 "
       "at 48 °C. The limit of the coils falls gently from 14.2 at 20 °C to about 6 at 48 °C. Dots for the real "
       "machine lie lower, falling from 5.4 at 20 °C to 3.2 at 40 °C; a hollow dot at 46 °C, 2.9, marks a row at "
       "reduced speed.")


@figure("b2-05-cop", size=(4.55, 3.0), aspect="auto", alt=ALT)
def cop(c):
    ph.plot_frame(c, 20, 48, 0, YMAX, x="t", xunit="°C", y=r"K_\mathrm{fr}", xticks=[20, 25, 30, 35, 40, 45],
                  yticks=[0, 5, 10, 15, 20, 25, 30], grid=False)
    ts = [T_CUT + 0.05 * k for k in range(int((48 - T_CUT) / 0.05) + 1)]
    c.curve([(t, carnot(t)) for t in ts], color="ink", width=style.CURVE)
    c.text((39.4, 28), "Carnot, room and street", pos="right")
    ts = [20 + 0.1 * k for k in range(281)]
    c.curve([(t, coil_limit(t)) for t in ts], color="series1", width=style.CURVE)
    c.text((24, coil_limit(24) + 0.6), "limit of the coils", pos="above right")
    for t, tc, _, p in TABLE:
        c.point((t, tc / p), color="series2", hollow=t > 40, r=2.0)
    c.text((30, 4.13 - 0.6), "the machine", pos="below")
