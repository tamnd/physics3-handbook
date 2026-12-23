"""T1, Chapter 5, fig:htr-exr-profile. The temperature through a wall of three layers, for exr:htr-read-profile.

Three layers of 10 cm with drops of 2, 14 and 4 K: from 20 to 18, 4 and 0 degrees C, straight lines in each layer.
"""

from _t1_05 import rect

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

T = [20, 18, 4, 0]
ALT = ("A graph of the temperature through a wall of three layers, each 10 centimetres thick. It falls from 20 to 18 "
       "degrees Celsius in the left layer, from 18 to 4 degrees in the middle layer and from 4 to 0 degrees in the "
       "right layer, along a straight line in each.")


@figure("t1-05-exr-profile", size=(WIDE, 2.5), alt=ALT)
def profile(c):
    f = ph.Frame(c, (0, 30), (0, 20), box=(0, 0, 3.0, 1.9))
    for i, k in enumerate((0.75, 0.9, 0.75)):
        rect(c, *f(10 * i, 0), *f(10 * i + 10, 20), fill=tint("muted", k), color=None)
    f.axes("x", "T", "cm", r"^\circ\mathrm{C}", xticks=[0, 10, 20, 30], yticks=[0, 4, 8, 12, 16, 20], over=0.15)
    f.curve(([0, 10, 20, 30], T), color="accent")
    for i, t in enumerate(T):
        f.point(10 * i, t, color="accent", r=2.0)
