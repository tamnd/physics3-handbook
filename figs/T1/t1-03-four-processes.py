"""T1, Chapter 3, fig:hwk-four-processes. Four processes of an ideal gas from one state on the p-V diagram.

A monatomic ideal gas starts at 1.0 L and 300 kPa. Isochoric: down at 1.0 L to 100 kPa. Isobaric: out at 300 kPa to
3.0 L. Isothermal: along p V = 300 J to 3.0 L and 100 kPa. Adiabatic: along p V^(5/3) = constant to 3.0 L and
48.1 kPa. Asserted: the end of the adiabat, and that it lies below the isotherm.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

V0, P0, V1 = 1.0, 300.0, 3.0
G = 5.0 / 3.0
ISO = lambda v: P0 * V0 / v  # noqa: E731
ADI = lambda v: P0 * (V0 / v) ** G  # noqa: E731
assert round(ADI(V1), 1) == 48.1 and ADI(V1) < ISO(V1)

ALT = ("A graph of pressure in kilopascals, from 0 to 350, against volume in litres, from 0 to 3.5. Four paths start "
       "at one dot at 1.0 litre and 300 kilopascals. The isochoric path goes straight down to 100 kilopascals. The "
       "isobaric path goes straight right to 3.0 litres. The isothermal path curves down to 100 kilopascals at 3.0 "
       "litres. The adiabatic path curves down more steeply, to 48 kilopascals at 3.0 litres.")


@figure("t1-03-four-processes", size=(WIDE, 2.5), alt=ALT)
def four_processes(c):
    f = ph.Frame(c, (0, 3.5), (0, 350), box=(0, 0, 3.2, 2.1))
    f.axes("V", "p", "L", "kPa", xticks=[0, 1, 2, 3], yticks=[0, 100, 200, 300],
           xticklabels=["0", "1.0", "2.0", "3.0"], over=0.15)
    w = style.CURVE
    c.path([f(V0, P0), f(V0, 100)], color="series1", width=w)
    c.arrow(f(V0, 140), f(V0, 110), color="series1", width=w)
    c.path([f(V0, P0), f(V1, P0)], color="series2", width=w)
    c.arrow(f(2.8, P0), f(2.95, P0), color="series2", width=w)
    f.curve(ISO, V0, V1, color="series3", width=w)
    c.arrow(f(2.8, ISO(2.8)), f(2.95, ISO(2.95)), color="series3", width=w)
    f.curve(ADI, V0, V1, color="series4", width=w)
    c.arrow(f(2.8, ADI(2.8)), f(2.95, ADI(2.95)), color="series4", width=w)
    f.point(V0, P0, color="ink", r=2.4)
    c.text(f(V0, 190), "isochoric", pos="left", gap=4, color="series1")
    c.text(f(V1, P0), "isobaric", pos="right", gap=4, color="series2")
    c.text(f(V1, ISO(V1)), "isothermal", pos="right", gap=4, color="series3")
    c.text(f(V1, ADI(V1)), "adiabatic", pos="right", gap=4, color="series4")
