"""E2, Chapter 1, fig:ckt-two-loads. Two readings of the box fix its line.

The box of fig:ckt-predict reads 6.0 V open (I = 0) and 4.0 V with 1.0 kohm (I = 4.0 mA). The line through the two
points is V = V_Th - R_Th I with V_Th = 6.0 V and R_Th = (6.0 - 4.0)/4.0 = 0.50 kohm; it meets the current axis at
I_sc = 12 mA. The loads are the lines V = R I through the origin: 1.0 kohm crosses at (4.0 mA, 4.0 V) and 2.0 kohm at
(2.4 mA, 4.8 V), the answer of Example ex:ckt-box.
"""

from _e2_01 import BOX_R, BOX_V

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

I1 = BOX_V / (BOX_R + 1.0)
I2 = BOX_V / (BOX_R + 2.0)
assert abs(I1 - 4.0) < 1e-12 and abs(I2 - 2.4) < 1e-12 and abs(2.0 * I2 - 4.8) < 1e-12
assert abs(BOX_V / BOX_R - 12.0) < 1e-12

ALT = ("A graph of voltage V against current I in milliamperes, from 0 to 12. The line of the box falls from 6.0 "
       "volts at zero current to zero at 12 milliamperes. Two thin lines through the origin are the loads of 1.0 "
       "and 2.0 kilohms. The first crosses the line of the box at 4.0 milliamperes and 4.0 volts, the measured "
       "reading. The second crosses it at 2.4 milliamperes and 4.8 volts. The open reading, 6.0 volts at zero "
       "current, is marked too.")


@figure("e2-01-two-loads", size=(WIDE, 2.4), alt=ALT)
def two_loads(c):
    f = ph.Frame(c, (0, 13), (0, 7), box=(0, 0, 3.4, 2.1))
    f.axes("I", "V", "mA", "V", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 2, 4, 6])
    f.curve(lambda i: BOX_V - BOX_R * i, 0, 12)
    for r, x1, name in ((1.0, 6.5, r"1.0\ \mathrm{k}\Omega"), (2.0, 3.4, r"2.0\ \mathrm{k}\Omega")):
        f.curve(lambda i, r=r: r * i, 0, x1, color="ink", width=style.CTRL)
        c.label(f(x1, r * x1), name, pos="right", size="footnotesize")
    f.point(0, BOX_V)
    f.point(I1, 1.0 * I1)
    f.point(I2, 2.0 * I2, color="accent")
    c.label(f(0, BOX_V), r"6.0\ \mathrm{V}", pos="above right", size="footnotesize")
    c.label(f(5.0, 4.2), r"(4.0\ \mathrm{mA},\ 4.0\ \mathrm{V})", pos="right", size="footnotesize")
    c.label(f(I2 - 0.5, 2 * I2 - 0.4), r"4.8\ \mathrm{V}", pos="left", size="footnotesize", color="accent")
    c.label(f(9.0, BOX_V - BOX_R * 9.0), r"V = V_\mathrm{Th} - R_\mathrm{Th}I", pos="above right",
            size="footnotesize")
