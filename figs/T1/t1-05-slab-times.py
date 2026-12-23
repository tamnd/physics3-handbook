"""T1, Chapter 5, fig:htr-slab-times. The temperature in a brick wall after one face has been heated.

22 cm of brick at 20 degrees C; from t = 0 the left face is at 40 and the right face at 20 degrees C. The exact solution:
T = 40 - 20 x/d - sum (40/(n pi)) sin(n pi x/d) exp(-n^2 pi^2 D t/d^2), with D = 4.49e-7 m^2/s. Curves at 0.5, 2, 6 and
24 hours; after 24 h the middle is within 0.1 K of the steady 30 degrees C (asserted).
"""

import math

from _t1_05 import diffusivity

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

D, W = diffusivity("brick"), 0.22
HOURS = [(0.5, "series1", "dotted"), (2, "series3", "dashed"), (6, "series2", "dash dot"), (24, "ink", "solid")]


def temp(x: float, hours: float) -> float:
    s = 40 - 20 * x / W
    for n in range(1, 120):
        s -= 40 / (n * math.pi) * math.sin(n * math.pi * x / W) * math.exp(-(n * math.pi) ** 2 * D * hours * 3600 / W ** 2)
    return s


assert abs(temp(W / 2, 24) - 30) < 0.1 and abs(temp(W / 2, 0.5) - 20) < 0.15
ALT = ("A graph of the temperature in a brick wall against the position from 0 to 22 centimetres. All curves "
       "start at 40 degrees Celsius at the left face and end at 20 degrees at the right face. After half an hour "
       "the curve falls to 20 degrees within about 10 centimetres. After 2 hours the change reaches the middle, "
       "after 6 hours the whole wall, and after 24 hours the curve is almost a straight line.")


@figure("t1-05-slab-times", size=(WIDE, 2.6), alt=ALT)
def slab_times(c):
    f = ph.Frame(c, (0, 22), (18, 42), box=(0, 0, 3.2, 1.95))
    f.axes("x", "T", "cm", r"^\circ\mathrm{C}", xticks=[0, 5, 10, 15, 20], yticks=[20, 25, 30, 35, 40], over=0.15)
    for h, col, dash in HOURS:
        f.curve(lambda x, h=h: temp(x / 100, h), 0, 22, color=col, dash=dash, n=120)
    for i, (h, col, dash) in enumerate(HOURS[::-1]):
        y = 40.6 - 2.3 * i
        c.path([f(14.2, y), f(16.6, y)], color=col, dash=dash, width=1.2)
        c.label(f(16.8, y), rf"{h:g}\ \mathrm{{h}}", pos="right", gap=2, size="small")
