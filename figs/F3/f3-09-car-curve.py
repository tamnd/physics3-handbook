"""F3, Chapter 9, fig:crv-car-curve. A car that speeds up on a curve of radius 50 m (ex:crv-car).

(a) The road is an arc of the circle of radius R = 50 m round the centre C, drawn at 1/25 of the size; the car is at
phi = 70 degrees and drives counterclockwise. Its velocity v = 12.0 m/s along the road (ink, drawn
outside the road so that it does not hide a_phi), and its acceleration
from eq:crv-polar-acceleration: a_r = -v^2/R = -2.88 m/s^2 toward C and a_phi = 1.50 m/s^2 along the road (ink), with
the sum of size 3.25 m/s^2 at 27.5 degrees from the direction to C (asserted), in the accent, at the scale 0.25 per
m/s^2. (b) The two parts and the size of the acceleration against the speed from 0 to 20 m/s, at the steady
a_phi = 1.5 m/s^2: v^2/R (ink), 1.5 (muted, dashed) and sqrt((v^2/R)^2 + 1.5^2) (accent); the speed of the example
is dotted.
"""

import math

import numpy as np
from _f3_09 import phat, polar, rhat

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, V, AT = 50.0, 12.0, 1.5
AR = V * V / R
A = math.hypot(AR, AT)
assert round(AR, 2) == 2.88 and round(A, 2) == 3.25 and round(math.degrees(math.atan2(AT, AR)), 1) == 27.5
S, P, K = 1 / 25, 70.0, 0.25

ALT = ("(a) Part of a circular road seen from above, with its centre C and the radius R of 50 metres drawn dashed. "
       "Outside the road an arrow v shows the velocity of the car, along the road. From the car an arrow a r points "
       "toward the centre and a shorter arrow a phi points forward along the road; their sum, the whole acceleration"
       " a, points inward and a little forward. (b) A graph of acceleration against speed from 0 to 20 metres per "
       "second. The part toward the centre, v squared over R, grows as a parabola; the part along the road stays "
       "flat at 1.5; the size of the sum starts at 1.5 and then follows the parabola, a little above it. A dotted "
       "line marks 12 metres per second.")


@figure("f3-09-car-curve", size=(FULL, 2.25), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def car_curve(a, b):
    a.view(-0.3, 2.35, -0.25, 2.45)
    t = np.linspace(40, 100, 61)
    for w in (-0.09, 0.09):
        a.path(np.array([polar(R * S + w, x) for x in t]), color="muted", width=style.CTRL)
    a.point((0, 0), r=1.5, label="C", pos="below")
    q = polar(R * S, P)
    a.segment((0, 0), q, color="muted", width=style.CONSTR, dash="dashed")
    a.label(polar(R * S * 0.3, P), "R", pos="right", gap=2)
    a.rounded_rect(q[0] - 0.07, q[1] - 0.07, q[0] + 0.07, q[1] + 0.07, 0.03, color="ink", width=style.VECTOR)
    o = q + 0.25 * rhat(P)
    a.arrow(o, o + 0.06 * V * phat(P), color="ink", width=style.VECTOR)
    a.label(o + 0.06 * V * phat(P), "\\mathbf{v}", pos="left", gap=2)
    ar, ap = -K * AR * rhat(P), K * AT * phat(P)
    a.arrow(q, q + ar, color="ink", width=style.VECTOR)
    a.arrow(q, q + ap, color="ink", width=style.VECTOR)
    a.segment(q + ar, q + ar + ap, color="muted", width=style.CONSTR, dash="dotted")
    a.segment(q + ap, q + ar + ap, color="muted", width=style.CONSTR, dash="dotted")
    a.arrow(q, q + ar + ap, color="accent", width=style.CURVE)
    a.label(q + ar, "a_r", pos="right", gap=2)
    a.label(q + ap, "a_\\varphi", pos="above", gap=2)
    a.label(q + ar + ap, "\\mathbf{a}", pos="left", color="accent", gap=2)
    a.caption = "on the curve"

    f = ph.Frame(b, (0, 20), (0, 8.5), box=(0, 0, 2.6, 1.6))
    f.axes("v", "a", "m/s", "m/s^2", xticks=[0, 5, 10, 15, 20], yticks=[0, 2, 4, 6, 8], grid=False)
    b.segment(f(V, 0), f(V, 8.5), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda v: v * v / R, 0, 20, color="ink", width=style.VECTOR)
    f.curve(lambda v: AT + 0 * v, 0, 20, color="muted", width=style.VECTOR, dash="dashed")
    f.curve(lambda v: math.hypot(v * v / R, AT), 0, 20, color="accent")
    f.point(V, A, r=1.8, color="accent")
    b.label(f(9.0, 3.9), "|\\mathbf{a}|", pos="center", color="accent")
    b.label(f(17.5, 4.3), "a_r", pos="center")
    b.label(f(17.5, 0.75), "a_\\varphi", pos="center")
    b.caption = "against the speed"
