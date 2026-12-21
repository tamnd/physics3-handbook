"""F3, Chapter 2, fig:ser-opening. The period of a swing grows with its amplitude (the question of the chapter).

(a) A playground swing as a pendulum: the pivot on the top bar of its frame, a rope of length L, the seat at the
amplitude theta_0 = 40 degrees, the dashed arc of its path and the vertical. (b) T/T0 against theta_0 from 0 to 90
degrees. The exact ratio is 1/AGM(1, cos(theta_0/2)) = 2K(sin(theta_0/2))/pi; it is 1.001907, 1.017409, 1.073182 and
1.180341 at 10, 30, 60 and 90 degrees, and agrees with the series 1 + theta_0^2/16 + 11 theta_0^4/3072 to 1e-6 at 10
degrees (asserted). At 30 degrees it is 1.7 percent longer and at 90 degrees 18 percent longer than T0, as the text
says (asserted); the point at 90 degrees is in the accent.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def agm(a: float, b: float) -> float:
    """The arithmetic-geometric mean of a and b."""
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def ratio(deg: float) -> float:
    """The exact T/T0 of a pendulum released at deg degrees."""
    return 1 / agm(1.0, math.cos(math.radians(deg) / 2))


for d, r in ((10, 1.001907), (30, 1.017409), (60, 1.073182), (90, 1.180341)):
    assert abs(ratio(d) - r) < 5e-7
TH = math.radians(10)
assert abs(ratio(10) - (1 + TH ** 2 / 16 + 11 * TH ** 4 / 3072)) < 1e-6
assert round(100 * (ratio(30) - 1), 1) == 1.7 and round(100 * (ratio(90) - 1)) == 18

TH0 = 40.0                                  # the amplitude of the drawing
L = 3.2                                     # the rope


def pol(r: float, deg: float) -> np.ndarray:
    """The point at the distance r from the pivot, deg degrees from the downward vertical toward +x."""
    t = math.radians(deg)
    return np.array([r * math.sin(t), -r * math.cos(t)])


ALT = ("(a) A playground swing seen from the side. A rope of length L hangs from a pivot on the top bar of an A-shaped "
       "frame. The seat is pulled out to the right, so that the rope makes the angle theta 0 with a dashed vertical "
       "line. A dashed arc shows the path of the seat. (b) A graph of the period T divided by the small-swing period "
       "T 0 against the amplitude theta 0 from 0 to 90 degrees. A dashed horizontal line at 1 is the small-angle rule "
       "T = T 0. The solid curve of the exact period starts on this line, stays close to it up to about 30 degrees, "
       "and then rises ever faster, to 1.18 at 90 degrees, a point marked as 18 percent longer.")


@figure("f3-02-opening", size=(FULL, 2.5), panels=2, ratios=(0.8, 1.4), share=False, alt=ALT)
def opening(a, b):
    foot = 4.0
    for s in (-1, 1):
        a.segment((0, 0), (s * 0.95, -foot), color="muted", width=1.6)
    ph.ground(a, -1.6, 2.7, -foot)
    a.segment((0, 0), (0, -L - 0.35), color="muted", width=style.CTRL, dash="dashed")
    a.arc((0, 0), L, -90 - TH0, -90 + TH0, color="muted", width=style.CTRL, dash="dashed")
    seat = pol(L, TH0)
    a.segment((0, 0), seat, color="ink", width=style.VECTOR)
    u = seat / np.hypot(*seat)
    n = np.array([u[1], -u[0]])
    a.polygon([seat - 0.4 * n, seat + 0.4 * n, seat + 0.4 * n + 0.14 * u, seat - 0.4 * n + 0.14 * u],
              fill="light", width=style.VECTOR)
    a.circle((0, 0), 0.12, color="ink", width=style.VECTOR, fill="light")
    a.point((0, 0), r=1.2)
    a.label(pol(0.55 * L, TH0), "L", pos=TH0, gap=3)
    a.angle((0, 0), (0, -1), seat, label="\\theta_0", r=26)
    a.caption = "a swing"

    f = ph.Frame(b, (0, 90), (0.98, 1.22), box=(0, 0, 6.6, 4.4))
    f.axes("\\theta_0", "T/T_0", xticks=[0, 30, 60, 90],
           xticklabels=["0^\\circ", "30^\\circ", "60^\\circ", "90^\\circ"],
           yticks=[1.0, 1.05, 1.1, 1.15, 1.2], yticklabels=["1.00", "1.05", "1.10", "1.15", "1.20"])
    b.segment(f(0, 1), f(90, 1), color="ink", width=style.VECTOR, dash="dashed")
    b.label(f(75, 1), "T = T_0", pos="below", gap=3)
    f.curve(ratio, 0, 90, color="ink")
    r90 = ratio(90)
    f.point(90, r90, color="accent", r=2.4)
    b.label(f(90, r90), f"{r90:.2f}", pos="right", color="accent", gap=3)
    b.text(f(86, 1.192), "18 percent longer", pos="left", color="accent")
    b.text(f(52, ratio(52)), "exact", pos="above left", gap=3)
    b.caption = "the period against the amplitude"
