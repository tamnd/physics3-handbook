"""Q1, Chapter 6, fig:rth-b-theta. The impact parameter against the angle of turn, eq:rth-impact, in units of the
distance of closest approach: b/d = (1/2) cot(theta/2). The dot marks 90 degrees at b = d/2."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A plot of the impact parameter b over d, from 0 to 4, against the angle theta, from 0 to 180 degrees. A curve "
       "comes down steeply from the top left, passes through 1.87 at 30 degrees and 0.5 at 90 degrees, marked by a "
       "dot with dotted lines to both axes, and reaches 0 at 180 degrees.")


def bd(t: float) -> float:
    return 0.5 / math.tan(math.radians(t) / 2)


T0 = 2 * math.degrees(math.atan(1 / 8))         # where b/d = 4
assert f"{bd(30):.2f}" == "1.87" and f"{bd(90):.2f}" == "0.50"


@figure("q1-06-b-theta", size=(WIDE, 2.4), alt=ALT)
def b_theta(c):
    g = ph.Frame(c, (0, 180), (0, 4), box=(0, 0, 5.0, 2.7))
    g.axes(r"\theta\;(^\circ)", "b/d", xticks=[0, 30, 60, 90, 120, 150, 180], yticks=[0, 1, 2, 3, 4])
    g.curve(bd, T0, 180, n=300)
    c.segment(g(90, 0), g(90, 0.5), color="ink", width=style.CTRL, dash="dotted")
    c.segment(g(0, 0.5), g(90, 0.5), color="ink", width=style.CTRL, dash="dotted")
    g.point(90, 0.5, r=2.2)
