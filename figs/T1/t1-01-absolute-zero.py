"""T1, Chapter 1, fig:tem-absolute-zero. The pressure of three fillings of a gas at fixed volume, followed down.

p = p0 (1 + theta/273.15) for p0 = 40, 80 and 120 kPa at 0 °C: solid from 0 to 100 °C, the range of the
measurements, and dashed below 0 °C down to zero pressure. All three lines reach zero pressure at -273.15 °C
(asserted). The x axis runs from -350 to 120 °C; a dotted line leads from the point to its label.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T0 = 273.15
P0 = [40.0, 80.0, 120.0]
COLS = ["series1", "series2", "series3"]


def line(p0):
    return lambda t: p0 * (1 + t / T0)


assert all(abs(line(p0)(-T0)) < 1e-12 for p0 in P0)

ALT = ("A graph of pressure in kilopascals, from 0 to 175, against the Celsius temperature, from minus 300 to 100. "
       "Three straight lines of different slopes are solid between 0 and 100 degrees, where the measurements are, "
       "and dashed below 0 degrees. All three dashed parts meet the zero of pressure at one point, minus 273.15 "
       "degrees.")


@figure("t1-01-absolute-zero", size=(WIDE, 2.4), alt=ALT)
def absolute_zero(c):
    f = ph.Frame(c, (-350, 120), (0, 175), box=(0, 0, 3.4, 2.0))
    f.axes(r"\theta", "p", r"^\circ C", "kPa", xticks=[-300, -200, -100, 0, 100], yticks=[0, 50, 100, 150],
           over=0.15)
    for p0, col in zip(P0, COLS):
        f.curve(line(p0), -T0, 0, color=col, width=style.VECTOR, dash="dashed")
        f.curve(line(p0), 0, 100, color=col)
    f.point(-T0, 0, color="ink", r=2.4)
    c.path([f(-T0, 0), f(-T0, 40)], color="muted", width=style.CONSTR, dash="dotted")
    c.label(f(-T0, 40), r"-273.15\,^\circ\mathrm{C}", pos="above", gap=2)
