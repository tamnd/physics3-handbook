"""F3, Chapter 9, fig:crv-shell. The temperature in the shell of foam of ex:crv-shell-temperature.

T = A + B/r with B = 21.0 K m and A = -120 C, from 90 C at a = 10.0 cm to 20 C at b = 15.0 cm (asserted), in the accent,
and the straight profile of a flat wall from 90 to 20 C (ink, dashed). The middle r = 12.5 cm is dotted, with
T = 48.0 C on the curve and 55 C on the line (asserted).
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

a, b, Ta, Tb = 0.10, 0.15, 90.0, 20.0
B = (Ta - Tb) / (1 / a - 1 / b)
A = Tb - B / b
T = lambda r: A + B / r
assert round(B, 1) == 21.0 and round(A) == -120 and round(T(a), 6) == Ta and round(T(b), 6) == Tb
wall = lambda r: Ta + (Tb - Ta) * (r - a) / (b - a)
assert round(T(0.125), 1) == 48.0 and round(wall(0.125), 1) == 55.0

ALT = ("A graph of temperature against the radius from 10 to 15 cm. A dashed straight line goes from 90 degrees "
       "Celsius at 10 cm to 20 degrees at 15 cm: a flat wall. The curve for the shell joins the same two ends but "
       "sags below the line: it falls fast near 10 cm and slowly near 15 cm. At the middle, 12.5 cm, a dotted line "
       "marks 48 degrees on the curve and 55 degrees on the line.")


@figure("f3-09-shell", size=(WIDE, 2.0), alt=ALT)
def shell(c):
    f = ph.Frame(c, (9.5, 15.5), (0, 100), box=(0, 0, 3.6, 1.9))
    f.axes("r", "T", "cm", "^\\circ C", xticks=[10, 11, 12, 13, 14, 15], yticks=[0, 20, 40, 60, 80, 100])
    c.segment(f(12.5, 0), f(12.5, wall(0.125)), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda x: wall(x / 100), 10, 15, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda x: T(x / 100), 10, 15, color="accent")
    f.point(12.5, T(0.125), r=1.8, color="accent")
    f.point(12.5, wall(0.125), r=1.8)
    c.label(f(12.5, T(0.125)), "48.0", pos="below left", color="accent", gap=2)
    c.label(f(12.5, wall(0.125)), "55", pos="above right", gap=2)
    c.text(f(14.2, 52), "flat wall", pos="center")
    c.label(f(10.9, 30), "A + B/r", pos="center", color="accent")
