"""R1, Chapter 8, fig:emc-curves. The momentum and the kinetic energy of a body against its speed beta = u/c.

(a) p/mc = beta gamma (eq:emc-momentum), solid, and Newton's beta, dashed; at 0.6c they are 0.75 and 0.6.
(b) K/mc^2 = gamma - 1 (eq:emc-kinetic), solid, and Newton's beta^2/2, dashed; at 0.8c they are 0.667 and 0.32.
The dotted line at beta = 1 is the speed of light, which the solid curves approach without bound. They are cut at
the top of each panel: beta gamma = 4 at beta = 0.9701, gamma - 1 = 3 at beta = 0.9682.
"""

import math

from _r1_02 import gamma, gamma_m1

from phb.figlib import FULL, figure, style

assert abs(0.6 * gamma(0.6) - 0.75) < 1e-12
assert abs(gamma_m1(0.8) - 2 / 3) < 1e-12 and abs(0.5 * 0.8 ** 2 - 0.32) < 1e-12

TOP_P, TOP_K = 4.0, 3.0
END_P = TOP_P / math.sqrt(1 + TOP_P ** 2)          # beta gamma = 4
END_K = math.sqrt(1 - 1 / (1 + TOP_K) ** 2)        # gamma - 1 = 3
assert round(END_P, 4) == 0.9701 and round(END_K, 4) == 0.9682

ALT = ("Two graphs side by side, with the speed over c across, from 0 to 1, and a dotted upright line at 1. The "
       "first shows the momentum over m c. Newton's line, dashed, rises straight to 1 at the speed of light. The "
       "solid curve starts along it, passes 0.75 at 0.6, where Newton gives 0.6, and climbs steeply near the "
       "dotted line. The second shows the kinetic energy over m c squared. Newton's parabola, dashed, reaches only "
       "0.5 at the speed of light. The solid curve starts along it, passes 0.67 at 0.8, where Newton gives 0.32, "
       "and climbs steeply near the dotted line.")


def frame(c, top, yticks, name):
    """Axes from the origin, ticks at 0.5 and 1 across, the dotted line of light at beta = 1."""
    c.view(-0.2, 1.22, -0.12 * top, 1.13 * top)
    c.path([(0.0, 0.0), (1.15, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0.0, 0.0), (0.0, 1.06 * top)], color="ink", width=style.AXIS, arrow="->")
    c.path([(1.0, 0.0), (1.0, top)], color="ink", width=style.CTRL, dash="dotted")
    for x in (0.5, 1.0):
        c.tick((x, 0.0), (0, 1))
        c.label((x, 0.0), f"{x:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    for y in yticks:
        c.tick((0.0, y), (1, 0))
        c.label((0.0, y), f"{y:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((0.0, 0.0), "0", pos="below left", size="footnotesize", gap=2.6, tick=True)
    c.label((1.15, 0.0), "\\beta_u", pos="above left", gap=3)
    c.label((0.0, 1.06 * top), name, pos="right", gap=5)


@figure("r1-08-curves", size=(FULL, 2.8), panels=2, aspect="auto", share=False, alt=ALT)
def curves(a, b):
    frame(a, TOP_P, (1, 2, 3, 4), "p/mc")
    a.function(lambda x: x * gamma(x), 0.0, END_P, n=200, color="accent")
    a.path([(0.0, 0.0), (1.0, 1.0)], color="ink", width=style.CURVE, dash="dashed")
    a.point((0.6, 0.75), color="accent", r=2.2)
    a.point((0.6, 0.6), color="ink", r=2.2)
    a.label((0.6, 0.75), "0.75", pos="above left", color="accent", gap=3)
    a.label((0.6, 0.6), "0.6", pos="below right", gap=3)
    a.text((1.0, 1.0), "Newton", pos="below right", gap=3)
    a.caption = "momentum"
    frame(b, TOP_K, (1, 2, 3), "K/mc^2")
    b.function(lambda x: gamma_m1(x), 0.0, END_K, n=200, color="accent")
    b.function(lambda x: 0.5 * x * x, 0.0, 1.0, n=100, color="ink", dash="dashed")
    b.point((0.8, 2 / 3), color="accent", r=2.2)
    b.point((0.8, 0.32), color="ink", r=2.2)
    b.label((0.8, 2 / 3), "0.67", pos="above left", color="accent", gap=3)
    b.label((0.8, 0.32), "0.32", pos="below right", gap=3)
    b.text((1.0, 0.5), "Newton", pos="above right", gap=3)
    b.caption = "kinetic energy"
