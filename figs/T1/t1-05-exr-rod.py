"""T1, Chapter 5, fig:htr-exr-rod. The temperature along an aluminium rod just after its middle was heated.

T = 20 + 60 exp(-x^2/(2 s^2)) with s = 10 cm, for x from -40 to 40 cm, drawn against the position 0 to 80 cm. A is the
top, B the point where the bend changes (10 cm from it), C the foot at 22 cm. The slope at B is -3.64 K/cm, so
q = 237 x 364 = 8.6e4 W/m^2 (asserted).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def temp(x: float) -> float:
    return 20 + 60 * math.exp(-((x - 40) / 10) ** 2 / 2)


SLOPE = -6 * math.exp(-0.5)
assert round(SLOPE, 2) == -3.64 and round(-SLOPE * 100 * 237, -3) == 86000
ALT = ("A graph of the temperature along a rod from 0 to 80 centimetres. The curve is flat at 20 degrees Celsius "
       "at both ends and has a hump of 80 degrees in the middle, at 40 centimetres. Point A is the top of the "
       "hump. Point B lies on its right side at 50 centimetres and 56 degrees, with a dashed tangent that falls "
       "from 78 degrees at 44 centimetres to 20 degrees at 60 centimetres. Point C is at the foot, at 62 "
       "centimetres and 25 degrees.")


@figure("t1-05-exr-rod", size=(WIDE, 2.4), alt=ALT)
def rod(c):
    f = ph.Frame(c, (0, 80), (10, 90), box=(0, 0, 3.2, 1.8))
    f.axes("x", "T", "cm", r"^\circ\mathrm{C}", xticks=range(0, 81, 10), yticks=range(20, 81, 20), over=0.15)
    f.curve(temp, 0, 80, n=160)
    c.path([f(44, temp(50) - 6 * SLOPE), f(60, temp(50) + 10 * SLOPE)], color="ink", width=style.CTRL, dash="dashed")
    for name, x, pos in (("A", 40, "above"), ("B", 50, "above right"), ("C", 62, "above right")):
        f.point(x, temp(x), color="ink", r=2.2)
        c.label(f(x, temp(x)), rf"\mathrm{{{name}}}", pos=pos, gap=4)
