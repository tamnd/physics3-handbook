"""A1, Chapter 2, fig:ems-small-angle. The small-angle rule: a body of diameter D at the distance d covers the angle
theta, and for a small angle the chord D and the arc d theta of the circle of radius d are nearly equal, so
theta = D/d in radians (eq:ems-small-angle).

The drawing opens the angle to 36 degrees so that it can be seen, and is not to scale. The program checks the
numbers of the text: 2 arctan(D/2d) is less than D/d by the fraction theta^2/12, 7 parts in a million for the Sun
or the Moon (theta = 0.009 rad) and under 1 percent for 10 degrees.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style, tint


def excess(theta: float) -> float:
    """The fraction by which D/d = theta overestimates the exact angle 2 arctan(D/2d)."""
    return theta / (2 * math.atan(theta / 2)) - 1


assert abs(excess(0.009) / (0.009 ** 2 / 12) - 1) < 1e-3 and round(excess(0.009) * 1e6) == 7
assert excess(math.radians(10)) < 0.01
assert 107 < 1 / 0.0093 < 108                       # the diameter is about 1/107 of the distance

TH = math.radians(36.0)        # the angle of the drawing
d = 3.0
A = d * np.array([math.cos(TH / 2), math.sin(TH / 2)])
B = d * np.array([math.cos(TH / 2), -math.sin(TH / 2)])
O = np.zeros(2)
# the chord is shorter than the arc by about theta^2/24 of it: 1.6 percent at 36 degrees, so the two are near
assert 0 < (d * TH - np.linalg.norm(A - B)) / (d * TH) < TH ** 2 / 24 * 1.01

ALT = ("An eye at the left looks at a body of diameter D, drawn as an upright bar, at the distance d. Two lines from "
       "the eye to the ends of the bar make the angle theta. An arc of the circle of radius d about the eye joins "
       "the same two ends; its length is d theta. The straight bar D and the arc d theta are nearly equal, so theta "
       "is D divided by d in radians. The angle is drawn large, at 36 degrees, and the drawing is not to scale.")


@figure("a1-02-small-angle", size=(WIDE, 2.5), alt=ALT)
def small_angle(c):
    # the circle of radius d about the eye, grey and dashed beyond the angle
    c.arc(O, d, -32, -18, color="muted", width=style.CONSTR, dash="dashed")
    c.arc(O, d, 18, 32, color="muted", width=style.CONSTR, dash="dashed")
    # the two lines of sight and the axis
    c.segment(O, A * 1.08, color="ink", width=style.VECTOR)
    c.segment(O, B * 1.08, color="ink", width=style.VECTOR)
    c.segment(O, (d * math.cos(TH / 2), 0), color="muted", width=style.CONSTR, dash="dashed")
    # the body: an upright bar of diameter D, and the arc d theta
    c.path([A, B], color=tint("muted", 0.35), width=4.0)
    c.arc(O, d, -18, 18, color="accent", width=style.CURVE)
    c.angle(O, B, A, r=26)
    c.label((0.78, 0), r"\theta", pos="center", halo=True)
    c.label((A + B) / 2 + (0, 0.28), "D", pos="left", gap=4, halo=True)
    c.label((d, 0.28), r"d\theta", pos="right", gap=3, color="accent", halo=True)
    c.label(0.5 * B, "d", pos="below left", gap=2.5)
    c.point(O, r=2.0)
    c.text(O, "eye", pos="left", gap=3)
    c.text(A, "body", pos="above left", gap=3)
    k.not_to_scale(c, (1.6, -1.25))
