"""F3, Chapter 11, fig:eig-turn-or-stay. How much A = [[2, 1], [1, 2]] turns and stretches each unit vector.

For the unit vector v at the angle theta, (a) the turn, the angle of A v less theta, in degrees, and (b) the stretch
|A v|, for theta from 0 to 180 degrees. The turn is +26.6 degrees at 0 (the vector (1, 0) goes to (2, 1)), -26.6 at 90,
zero at 45 and 135 (asserted), and at most 30 degrees in size, where sin(turn) = (3 - 1)/(3 + 1) (asserted). The stretch is
sqrt(5 + 4 sin 2 theta): 3 at 45 degrees, the largest, and 1 at 135, the smallest (asserted). Accent dots mark the
two special directions.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = np.array([[2.0, 1.0], [1.0, 2.0]])
TH = np.linspace(0, 180, 721)


def image(t):
    return A @ np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])


def turn(t):
    w = image(t)
    d = math.degrees(math.atan2(w[1], w[0])) - t
    return (d + 180) % 360 - 180


def stretch(t):
    return float(np.linalg.norm(image(t)))


TURN = np.array([turn(t) for t in TH])
STRETCH = np.array([stretch(t) for t in TH])
assert round(turn(0), 1) == 26.6 and round(turn(90), 1) == -26.6
assert abs(turn(45)) < 1e-9 and abs(turn(135)) < 1e-9
assert np.abs(TURN).max() <= 30.0 + 1e-9 and abs(np.abs(TURN).max() - 30.0) < 0.01
assert abs(stretch(45) - 3) < 1e-12 and abs(stretch(135) - 1) < 1e-12
assert abs(STRETCH.max() - 3) < 1e-9 and abs(STRETCH.min() - 1) < 1e-9

ALT = ("Two graphs against the angle of a unit vector from 0 to 180 degrees. (a) The angle by which the map turns "
       "the vector: plus 27 degrees at 0, falling through zero at 45 degrees to its lowest, minus 30, near 105 "
       "degrees, rising through zero at 135 degrees to plus 30 near 165 and back to plus 27 at 180. Accent dots mark the two zeros. (b) The length of the "
       "image: 3 at 45 degrees, the largest, and 1 at 135 degrees, the smallest, with accent dots at both.")


@figure("f3-11-turn-or-stay", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def turn_or_stay(a, b):
    f = ph.Frame(a, (0, 180), (-30, 30), box=(0, 0, 3.6, 2.4))
    f.axes(r"\theta", "", xticks=[0, 45, 90, 135, 180], yticks=[-30, -15, 0, 15, 30], over=0.25, xat=-30)
    a.label(f(0, 30) + (0, 0.25), r"\mathrm{turn}\;(^\circ)", pos="right", gap=4)
    a.path([f(0, 0), f(180, 0)], color="muted", width=style.CONSTR)
    f.curve((TH, TURN), color="ink", width=style.CURVE)
    for t in (45, 135):
        f.point(t, 0, color="accent", r=2.4)
    a.caption = "the turn"

    g = ph.Frame(b, (0, 180), (0, 3.5), box=(0, 0, 3.6, 2.4))
    g.axes(r"\theta", r"|\mathsf{A}\mathbf{v}|", xticks=[0, 45, 90, 135, 180], yticks=[0, 1, 2, 3], over=0.25)
    g.curve((TH, STRETCH), color="ink", width=style.CURVE)
    g.point(45, 3, color="accent", r=2.4)
    g.point(135, 1, color="accent", r=2.4)
    b.caption = "the stretch"
