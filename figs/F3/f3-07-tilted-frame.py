"""F3, Chapter 7, fig:lsi-tilted-frame. A frame at three angles in a uniform flow, seen from above, and the flux.

The flow goes to the right; the frame, of width a in this view, is turned so that its normal makes the angle theta =
0, 50 and 80 degrees with the flow. The lines of the flow that just touch its two edges mark the width that the flow
sees, a cos(theta): 1, 0.643 and 0.174 times a (asserted). (d) The flux Phi = v A cos(theta) over its value face on,
against theta, with the three frames as dots.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ANGLES = (0, 50, 80)
assert [round(math.cos(math.radians(t)), 3) for t in ANGLES] == [1.0, 0.643, 0.174]

ALT = ("Three small drawings and a graph. In each drawing the flow goes from left to right as thin lines, and a "
       "frame seen edge on is a short thick segment with its normal arrow. In the first the frame stands across the "
       "flow; in the second it is turned by 50 degrees, and in the third by 80 degrees. Two dashed lines of the flow "
       "touch the ends of the frame and mark the width that the flow sees, which gets smaller as the frame turns. The "
       "graph shows the flux over its face-on value as cos theta, from 1 at 0 degrees down to 0 at 90 degrees, with "
       "dots at 0, 50 and 80 degrees.")


def frame(c, theta):
    t = math.radians(theta)
    u = np.array([-math.sin(t), math.cos(t)])
    p, q = -0.5 * u, 0.5 * u
    c.view(-0.9, 0.9, -0.85, 0.85)
    for y in np.arange(-0.7, 0.71, 0.2):
        c.path([(-0.85, y), (0.85, y)], color="light", width=style.CONSTR)
    c.path([(-0.85, 0.7), (-0.55, 0.7)], color="ink", width=style.VECTOR, arrow="->")
    for e in (p, q):
        c.path([(-0.85, e[1]), (0.85, e[1])], color="muted", width=style.CONSTR, dash="dashed")
    c.path([p, q], color="ink", width=2.0)
    n = np.array([math.cos(t), math.sin(t)])
    c.path([(0, 0), 0.4 * n], color="accent", width=style.VECTOR, arrow="->")
    if theta:
        c.angle((0, 0), (1, 0), n, r"\theta", r=10)
    c.caption = rf"$\theta = {theta}^\circ$"


@figure("f3-07-tilted-frame", size=(FULL, 1.6), panels=4, ratios=(0.8, 0.8, 0.8, 1.35), share=False, alt=ALT)
def tilted(a, b, c, d):
    for cv, th in zip((a, b, c), ANGLES):
        frame(cv, th)
    f = ph.Frame(d, (0, 90), (0, 1.0), box=(0, 0, 1.9, 1.2))
    f.axes(r"\theta", "", r"{}^\circ", "", xticks=[0, 30, 60, 90], yticks=[0, 0.5, 1])
    f.curve(lambda t: math.cos(math.radians(t)), 0, 90, color="accent", width=style.CURVE)
    for th in ANGLES:
        f.point(th, math.cos(math.radians(th)), color="ink")
    d.label(f(45, 0.95), r"\Phi/\Phi_0 = \cos\theta", pos="right", size="footnotesize")
    d.caption = "the flux"
