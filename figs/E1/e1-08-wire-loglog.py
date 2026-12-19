"""E1, Chapter 8, fig:bsv-wire-loglog. The field at the middle of a straight wire of length L at the distance r,
from eq:bsv-finite-wire with sin(beta) = (L/2)/sqrt(r^2 + L^2/4) at each end: in units of mu0 I/(2 pi L),
B = (L/r) (L/2)/sqrt(r^2 + L^2/4). For r << L it is the long-wire field L/r (slope -1); for r >> L it is the field of
one element of length L, L^2/(2 r^2) (slope -2). At r = L/4 the field is 0.894 of the long-wire value (assert)."""

import numpy as np
from _e1_02 import Frame, log_ticks

from phb.figlib import WIDE, figure, style


def bmid(u):
    """B in units of mu0 I/(2 pi L) at r = u L."""
    return (1 / u) * 0.5 / np.sqrt(u * u + 0.25)


assert abs(bmid(0.25) * 0.25 - 0.894) < 1e-3
U = np.logspace(-2, 2, 300)

ALT = ("A log-log graph of the field at the middle of a straight wire against the distance in units of the length "
       "of the wire, from 0.01 to 100. The curve follows a straight line of slope minus one at small distances, the "
       "field of a long wire, and bends near a quarter of the length onto a steeper line of slope minus two, the "
       "field of one element.")


@figure("e1-08-wire-loglog", size=(WIDE, 2.5), alt=ALT)
def loglog(c):
    f = Frame(c, (1e-2, 1e2), (1e-5, 1e2), (0, 0, 3.8, 2.4), logx=True, logy=True)
    xt, xl = log_ticks(-2, 2)
    yt, yl = log_ticks(-5, 2)
    f.axes(r"r/L", r"B\,/\,(\mu_0 I/2\pi L)", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl)
    f.curve(U, 1 / U, color="ink", width=style.CTRL, dash="dashed")
    f.curve(U[U > 0.0708], 0.5 / U[U > 0.0708] ** 2, color="ink", width=style.CTRL, dash="dashed")
    f.curve(U, bmid(U), color="accent")
    f.vline(0.25, color="muted", width=style.CTRL, dash="dotted")
    f.mark(0.25, bmid(0.25), color="accent")
    c.label(f(0.25, 1e-5), r"L/4", pos="above right", gap=3, halo=True)
    c.label(f(0.03, 33), r"\frac{\mu_0 I}{2\pi r}", pos="above right", gap=4)
    c.label(f(8, 0.5 / 64), r"\frac{\mu_0 I L}{4\pi r^2}", pos="above right", gap=7)
