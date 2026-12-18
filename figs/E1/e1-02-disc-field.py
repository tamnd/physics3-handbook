"""E1, Chapter 2, fig:efl-disc-field. The axial field of a disc, E = (sigma/2 eps0)[1 - z/sqrt(z^2 + R^2)], in units
of sigma/2eps0, against z/R, with the field of an infinite plane (1, dashed) and of a point charge with the same Q,
kQ/z^2 = (sigma/2eps0) R^2/(2 z^2) (dotted). At z = R/10 the disc gives 0.900 of the plane field; far away it falls
as 1/z^2."""

import numpy as np

from _e1_02 import Frame

from phb.figlib import WIDE, figure


def disc(u):
    return 1 - u / np.sqrt(u * u + 1)


assert round(float(disc(0.1)), 4) == 0.9005

ALT = ("A graph of the field on the axis of a charged disc against the distance in units of its radius, from 0 to 3. "
       "The curve starts at 1, the field of an infinite plane, drawn as a dashed line, and falls; at z = R/10 it is "
       "0.900. A dotted curve, the field of a point charge with the same charge, comes down from above and joins the "
       "disc curve far away.")


@figure("e1-02-disc-field", size=(WIDE, 2.4), alt=ALT)
def discfield(c):
    f = Frame(c, (0, 3), (0, 1.2), (0, 0, 6.6, 3.6))
    f.axes(xlabel=r"z/R", ylabel=r"E\,/\,(\sigma/2\varepsilon_0)", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3],
           yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], nd=1)
    u = np.linspace(0, 3, 300)
    f.hline(1.0, color="ink", width=0.8, dash="dashed")
    c.text(f(2.3, 1.0), "plane", pos="above")
    f.curve(u, disc(u), color="accent")
    up = np.linspace(np.sqrt(0.5 / 1.2), 3, 200)
    f.curve(up, 0.5 / up**2, color="ink", width=0.8, dash="dotted")
    c.label(f(0.9, 0.5 / 0.81), r"kQ/z^2", pos="right")
    f.mark(0.1, float(disc(0.1)), color="ink")
    c.label(f(0.1, float(disc(0.1))), r"0.900", pos="right", gap=5)
    c.text(f(1.2, float(disc(1.2))), "disc", pos="below left", color="accent")
