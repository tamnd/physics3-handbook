"""Q1, Chapter 13, fig:sch-curvature. A stationary state in a potential energy that rises in a straight line. In
scaled units the equation eq:sch-curvature reads psi'' = (x - e) psi with the turning point at x = e = 0; its solution
that dies away on the right is the Airy function Ai(x). The program integrates it with Runge-Kutta steps from x = 6,
where Ai(x) = exp(-z)/(2 sqrt(pi) x^(1/4)) with z = (2/3) x^(3/2), down to x = -10, and checks the first zeros
-2.338 and -4.088 and the six zeros left of the turning point. U is drawn as 0.25 x, the level E at 0, and the wave
on the level with a height of its own.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph against the position. A straight line rising to the right is the potential energy U. A horizontal "
       "dashed line is the energy E; it crosses U at a point marked turning point, with a dotted vertical line. To the "
       "left of that point, labelled E greater than U, a solid wave oscillates; its crests get closer together and "
       "smaller towards the far left. To the right, labelled E less than U, the wave makes one last hump that falls "
       "smoothly to zero without crossing the axis.")


def airy(x0=6.0, x1=-10.0, n=16000):
    z = 2 / 3 * x0 ** 1.5
    y = math.exp(-z) / (2 * math.sqrt(math.pi) * x0 ** 0.25)
    dy = -y * (math.sqrt(x0) + 1 / (4 * x0))
    h = (x1 - x0) / n
    xs, ys = [x0], [y]

    def f(x, y, dy):
        return dy, x * y

    x = x0
    for _ in range(n):
        k1 = f(x, y, dy)
        k2 = f(x + h / 2, y + h / 2 * k1[0], dy + h / 2 * k1[1])
        k3 = f(x + h / 2, y + h / 2 * k2[0], dy + h / 2 * k2[1])
        k4 = f(x + h, y + h * k3[0], dy + h * k3[1])
        y += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        dy += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        x += h
        xs.append(x)
        ys.append(y)
    return xs[::-1], ys[::-1]


XS, YS = airy()
ZEROS = [XS[i] - YS[i] * (XS[i + 1] - XS[i]) / (YS[i + 1] - YS[i]) for i in range(len(XS) - 1)
         if YS[i] * YS[i + 1] < 0]
assert len(ZEROS) == 6 and abs(ZEROS[-1] + 2.338) < 2e-3 and abs(ZEROS[-2] + 4.088) < 2e-3
PEAK = max(abs(v) for v in YS)
assert abs(PEAK / 0.5357 - 1) < 0.01         # the start value is the leading term of the series
SCALE = 1.0 / PEAK


@figure("q1-13-curvature", size=(FULL, 2.4), alt=ALT)
def curvature(c):
    g = ph.Frame(c, (-10, 3), (-2.6, 1.4), box=(0, 0, 4.6, 1.9))
    g.axes("x", "", xticks=(), yticks=(), grid=False)
    g.curve(lambda x: 0.25 * x, -10, 3, color="ink", width=style.VECTOR, n=2)
    g.curve(lambda x: 0.0, -10, 3, color="muted", width=style.CTRL, dash="dashed", n=2)
    c.path([g(0, -2.6), g(0, 1.4)], color="muted", width=style.CTRL, dash="dotted")
    pts = [(x, SCALE * y) for x, y in zip(XS[::40], YS[::40], strict=True) if x <= 3.0]
    g.curve(([x for x, _ in pts], [y for _, y in pts]), color="accent", width=style.CURVE)
    c.label(g(2.6, 0.65), "U", pos="above left", size="footnotesize")
    c.label(g(3, 0), "E", pos="right", size="footnotesize")
    c.text(g(0, -2.3), "turning point", pos="right", size="footnotesize", gap=3)
    c.label(g(-6, 1.3), "E > U", pos="center", size="footnotesize")
    c.label(g(1.6, 1.3), "E < U", pos="center", size="footnotesize")
    c.label(g(-1.0, SCALE * PEAK), r"\psi", pos="above left", color="accent", size="footnotesize")
