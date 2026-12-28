"""F5, Chapter 5, fig:qdr-rules. The trapezoid rule and Simpson's rule for the integral of sin over [0, pi], 4 panels.

(a) sin in ink, the chord over each panel in accent, and the gaps between the chords and the curve shaded: their area
is the error of the trapezoid rule, trapezoid of _f5_05 less 2 = -0.104, as in ExampleTrapezoid of examples/F5/quad.
(b) sin in ink and, dashed in accent, the parabola through the three points of each pair of panels; the error of
Simpson's rule is simpson of _f5_05 less 2 = +0.0046. The dots are the five values of sin that both rules use.
"""

import math

from _f5_05 import simpson, trapezoid

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 4
H = math.pi / N
XK = [k * H for k in range(N + 1)]
YK = [math.sin(x) for x in XK]
assert f"{trapezoid(math.sin, 0, math.pi, N) - 2:.3f}" == "-0.104"
assert f"{simpson(math.sin, 0, math.pi, N) - 2:.4f}" == "0.0046"


def parabola(i):
    """The parabola through the points 2i, 2i+1 and 2i+2, in the Lagrange form."""
    x0, x1, x2 = XK[2 * i:2 * i + 3]
    y0, y1, y2 = YK[2 * i:2 * i + 3]

    def p(x):
        return (y0 * (x - x1) * (x - x2) / ((x0 - x1) * (x0 - x2)) + y1 * (x - x0) * (x - x2) / ((x1 - x0) * (x1 - x2))
                + y2 * (x - x0) * (x - x1) / ((x2 - x0) * (x2 - x1)))
    return p


ALT = ("Two graphs of y against x from 0 to pi, with y from 0 to 1. Each shows the black arch of sin x and five dots "
       "on it at x = 0, pi/4, pi/2, 3pi/4 and pi. Left: accent straight chords join neighbouring dots, and the thin "
       "slivers between the chords and the arch are shaded. Right: two dashed accent parabolas, each through three "
       "dots, lie almost on the arch.")


def frame(c):
    g = ph.Frame(c, (0, 3.3), (0, 1.12), box=(0, 0, 2.3, 1.6))
    g.axes("x", "y", "", "", xticks=[0, math.pi / 2, math.pi], yticks=[0, 1], grid=False,
           xticklabels=["0", "\\pi/2", "\\pi"])
    return g


@figure("f5-05-rules", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def rules(a, b):
    g = frame(a)
    for k in range(N):
        arch = g.fn(math.sin, XK[k], XK[k + 1], n=40)
        a.region(list(arch), color="accent", k=style.REGION_STRONG)
        g.curve(([XK[k], XK[k + 1]], [YK[k], YK[k + 1]]), color="accent", width=style.VECTOR)
    g.curve(math.sin, 0, math.pi, color="ink")
    for x, y in zip(XK, YK):
        g.point(x, y, r=1.8)
    a.text(g(math.pi / 2, 0.45), "trapezoid", pos="center")
    a.caption = "chords"
    h = frame(b)
    h.curve(math.sin, 0, math.pi, color="ink")
    for i in range(N // 2):
        h.curve(parabola(i), XK[2 * i], XK[2 * i + 2], color="accent", width=style.VECTOR, dash="dashed")
    for x, y in zip(XK, YK):
        h.point(x, y, r=1.8)
    b.text(h(math.pi / 2, 0.45), "Simpson", pos="center")
    b.caption = "parabolas"
