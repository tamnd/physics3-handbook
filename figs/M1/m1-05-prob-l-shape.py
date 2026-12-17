"""M1, Chapter 5, fig:prob-l-shape. A flat L-shaped plate of uniform thickness, made of two rectangles."""

from phb.figlib import HALF, figure

from _m1_05 import Frame

ALT = ("A flat plate in the shape of an L on a grid in centimetres. The upright part covers x from 0 to 2 and y "
       "from 0 to 6. The foot covers x from 2 to 6 and y from 0 to 2.")


@figure("m1-05-prob-l-shape", size=(HALF, 2.2), alt=ALT)
def lshape(c):
    f = Frame(c, (0, 7), (0, 7), (0, 0, 4.2, 4.2))
    f.axes(xlabel="x\\,(\\mathrm{cm})", ylabel="y\\,(\\mathrm{cm})", xticks=(0, 1, 2, 3, 4, 5, 6),
           yticks=(1, 2, 3, 4, 5, 6))
    c.region([f(0, 0), f(6, 0), f(6, 2), f(2, 2), f(2, 6), f(0, 6)], color="accent", k=0.75, edge="accent")
