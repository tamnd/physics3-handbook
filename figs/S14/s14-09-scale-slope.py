"""S14, Chapter 9, fig:wgt-scale-slope (sec:wgt-scales). A person stands still on a bathroom scale. (a) On a level floor:
the free-body diagram has the normal force of the scale up and the weight down, of equal length. (b) On a slope of
20 degrees (the angle is not marked and the text gives no number): the normal force of the scale is perpendicular to
the slope, F cos 20 = 0.94 F long; the friction of the scale on the shoes points up the slope, F sin 20 = 0.34 F long;
the three arrows of (b) close a triangle, so the net force is zero. All arrows to one scale (F for the weight).
"""

import math

import numpy as np

from _s14_09a import bath_scale

from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 0.55                      # the length of the weight
TILT = 20.0                   # degrees, the slope of (b)
D = 0.05                      # the dot of each free-body diagram

ALT = ("Two panels. (a) A person on a bathroom scale on a level floor. Beside it a dot with an arrow up, marked normal "
       "force of the scale, and an arrow down of the same length, marked weight. (b) A person stands upright on a "
       "bathroom scale that lies on a slope rising to the right. Beside it a dot with three arrows: one down, marked "
       "weight; one up and to the left, perpendicular to the slope and a little shorter than the weight, marked normal "
       "force of the scale; and a short one up the slope, to the right, marked friction of the scale.")


def dot(c, p):
    c.circle(tuple(p), D, color="ink", width=style.CTRL, fill="muted!45")


@figure("s14-09-scale-slope", size=(5.3, 2.1), panels=2, ratios=(1.0, 1.25), alt=ALT)
def scale_slope(a, b):
    a.caption = "on a level floor"
    ph.ground(a, -0.4, 0.4, 0.0)
    top = bath_scale(a, (0.0, 0.0))
    ph.person(a, tuple(top), h=1.0, arm=-70.0)
    p = np.array([0.7, 0.6])
    dot(a, p)
    ph.force(a, p + (0.0, D), (0.0, F), kind="normal")
    ph.force(a, p - (0.0, D), (0.0, -F), kind="weight")
    a.text(tuple(p + (0.0, D + F / 2)), "normal force of the scale", pos="right", gap=4, color="series3")
    a.text(tuple(p - (0.0, D + F / 2)), "weight", pos="right", gap=4, color="series1")

    b.caption = "on a slope"
    s = ph.incline(b, foot=(-0.75, 0.0), base=1.4, angle=TILT, label=None)
    sc = ph.block_on(b, s, 0.75, w=0.42, h=0.07)
    feet = s.at(0.75, 0.07)
    ph.person(b, tuple(feet), h=1.0, arm=-70.0)
    p = np.array([1.2, 0.75])
    dot(b, p)
    t = math.radians(TILT)
    n, u = np.asarray(s.n, float), np.asarray(s.u, float)
    tipn = ph.force(b, p + D * n, F * math.cos(t) * n, kind="normal")
    ph.force(b, p + D * u, F * math.sin(t) * u, kind="friction")
    ph.force(b, p - (0.0, D), (0.0, -F), kind="weight")
    b.text(tuple(tipn), "normal force of the scale", pos="above right", gap=3, color="series3")
    b.text(tuple(p + (D + F * math.sin(t)) * u), "friction of the scale", pos="right", gap=4, color="series2")
    b.text(tuple(p - (0.0, D + F / 2)), "weight", pos="right", gap=4, color="series1")
