"""T1, Chapter 5, fig:htr-ground. The temperature in the ground against the depth and over a year.

T = 10 + 10 exp(-x/l) cos(w t - x/l) in degrees C with l = sqrt(2 D/w) = 1.91 m, D = 1.0/(1500 x 1840) m^2/s for dry
soil, w = 2 pi/year and t = 0 on 20 July. At 3.0 m the swing is 2.1 K and the delay 91 days (asserted).
(a) Curves for July, October, January and April with the envelope; (b) the year at 0, 1 and 3 m, from January.
"""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

YEAR = 365.25
W = 2 * math.pi / (YEAR * 86400)
L = math.sqrt(2 * 1.0 / (1500 * 1840) / W)
assert round(L, 2) == 1.91 and round(10 * math.exp(-3 / L), 1) == 2.1 and round(3 / L / W / 86400) == 91


def temp(x: float, days: float) -> float:
    """days after 20 July"""
    return 10 + 10 * math.exp(-x / L) * math.cos(W * 86400 * days - x / L)


MONTHS = [("July", 0.0, "series5", "solid"), ("October", 0.25, "series2", "dashed"), ("January", 0.5, "series1", "solid"),
          ("April", 0.75, "series3", "dashed")]
ALT = ("Two graphs. (a) The depth, from 0 at the top to 8 metres at the bottom, against the temperature from 0 "
       "to 20 degrees Celsius. The July curve starts at 20 degrees at the surface and the January curve at 0 "
       "degrees, the October and April curves at 10 degrees. All swing within a dashed envelope that closes on "
       "10 degrees, and below 6 metres they are almost one line. (b) The temperature over the year. The surface "
       "goes from 0 degrees in January to 20 in July. At 1 metre the swing is smaller and later, and at 3 metres "
       "it goes only from 8 degrees in April to 12 in October.")


@figure("t1-05-ground", size=(FULL, 2.75), panels=2, share=False, alt=ALT)
def ground(a, b):
    f = ph.Frame(a, (0, 20), (-8, 0), box=(0, 0, 1.95, 1.75))
    f.axes("T", "x", r"^\circ\mathrm{C}", r"\mathrm{m}", xticks=[0, 5, 10, 15, 20], yticks=[0, -2, -4, -6, -8],
           yticklabels=["0", "2", "4", "6", "8"], over=0.15)
    ys = [-8 + 0.08 * i for i in range(101)]
    for s in (-1, 1):
        f.curve(([10 + s * 10 * math.exp(y / L) for y in ys], ys), color="muted", dash="dashed", width=0.8)
    for name, part, col, dash in MONTHS:
        f.curve(([temp(-y, part * YEAR) for y in ys], ys), color=col, dash=dash)
    a.text(f(17.3, -0.32), "July", pos="left", gap=2, color="series5", size="small")
    a.text(f(2.7, -0.32), "January", pos="right", gap=2, color="series1", size="small")
    a.text(f(13.6, -3.0), "October", pos="right", gap=4, color="series2", size="small")
    a.text(f(6.4, -3.0), "April", pos="left", gap=4, color="series3", size="small")
    a.caption = "against the depth"

    g = ph.Frame(b, (0, 12), (0, 20), box=(0, 0, 2.0, 1.75))
    g.axes("", "T", "", r"^\circ\mathrm{C}", xticks=[0.5, 3.5, 6.5, 9.5], yticks=[0, 5, 10, 15, 20], over=0.15,
           xticklabels=["1", "4", "7", "10"])
    for x, col, dash in ((0.0, "ink", "solid"), (1.0, "ink", "dashed"), (3.0, "ink", "dotted")):
        g.curve(lambda m, x=x: temp(x, (m - 6.63) * YEAR / 12), 0, 12, color=col, dash=dash)
    b.text(g(4.3, 17.6), "surface", pos="left", gap=2, size="small")
    b.label(g(9.4, 16.2), r"1\ \mathrm{m}", pos="right", gap=2, size="small")
    b.label(g(11.5, 11.4), r"3\ \mathrm{m}", pos="above", gap=2, size="small")
    b.text((1.0, -0.2), "month", pos="below", gap=3, size="small")
    b.caption = "over the year"
