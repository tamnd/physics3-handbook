"""T1, Chapter 3, fig:hwk-u-gases. The internal energy of one mole of helium and of one mole of air.

U = (3/2) R T for helium, a monatomic gas, and U = (5/2) R T for air near room temperature, from 0 to 400 K, in kJ.
Dots at 300 K. Asserted: 3.74 kJ and 6.24 kJ at 300 K, the values of the text.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

R = 8.314
HE, AIR = 1.5 * R * 300 / 1000, 2.5 * R * 300 / 1000
assert round(HE, 2) == 3.74 and round(AIR, 2) == 6.24

ALT = ("A graph of the internal energy of one mole of gas in kilojoules, from 0 to 9, against the kelvin temperature, "
       "from 0 to 400. Two straight lines start at the origin. The line for air rises faster than the line for "
       "helium. At 300 kelvins dots mark 3.74 kilojoules for helium and 6.24 for air.")


@figure("t1-03-u-gases", size=(WIDE, 2.4), alt=ALT)
def u_gases(c):
    f = ph.Frame(c, (0, 400), (0, 9), box=(0, 0, 3.2, 2.0))
    f.axes("T", "U", "K", "kJ", xticks=[0, 100, 200, 300, 400], yticks=[0, 3, 6, 9], over=0.15)
    for k, col, name, v in ((1.5, "series1", "helium", HE), (2.5, "series2", "air", AIR)):
        f.curve(lambda t, k=k: k * R * t / 1000, 0, 400, color=col, width=style.CURVE)
        f.point(300, v, color=col, r=2.4)
        c.label(f(300, v), f"{v:.2f}", pos="above left", gap=3)
        c.text(f(400, k * R * 0.4), name, pos="right", gap=3, color=col)
