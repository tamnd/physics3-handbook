"""F5, Chapter 4, fig:drv-secants. The three difference quotients of sin at x = 1 with h = 0.7, as secants.

The curve is sin on [-0.1, 2.35]. The accent line is the tangent at 1, of slope cos 1 = 0.540. The dashed line is
the forward secant through x and x + h, of slope 0.215; the dotted line is the backward secant through x - h and x,
of slope 0.780; the solid ink line is the central secant through x - h and x + h, of slope 0.497. Each line is drawn
for x from -0.1 to 2.3, cut at the top of the panel.
"""

import math

from _f5_04 import backward, central, forward

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X, H = 1.0, 0.7
Y0, Y1 = -0.2, 1.6
SLOPES = {"tangent": math.cos(X), "forward": forward(math.sin, X, H), "backward": backward(math.sin, X, H),
          "central": central(math.sin, X, H)}
assert [round(s, 3) for s in SLOPES.values()] == [0.540, 0.215, 0.780, 0.497]

ALT = ("A graph of a curve that rises and bends over, with three dots on it, above the marks x minus h, x and x plus "
       "h on the horizontal axis. Four straight lines cross near the middle dot. A solid accent line touches the "
       "curve at the middle dot, labelled tangent. A solid black line, labelled central, joins the outer two dots "
       "and runs nearly parallel to the tangent, a little below it. A dashed line, labelled forward, joins the middle "
       "and the right dot and is less steep than the tangent. A dotted line, labelled backward, joins the left and "
       "the middle dot and is steeper than the tangent.")


def line(g, c, x0, y0, s, color, dash, label, pos):
    """The line through (x0, y0) of slope s, from x = -0.1 to 2.3, cut at the top of the panel, with a label at its
    right end."""
    xa, xb = -0.1, 2.3
    if y0 + s * (xb - x0) > Y1:
        xb = x0 + (Y1 - y0) / s
    c.segment(g(xa, y0 + s * (xa - x0)), g(xb, y0 + s * (xb - x0)), color=color, width=style.CURVE, dash=dash)
    c.text(g(xb, y0 + s * (xb - x0)), label, pos=pos, color=color)


@figure("f5-04-secants", size=(FULL, 2.4), aspect="auto", alt=ALT)
def secants(c):
    g = ph.Frame(c, (-0.2, 2.45), (Y0, Y1), box=(0, 0, 3.6, 2.0))
    g.axes("x", "f", "", "", xticks=[], yticks=[], grid=False, xat=Y0, yat=-0.2)
    g.curve(math.sin, -0.1, 2.35, color="ink", width=style.CURVE)
    line(g, c, X, math.sin(X), SLOPES["tangent"], "accent", None, "tangent", "right")
    line(g, c, X - H, math.sin(X - H), SLOPES["central"], "ink", None, "central", "right")
    line(g, c, X, math.sin(X), SLOPES["forward"], "ink", "dashed", "forward", "right")
    line(g, c, X - H, math.sin(X - H), SLOPES["backward"], "ink", "dotted", "backward", "above")
    for x, name in ((X - H, "x - h"), (X, "x"), (X + H, "x + h")):
        g.point(x, math.sin(x), r=1.8)
        c.segment(g(x, Y0), g(x, math.sin(x)), color="ink", width=style.CONSTR, dash="dotted")
        c.label(g(x, Y0), name, pos="below")
