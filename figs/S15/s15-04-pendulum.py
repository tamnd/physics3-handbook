"""S15, Chapter 4, fig:cen-pendulum (sec:cen-pendulum), the still of the moving figure cen-pendulum. Left: a
pendulum of length L = 1.9 units hung from a hatched ceiling, let go from rest at A, 35 degrees to the left of the
vertical, passing B (its lowest point, the level of zero) and rising to C, 35 degrees to the right, along a dashed
arc. The bob is solid at A and grey at B and C. A dashed level line joins A and C, and a double arrow marks their
height h above the level of zero. Right: the bars of K, U_g and E_th at A, B and C with no drag (U_g at A and C, K at
B, E_th zero), with no numbers, and the dashed line of the total E.
"""

import math

from _s15_04a import pendulum_bob, stage_bars, total_line

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 1.9
TH = 35.0
P = (0.0, 0.0)
YB = -L
YA = -L * math.cos(math.radians(TH))
XA = L * math.sin(math.radians(TH))

ALT = ("Left: a pendulum hangs from a hatched ceiling. A solid bob on a solid string is drawn up to the left, at A. "
       "Grey bobs on dashed strings hang straight down, at B, and up to the right at the same height as A, at C. A "
       "dashed arc joins the three bobs. A dashed level line joins A and C. A short dashed line through B is marked "
       "level of zero, and a double arrow from it up to the line through A and C is marked h. Right: three groups "
       "of three bars, K, U g and E th, headed A, B and C. At A and at C only U g has a bar. At B only K has a bar, "
       "of the same height. E th has no bar. A dashed grey line marked E runs across at the height of the bars.")


@figure("s15-04-pendulum", size=(5.2, 2.5), alt=ALT)
def pendulum(c):
    ph.ceiling(c, -0.5, 0.5, 0.0)
    c.arc(P, L, -90 - TH, -90 + TH, color="muted", width=style.CONSTR, dash="dashed")
    pendulum_bob(c, P, L, 0.0, dashed=True)
    pendulum_bob(c, P, L, TH, dashed=True)
    pendulum_bob(c, P, L, -TH)
    c.path([(-XA - 0.25, YA), (XA + 0.6, YA)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(-0.35, YB), (XA + 0.6, YB)], color="muted", width=style.CONSTR, dash="dashed")
    c.text((XA + 0.6, YB - 0.06), "level of zero", pos="below left")
    ph.dimension(c, (XA + 0.45, YB), (XA + 0.45, YA), r"h", offset=0.0)
    c.label((-XA, YA), r"\mathrm{A}", pos="above left", gap=7)
    c.label((0.0, YB), r"\mathrm{B}", pos="below", gap=7)
    c.label((XA, YA), r"\mathrm{C}", pos="above right", gap=7)
    xs = [2.35, 3.45, 4.55]
    y0 = YB + 0.25
    top = 1.1
    stage_bars(c, xs, y0, [{"Ug": 1.0}, {"K": 1.0}, {"Ug": 1.0}], scale=top, heads=("A", "B", "C"),
               head_y=y0 - 0.3)
    total_line(c, xs[0] - 0.5, xs[-1] + 0.5, y0 + top, text="E")
