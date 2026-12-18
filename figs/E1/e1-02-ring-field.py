"""E1, Chapter 2, fig:efl-ring-field. The axial field of a ring, E_z = kQz/(z^2 + R^2)^(3/2), in units of kQ/R^2,
against z/R, with the point-charge field kQ/z^2 (dashed). E_z is zero at the centre, largest at z = R/sqrt 2, where
it is 2/(3 sqrt 3) = 0.385 kQ/R^2, and close to kQ/z^2 far away. Marked: the Example at z = 2R (ratio 0.716)."""

import math

import numpy as np

from _e1_02 import Frame

from phb.figlib import WIDE, figure


def ez(u):
    return u / (u * u + 1) ** 1.5


ZM = 1 / math.sqrt(2)
assert abs(ez(ZM) - 2 / (3 * math.sqrt(3))) < 1e-12 and round(ez(2.0) * 4, 3) == 0.716

ALT = ("A graph of the field on the axis of a ring against the distance z in units of the radius R, from 0 to 4. The "
       "curve starts at zero at the centre, rises to a peak of 0.385 at z = 0.71 R, and falls. A dashed curve, the "
       "field of a point charge, comes down from above and joins it far from the ring.")


@figure("e1-02-ring-field", size=(WIDE, 2.4), alt=ALT)
def ringfield(c):
    f = Frame(c, (0, 4), (0, 0.5), (0, 0, 6.6, 3.6))
    f.axes(xlabel=r"z/R", ylabel=r"E_z\,/\,(kQ/R^2)", xticks=[0, 1, 2, 3, 4], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           nd=1)
    u = np.linspace(0, 4, 300)
    f.curve(u, ez(u), color="accent")
    up = np.linspace(math.sqrt(2.0), 4, 200)
    f.curve(up, 1 / up**2, color="ink", width=0.8, dash="dashed")
    c.label(f(1.55, 1 / 1.55**2), r"kQ/z^2", pos="right")
    f.vline(ZM, color="muted", width=0.5, dash="dashed", y1=ez(ZM))
    f.mark(ZM, ez(ZM), color="accent")
    c.label(f(ZM, 0), r"R/\sqrt{2}", pos="above right", gap=3)
    c.label(f(ZM, ez(ZM)), r"0.385", pos="above", gap=3)
    f.mark(2.0, ez(2.0), color="ink")
    c.text(f(2.0, ez(2.0)), "Example", pos="below left", gap=3)
