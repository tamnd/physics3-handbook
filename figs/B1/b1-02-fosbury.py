"""B1, Chapter 2, fig:jmp-fosbury. A model of a body in the Fosbury flop, not a measurement: a uniform body of length
l = 1.8 m bent into an arc of a circle through the angle 2 alpha, with the top of the arc over the bar. The arc has
the radius R = l/(2 alpha), and its centre of mass lies on the line of symmetry at R sin(alpha)/alpha from the centre
of the circle, so it is delta = R (1 - sin(alpha)/alpha) below the top of the arc. Left: the body at alpha = 1.0 rad,
the line of its back 0.08 m above the bar (a model value for half the thickness of the body). Right: delta against
alpha. A real body is heavier at the trunk than at the legs and does not lie on the bar all at once, so the model
gives an upper limit of delta. The asserts check the numbers of the text."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ELL, ALPHA, BACK = 1.8, 1.0, 0.08


def delta(a):
    r = ELL / (2 * a)
    return r * (1 - math.sin(a) / a)


for a, want in ((0.6, 0.088), (1.0, 0.143), (1.2, 0.167)):
    assert abs(delta(a) - want) < 0.0005, (a, delta(a))
R = ELL / (2 * ALPHA)
TOP = BACK                                         # the top of the arc above the bar at (0, 0)
CM = (0.0, TOP - delta(ALPHA))
assert CM[1] < 0                                   # the centre of mass passes under the bar
ARC = [(R * math.cos(math.pi / 2 + ALPHA * k / 40), TOP - R + R * math.sin(math.pi / 2 + ALPHA * k / 40))
       for k in range(-40, 41)]

ALT = ("Left: a drawing of a body bent backward into an arc over a bar seen end-on, with the head at the right end of "
       "the arc. The top of the arc lies a little above the bar, which an upright holds. A centre-of-mass sign sits "
       "inside the arc, below the bar, "
       "and the gap between it and a dashed line through the top of the arc is marked delta. Right: a graph of delta "
       "in metres, from 0 to 0.2, against the half angle alpha of the arc in radians, from 0 to 1.4: a rising curve "
       "through a dot at alpha 1.0 and delta 0.143.")


@figure("b1-02-fosbury", size=(5.2, 2.2), alt=ALT)
def fosbury(c):
    S = 2.0                                                  # the body is drawn at twice the scale of the plot
    def P(x, y):
        return (S * x, S * y)
    c.segment(P(0, -0.42), P(0, CM[1] - 0.04), color="muted")   # the upright, behind the bar
    c.text(P(0.03, -0.42), "upright", pos="right")
    c.curve([P(*q) for q in ARC], color="series1", width=2.4)
    c.circle(P(*ARC[0]), 0.08 * S, color="ink", fill="white")   # the head
    c.circle(P(0, 0), 0.02 * S, color="ink", fill="ink")        # the bar, seen end-on
    c.segment(P(-0.45, TOP), P(0.45, TOP), color="muted", dash="dashed")
    ph.cm_mark(c, P(*CM), r=0.025 * S)
    ph.dimension(c, P(0.32, TOP), P(0.32, CM[1]), r"\delta")
    c.segment(P(0.32, CM[1]), P(0.04, CM[1]), color="muted", dash="dotted")
    f = ph.Frame(c, (0, 1.4), (0, 0.2), box=(2.3, -0.8, 4.3, 0.45))
    f.axes("\\alpha", "\\delta", "rad", "m", xticks=[0, 0.4, 0.8, 1.2], yticks=[0, 0.1, 0.2], over=0.15)
    f.curve(lambda a: delta(a) if a > 1e-3 else 0.0, 0, 1.4, color="series1")
    f.point(ALPHA, delta(ALPHA), color="series1", r=2.4)
