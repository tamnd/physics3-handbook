"""E1, Chapter 2, fig:efl-dipole-loglog. The field on the axis of a dipole, E = kq[1/(z - d/2)^2 - 1/(z + d/2)^2],
in units of kq/d^2, against z/d on log-log axes, with the field kq/z^2 of a single charge q (slope -2) and the far
field 2kp/z^3 = 2kqd/z^3 (slope -3). Far away the dipole field falls one power of z faster than the field of one
charge."""

import numpy as np

from _e1_02 import Frame, log_ticks

from phb.figlib import WIDE, figure

ALT = ("A log-log graph of field strength against distance along the axis of a dipole, from 0.6 to 40 times the "
       "separation d. The exact dipole field is a solid curve that falls steeply. A dashed straight line of slope -3, "
       "the far field, meets the curve from about z = 3d on. A second straight line of slope -2, the field of one "
       "charge q, lies above the dipole curve at large distance.")


def exact(z):
    return 1 / (z - 0.5) ** 2 - 1 / (z + 0.5) ** 2


@figure("e1-02-dipole-loglog", size=(WIDE, 2.7), alt=ALT)
def loglog(c):
    f = Frame(c, (0.6, 40), (1e-5, 1e2), (0, 0, 6.6, 4.2), logx=True, logy=True)
    xv, xl = log_ticks(0, 1)
    yv, yl = log_ticks(-5, 2)
    f.axes(xlabel=r"z/d", ylabel=r"E\,/\,(kq/d^2)", xticks=xv, yticks=yv, xticklabels=xl, yticklabels=yl)
    z = np.geomspace(0.6, 40, 300)
    f.curve(z, exact(z), color="accent")
    f.curve(z, 2 / z**3, color="ink", width=0.8, dash="dashed")
    zz = np.geomspace(0.6, 40, 50)
    f.curve(zz, 1 / zz**2, color="muted", width=0.8)
    c.label(f(18, 1 / 18**2), r"kq/z^2", pos="above", color="mutedtext")
    c.text(f(25, 1 / 25**2), "slope $-2$", pos="above right", color="mutedtext")
    c.label(f(10, 2 / 10**3), r"2kp/z^3", pos="below left")
    c.text(f(25, 2 / 25**3), "slope $-3$", pos="below left")
    c.text(f(1.1, exact(1.1)), "dipole", pos="right", color="accent")
    assert abs(exact(5) / (2 / 125) - 1.0203) < 1e-4
