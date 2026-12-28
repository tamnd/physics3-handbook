"""B2, Chapter 2, fig:ebl-lab-curves, Section 6 (lab:ebl-black-can). The simulated readings of the noon run, every 10 s
for 15 minutes, of the can in the sun and the can in the shade (_b2_02lab.run(12)). No reading was measured. The lines
are the least-squares lines through the readings of minutes 0 to 5 of the table of the text, with the slopes
0.326 and 0.034 K/min, extended to 15 minutes. The can in the sun falls below its line as it grows warmer than the
air and loses heat."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02lab import minutes, result, run, slope  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

TS, SUN, SHADE = run(12)
SUN_MIN, SHADE_MIN = minutes(12)
R = result(12)
assert (R["sun"], R["shade"], round(R["S"])) == (0.326, 0.034, 931)
assert [f"{v:.2f}" for v in SUN_MIN[:4]] == ["30.00", "30.31", "30.69", "31.00"] and SUN_MIN[15] == 34.5


def line(ys: list[float]) -> tuple[float, float]:
    b = slope(range(6), ys[:6])
    return sum(ys[:6]) / 6 - b * 2.5, b


A_SUN, B_SUN = line(SUN_MIN)
A_SHADE, B_SHADE = line(SHADE_MIN)

ALT = ("A graph of the temperature in degrees Celsius, from 29.5 to 35, against the time in minutes from 0 to 15. "
       "Two rows of dots start at 30. The upper row, labelled sun, rises to about 34.5 at 15 minutes, a little "
       "below a straight line of slope 0.326 K/min that reaches about 34.9. The lower row, labelled shade, "
       "rises to about 30.5 along a line of slope 0.034 K/min. The dots go up in small steps.")


@figure("b2-02-lab-curves", size=(4.4, 2.6), aspect="auto", alt=ALT)
def lab_curves(c):
    ph.plot_frame(c, 0, 15, 29.5, 35.2, x="t", y="T", xunit="min", yunit="°C", xticks=[0, 3, 6, 9, 12, 15],
                  yticks=[30, 31, 32, 33, 34, 35], grid=False)
    for a, b, col in ((A_SUN, B_SUN, "series1"), (A_SHADE, B_SHADE, "series2")):
        c.segment((0, a), (15, a + 15 * b), color=col, width=0.6)
    for k, s in enumerate(TS):
        c.point((s / 60, SUN[k]), color="series1", r=0.8)
        c.point((s / 60, SHADE[k]), color="series2", r=0.8)
    c.text((8.5, 33.6), "sun, 0.326 K/min", pos="above left", color="series1")
    c.text((15, 30.75), "shade, 0.034 K/min", pos="above left", color="series2")
