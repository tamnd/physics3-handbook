"""E1, Chapter 2, fig:efl-parabola. A positive charge enters a uniform field E between two plates with the speed v0
at right angles to E. The force qE is constant, so the motion is that of a ball thrown sideways: x = v0 t,
y = -(qE/2m) t^2, a parabola. The dots are the places of the charge at equal steps of time; their spacing along x
does not change, and their drop grows as t^2. After the plates the charge moves on a straight line at the angle
theta to its first direction."""

import numpy as np

from phb.figlib import WIDE, figure

ALT = ("Two long horizontal plates, the upper one positive and the lower one negative, with short arrows of the "
       "field E pointing down between them. A positive charge enters from the left, half way up, with a horizontal "
       "speed v0. Its path bends down along a parabola, marked by dots at equal steps of time that are evenly spaced "
       "across but drop more and more. A downward force arrow qE is drawn at one dot. After the plates the path goes "
       "on as a straight line, at the angle theta below the dashed line of the first direction.")

L = 6.0      # length of the plates
Y0 = 0.6     # height of the entry
DROP = 1.4   # drop at the end of the plates
TOP, BOT = 1.3, -1.3


def y(x):
    return Y0 - DROP * (x / L) ** 2


@figure("e1-02-parabola", size=(WIDE, 2.0), alt=ALT)
def parabola(c):
    c.view(-1.6, 9.4, -2.4, 2.5)
    c.segment((0, TOP), (L, TOP), color="accent", width=2.4)
    c.segment((0, BOT), (L, BOT), color="ink", width=2.4)
    for x in np.linspace(0.4, L - 0.4, 8):
        c.label((x, TOP), "+", pos="above", gap=2, color="accent")
        c.label((x, BOT), "-", pos="below", gap=2)
    for x in (0.9, 2.4, 3.9, 5.4):
        c.arrow((x, 1.15), (x, 0.85), color="muted", width=0.6)
        c.arrow((x, -0.85), (x, -1.15), color="muted", width=0.6)
    c.label((5.4, 1.0), r"\mathbf{E}", pos="right", gap=3, color="mutedtext")
    xs = np.linspace(0, L, 120)
    c.curve(np.stack([xs, y(xs)], axis=1))
    slope = -2 * DROP / L
    x2 = 8.6
    c.curve([(L, y(L)), (x2, y(L) + slope * (x2 - L))])
    c.helper((-0.2, Y0), (x2, Y0))
    for x in np.linspace(0, L, 9):
        c.point((x, y(x)), color="accent", r=1.6)
    c.arrow((-1.4, Y0), (-0.3, Y0), color="ink", label=r"\mathbf{v}_0", pos="above")
    xf = 3 * L / 8
    c.arrow((xf, y(xf)), (xf, y(xf) - 0.9), color="accent", width=1.2, label=r"q\mathbf{E}", pos="right", at=0.7)
    c.angle((L, y(L)), (x2, y(L) + slope * (x2 - L)), (x2, y(L)), label=r"\theta", r=18)
    c.helper((L, y(L)), (x2, y(L)))
    c.brace((0, TOP + 0.75), (L, TOP + 0.75), r"l")
