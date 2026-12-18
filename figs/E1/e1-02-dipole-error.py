"""E1, Chapter 2, fig:efl-dipole-error. How good is the far-field formula? The ratio of the exact field to the far
field, on the axis, (1 - (d/2z)^2)^(-2), and on the bisector, (1 + (d/2y)^2)^(-3/2), against r/d. At r = 5d the
ratios are 1.020 and 0.985: the far field is off by 2.0 % and 1.5 %."""

import numpy as np

from _e1_02 import Frame

from phb.figlib import WIDE, figure


def axis(r):
    return (1 - (0.5 / r) ** 2) ** -2


def bis(r):
    return (1 + (0.5 / r) ** 2) ** -1.5


assert round(axis(5.0), 3) == 1.020 and round(bis(5.0), 3) == 0.985

ALT = ("A graph of the ratio of the exact dipole field to the far-field formula, against the distance in units of d, "
       "from 1 to 10. On the axis the ratio starts at 1.78 and falls toward 1; on the bisector it starts at 0.72 and "
       "rises toward 1. At 5d the ratios are 1.020 and 0.985, both marked.")


@figure("e1-02-dipole-error", size=(WIDE, 2.4), alt=ALT)
def error(c):
    f = Frame(c, (1, 10), (0.6, 1.8), (0, 0, 6.6, 3.6))
    f.axes(xlabel=r"r/d", ylabel=r"E/E_\text{far}", xticks=[1, 2, 4, 6, 8, 10],
           yticks=[0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8], nd=1)
    r = np.linspace(1, 10, 300)
    f.hline(1.0, color="muted", width=0.5, dash="dashed")
    f.curve(r, axis(r), color="accent")
    f.curve(r, bis(r), color="ink", width=1.0)
    c.text(f(1.5, axis(1.5)), "axis", pos="right", color="accent")
    c.text(f(1.6, bis(1.6)), "bisector", pos="below right")
    for g, pos in ((axis, "above right"), (bis, "below right")):
        f.mark(5.0, g(5.0), color="accent" if g is axis else "ink")
        c.label(f(5.0, g(5.0)), f"{g(5.0):.3f}", pos=pos, gap=3)
