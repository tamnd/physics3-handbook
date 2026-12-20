"""M2, Chapter 1, fig:sho-force-curves. Three restoring forces, each divided by its slope at zero.

A steel spring follows Hooke's law, F/k = -x. The rubber band is drawn from the model F/k = -(x + 0.4 x^3), a band
that gets stiffer as it is stretched further; the model shows the shape, it is not a fit to a band. The pendulum has
F/(mg) = -sin(theta), with theta in radians on the same axis. The dashed line is the common tangent -x at zero.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XM = 1.6
ALT = ("A graph of the restoring force, divided by its slope at zero, against the displacement from minus 1.6 to 1.6. "
       "A dashed straight line through the origin falls from upper left to lower right. The steel spring lies on it "
       "everywhere. The rubber band leaves it outward: its curve is steeper at both ends. The pendulum leaves it "
       "inward: its curve, minus the sine, bends back toward the axis at both ends.")


@figure("m2-01-force-curves", size=(FULL, 2.6), alt=ALT)
def force_curves(c):
    f = ph.Frame(c, (-XM, XM), (-2.2, 2.2), box=(0, 0, 6.4, 3.4))
    f.axes("x", "F/k", xticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5], yticks=[-2, -1, 0, 1, 2], xat=0, yat=0)
    f.curve(lambda x: -x, -XM, XM, color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda x: -x, -1.2, 1.2, color="series1")
    f.curve(lambda x: -(x + 0.4 * x ** 3), -1.25, 1.25, color="series2", dash="dashed")
    f.curve(lambda x: -math.sin(x), -XM, XM, color="series3", dash="dotted")
    c.text(f(-1.25, 2.1), "rubber band", pos="left", color="series2")
    c.text(f(-1.25, 1.2), "steel spring", pos="left", color="series1")
    c.text(f(1.6, -0.95), "pendulum", pos="right", color="series3")
