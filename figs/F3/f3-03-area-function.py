"""F3, Chapter 3, fig:itg-area-function. The area function W(x) of the spring and its slope.

(a) F = k x with k = 200 N/m, the area from 0 to x = 0.06 m, and one more strip from x to x + dx. (b) W(x) = k x^2/2
from 0 to 0.10 m (1.00 J at the end, asserted), with its tangent at x = 0.06 m, whose slope is F(0.06) = 12 N.
"""

from _f3_03 import K, X1

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XA, DX = 0.06, 0.008
assert abs(K * X1 ** 2 / 2 - 1.0) < 1e-12 and abs(K * XA - 12.0) < 1e-12

ALT = ("Two graphs. (a) The force F against x: a straight line from the origin. The area under it from 0 to a point "
       "x is shaded and labelled W of x. Next to it a thin strip of width d x, shaded darker, reaches up to the line "
       "and is labelled F of x d x. (b) The area W against the end point x: a curve that starts flat at the origin "
       "and bends up, as x squared. At the same x as in (a) a short straight line touches the curve, labelled with "
       "the slope F of x.")


@figure("f3-03-area-function", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def area(a, b):
    f = ph.Frame(a, (0, X1), (0, 20), box=(0, 0, 2.2, 1.6))
    f.axes("x", "F", "", "", xticks=[0, XA, XA + DX], yticks=[], xticklabels=["0", "x", ""], grid=False)
    a.region([f(0, 0), f(XA, 0), f(XA, K * XA)])
    a.region([f(XA, 0), f(XA + DX, 0), f(XA + DX, K * (XA + DX)), f(XA, K * XA)], k=style.REGION_STRONG)
    f.curve(lambda x: K * x, 0, X1)
    a.label(f(0.042, 3.0), "W(x)")
    a.label(f(XA + DX, K * (XA + DX) / 2), "F(x)\\,\\mathrm{d}x", pos="right")
    a.caption = "the area under the line"

    g = ph.Frame(b, (0, X1), (0, 1.1), box=(0, 0, 2.2, 1.6))
    g.axes("x", "W", "", "", xticks=[0, XA], yticks=[], xticklabels=["0", "x"], grid=False)
    g.curve(lambda x: K * x * x / 2, 0, X1, label="W = \\frac{kx^2}{2}", at=0.97, pos="left")
    w0, s = K * XA ** 2 / 2, K * XA
    b.segment(g(XA - 0.025, w0 - 0.025 * s), g(XA + 0.025, w0 + 0.025 * s), color="ink", width=style.VECTOR)
    g.point(XA, w0)
    b.label(g(XA + 0.012, w0 + 0.012 * s), "\\text{slope } F(x)", pos="below right")
    b.helper(g(XA, 0), g(XA, w0))
    b.caption = "the area function"
