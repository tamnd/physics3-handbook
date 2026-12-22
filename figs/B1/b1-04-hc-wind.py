"""B1, Chapter 4, fig:bdy-hc-wind, Section 4 (keeping warm). The convective heat transfer coefficient of the whole
body, h_c = 10.3 v^0.6 W/(m^2 K) with v in m/s, measured on a manikin indoors for speeds up to 5.0 m/s (de Dear et
al. 1997), drawn from 0.16 m/s, where it reaches the still-air value. Dashed: still air, standing, 3.4 W/(m^2 K).
Dotted: the radiative coefficient h_r = 4.5 W/(m^2 K) of the same study. Dots at 2 m/s (15.6) and 5 m/s (27.1)."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph


def hc(v):
    return 10.3 * v ** 0.6


assert round(hc(2), 1) == 15.6 and round(hc(5), 1) == 27.1
assert round(hc(1) / 3.4) == 3 and round(hc(5) / 3.4) == 8
V0 = (3.4 / 10.3) ** (1 / 0.6)
assert abs(V0 - 0.158) < 1e-3

ALT = ("A graph of the convective heat transfer coefficient h c, in watts per square metre and kelvin, from 0 to 30, "
       "against the speed of the air v in metres per second, from 0 to 5.5. A curve rises steeply at first and then "
       "more slowly, to 15.6 at 2 metres per second and 27.1 at 5 metres per second, where dots mark it. A dashed "
       "level line at 3.4 is labelled still air, and a dotted level line at 4.5 is labelled h r.")


@figure("b1-04-hc-wind", size=(4.2, 2.5), aspect="auto", alt=ALT)
def hc_wind(c):
    ph.plot_frame(c, 0, 5.5, 0, 31, x="v", xunit="m/s", y=r"h_\mathrm{c}", yunit=r"W/(m^2 K)",
                  xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 10, 20, 30])
    c.curve([(v, hc(v)) for v in np.linspace(V0, 5.0, 120)], color="series1")
    c.segment((0, 3.4), (5.5, 3.4), color="series2", width=0.8, dash="dashed")
    c.text((4.3, 3.4), "still air", pos="below", color="series2")
    c.segment((0, 4.5), (5.5, 4.5), color="series3", width=0.8, dash="dotted")
    c.label((4.3, 4.5), r"h_\mathrm{r}", pos="above", color="series3")
    c.point((2, hc(2)), r"15.6", pos="above left", color="series1", r=2.2)
    c.point((5, hc(5)), r"27.1", pos="below right", color="series1", r=2.2)
    c.label((1.0, hc(1.0)), r"10.3\,v^{0.6}", pos="above left", color="series1")
