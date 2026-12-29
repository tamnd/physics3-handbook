"""E2, Chapter 6, fig:fbk-margin. The loop of two poles of der:fbk-two-pole, L = 1/(i x (1 + i x/x_2)) with the
frequency x = f/f_u, for x_2 = f_2/f_u = 1/sqrt 2 (_e2_06.two_pole). Its size crosses 1 at x_x = 1/sqrt 2 as well, where
the phase is -90 - 45 = -135 degrees: the phase margin is 45 degrees, and the closed loop has Q = 2^(1/4) = 1.19
(eq:fbk-two-pole) and an overshoot of 23 %. Log scale from 0.01 to 10.
"""

import cmath
import math

from _e2_02 import log_ticks
from _e2_06 import margin, overshoot, two_pole

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F2 = 1 / math.sqrt(2)
FX, PM = margin(lambda x: two_pole(x, F2))
Q = 1 / math.sqrt(F2)
assert abs(FX - F2) < 1e-6 and abs(PM - 45) < 1e-4 and abs(Q - 1.19) < 0.005 and abs(overshoot(Q) - 0.233) < 0.001
NAMES = {-2: "0.01", -1: "0.1", 0: "1", 1: "10"}
LX, L2 = math.log10(FX), math.log10(F2)


def size(lg: float) -> float:
    return math.log10(abs(two_pole(10 ** lg, F2)))


def phase(lg: float) -> float:
    return math.degrees(cmath.phase(two_pole(10 ** lg, F2)))


ALT = ("Two graphs against the frequency in units of f u, on a logarithmic scale from 0.01 to 10. The first gives "
       "the size of the loop gain, also on a logarithmic scale from 0.01 to 100. It falls as a straight line, ten "
       "times for each decade, and above the second pole f 2 it bends to fall a hundred times for each decade; a "
       "dashed line continues the first slope. It crosses the level 1 at f x, 0.71. The second graph gives the phase "
       "of the loop gain, from minus 90 degrees at low frequencies down towards minus 180 degrees. A vertical line at "
       "f x meets the curve at minus 135 degrees, and an arrow from there down to minus 180 degrees is marked phi m "
       "equals 45 degrees.")


@figure("e2-06-margin", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def margin_fig(a, b):
    f = ph.Frame(a, (-2, 1), (-2, 2), box=(0, 0, 2.1, 1.5))
    f.axes("", "|L|", "", "", xticks=[], yticks=[-2, -1, 0, 1, 2], yticklabels=["0.01", "0.1", "1", "10", "100"],
           xat=-2)
    log_ticks(a, f, -2, 1, -2, NAMES)
    for lg in range(-2, 2):
        a.path([f(lg, -2), f(lg, 2)], color="light", width=style.GRID)
    a.path([f(-2, 0), f(1, 0)], color="muted", dash="dashed", width=style.CTRL)
    f.curve(([-2, 1], [2, -1]), color="ink", dash="dashed", width=style.CTRL)
    f.curve(size, -2, 0.45, n=300, color="accent", width=style.CURVE)
    a.path([f(LX, -2), f(LX, 2)], color="ink", width=style.CTRL)
    f.point(LX, 0, r=1.5, color="accent")
    a.label(f(LX, 1.6), r"f_\mathrm{x}", pos="right", size="footnotesize", gap=3)
    a.label(f(L2, -2), r"f_2", pos="above left", size="footnotesize", gap=3)
    a.label(f(1, -2), r"f/f_\mathrm{u}", pos="above left", size="footnotesize", gap=3)
    a.caption = "size"
    g = ph.Frame(b, (-2, 1), (-190, -80), box=(0, 0, 2.1, 1.5))
    g.axes("", r"\arg L", "", "", xticks=[], yticks=[-180, -135, -90],
           yticklabels=[r"-180^\circ", r"-135^\circ", r"-90^\circ"], xat=-190)
    log_ticks(b, g, -2, 1, -190, NAMES)
    for lg in range(-2, 2):
        b.path([g(lg, -190), g(lg, -80)], color="light", width=style.GRID)
    b.path([g(-2, -180), g(1, -180)], color="muted", dash="dashed", width=style.CTRL)
    g.curve(phase, -2, 1, n=300, color="accent", width=style.CURVE)
    b.path([g(LX, -190), g(LX, -80)], color="ink", width=style.CTRL)
    g.point(LX, PM - 180, r=1.5, color="accent")
    b.arrow(g(LX + 0.25, PM - 180), g(LX + 0.25, -180), width=style.VECTOR)
    b.label(g(LX + 0.3, -158), r"\varphi_\mathrm{m} = 45^\circ", pos="right", size="footnotesize")
    b.label(g(LX, -85), r"f_\mathrm{x}", pos="left", size="footnotesize", gap=3)
    b.caption = "phase"
