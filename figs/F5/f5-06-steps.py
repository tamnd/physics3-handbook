"""F5, Chapter 6, fig:ode-steps. The adaptive step of RK4 round one orbit of Encke about the Sun by itself.

From adaptive_orbit of _f5_06, which repeats ExampleSolver with the tolerance 1e-10: 250 steps kept and 2 lost.
(a) The exact ellipse with a = 2.2182116 au and e = 0.8470858 (thin ink), the Sun, and an accent dot at the end of
each step. (b) The length of each step in days against the time from perihelion at its start, on a base-10 logarithmic
scale, for the 249 steps before the last, which is cut short to end at the period. The dashed line is the fixed step
P/14200 = 0.0850 days of ex:ode-step-tolerance.
"""

import math

from _f5_06 import PERIOD, adaptive_orbit

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS, YS, HS, LOST = adaptive_orbit(1e-10)
assert len(HS) == 250 and LOST == 2
assert f"{min(HS[:-1]):.3f}" == "0.374" and f"{max(HS[:-1]):.2f}" == "28.41"
FIXED = PERIOD / 14200
assert f"{FIXED:.4f}" == "0.0850"
A, E = 2.2182116, 0.8470858

ALT = ("Two panels. Left: axes x and y in au through the Sun, a dot at the origin, and a thin black ellipse from "
       "0.34 au right of the Sun to about 4.1 au on the left. Small accent dots mark the ellipse; near the Sun they "
       "crowd so close that they merge into a line, and at the left end they lie apart. Right: the length of the "
       "step in days on a logarithmic scale with ticks at 1/10, 1 and 10, against the time from perihelion in days "
       "from 0 to 1200. Accent dots rise steeply from about 0.4 at 0 to about 3.6 at 100 days and 14 at 400 days, "
       "peak near 28 at about 600 days, and fall in mirror image to about 0.4 near 1200. A dashed horizontal line "
       "lies at about 0.085, below all the dots, and is labelled fixed step.")


@figure("f5-06-steps", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def steps(a, b):
    g = ph.Frame(a, (-4.5, 0.8), (-1.5, 1.5), box=(0, 0, 2.4, 2.4 * 3.0 / 5.3))
    g.axes("x", "y", "au", "au", xticks=[-3, -2, -1], yticks=[-1, 1], grid=False, xat=0, yat=0)
    c0, bb = A * (1 - E) - A, A * math.sqrt(1 - E * E)
    g.curve(([c0 + A * math.cos(2 * math.pi * k / 400) for k in range(401)],
             [bb * math.sin(2 * math.pi * k / 400) for k in range(401)]), color="ink", width=style.CONSTR)
    g.point(0, 0, r=1.8)
    for y in YS[1:]:
        g.point(y[0], y[1], r=0.7, color="accent")
    a.caption = "the steps"
    h = ph.Frame(b, (0, 1300), (-1.4, 1.75), box=(0, 0, 2.3, 1.7))
    h.axes("t", "h", "d", "d", xticks=[0, 400, 800, 1200], yticks=[-1, 0, 1],
           yticklabels=["\\tfrac{1}{10}", "1", "10"], grid=False)
    for t, s in zip(TS[:-2], HS[:-1]):
        h.point(t, math.log10(s), r=1.0, color="accent")
    h.curve(([0, 1250], [math.log10(FIXED)] * 2), color="ink", width=style.CTRL, dash="dashed")
    b.text(h(1250, math.log10(FIXED)), "fixed step", pos="above left")
    b.caption = "the length of the step"
