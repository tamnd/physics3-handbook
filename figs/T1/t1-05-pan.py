"""T1, Chapter 5, fig:htr-pan. The net radiation of a hot pan into a kitchen at 20 degrees C.

q = eps sigma (T^4 - 293.15^4) from 20 to 250 degrees C, for a black iron pan (0.94) and a polished steel pan (0.10), and
the linear form 4 eps sigma 293.15^3 (T - 293.15) for the black pan. At 200 degrees C the three are 2280, 240 and 970
W/m^2 (asserted).
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

SIGMA, T0 = 5.670374419e-8, 293.15


def net(t: float, eps: float) -> float:
    return eps * SIGMA * ((t + 273.15) ** 4 - T0 ** 4) / 1000


def linear(t: float) -> float:
    return 4 * 0.94 * SIGMA * T0 ** 3 * (t - 20) / 1000


assert [round(1000 * v, -1) for v in (net(200, 0.94), net(200, 0.10), linear(200))] == [2280, 240, 970]
ALT = ("A graph of the net radiated power in kilowatts per square metre, from 0 to 4, against the temperature of "
       "the pan from 0 to 250 degrees Celsius. All lines start at zero at 20 degrees. The curve of the black pan "
       "bends upward and passes 2.3 at 200 degrees. The dashed straight line for the same pan touches it at 20 "
       "degrees and reaches only 1.0 at 200 degrees. The curve of the polished steel pan stays low, at 0.24 at "
       "200 degrees.")


@figure("t1-05-pan", size=(WIDE, 2.5), alt=ALT)
def pan(c):
    f = ph.Frame(c, (0, 250), (0, 4), box=(0, 0, 3.3, 1.9))
    f.axes("T", "q", r"^\circ\mathrm{C}", r"\mathrm{kW}/\mathrm{m}^2", xticks=range(0, 251, 50), yticks=[0, 1, 2, 3, 4], over=0.15)
    f.curve(lambda t: net(t, 0.94), 20, 250, color="series2")
    f.curve(linear, 20, 250, color="series2", dash="dashed", width=0.8)
    f.curve(lambda t: net(t, 0.10), 20, 250, color="series1")
    c.text(f(180, net(180, 0.94)), "black iron", pos="above left", gap=4, color="series2")
    c.text(f(212, 1.42), "linear form", color="series2", size="small")
    c.text(f(205, 0.56), "polished steel", color="series1")
