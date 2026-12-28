"""R1, Chapter 5, fig:std-axes, eq:std-axes and ex:std-flash-diagram. The axes of a frame S' at 0.6c on the diagram of
S, with x and ct in kilometres; the moving figure std-axes lets the reader change the speed and the event.

(a) The ct' axis x = 0.6 ct and the x' axis ct = 0.6 x, each turned by arctan 0.6 = 31.0 degrees (marked) toward the
dashed ray of light x = ct. Marks of S' at its kilometres, (0.75k, 1.25k) and (1.25k, 0.75k).
(b) The flash F at x = 1.20 km, ct = 3.00 km (X_FL, CT_FL of _r1_05). The line through F parallel to the x' axis,
ct - 0.6 x = 2.28, meets the ct' axis at (2.14, 3.56), where ct' = 2.85; the line parallel to the ct' axis,
x - 0.6 ct = -0.60, meets the x' axis at (-0.94, -0.56), where x' = -0.75. Panel (b) leaves out the number -1 on the x axis, which would touch the label -0.75.
"""

import math

from _r1_02 import gamma

from _r1_05 import CT_FL, X_FL, axes_moving, axes_st, boost, light, ticks_st

from phb.figlib import FULL, figure, style

B = 0.6
G = gamma(B)
XP, CTP = boost(B, X_FL, CT_FL)
# where the lines through F meet the axes of S'
K_T = (CT_FL - B * X_FL) / (1 - B * B)      # ct of the crossing on the ct' axis
K_X = (X_FL - B * CT_FL) / (1 - B * B)      # x of the crossing on the x' axis
assert abs(G * (K_T - B * B * K_T) - CTP) < 1e-12 and abs(G * (K_X - B * B * K_X) - XP) < 1e-12
assert round(CTP, 2) == 2.85 and round(XP, 2) == -0.75 and round(math.degrees(math.atan(B)), 1) == 31.0

ALT = ("Two spacetime diagrams side by side, with x across and c t up in kilometres. In the first, the axes of S "
       "cross at right angles, and the grey dashed ray of light runs at 45 degrees between them. The axes of S "
       "prime, in colour, pass the same origin: the c t prime axis leans to the right of the c t axis and the x "
       "prime axis rises above the x axis, each by the marked angle of 31 degrees, so that they close toward the "
       "ray like scissors. Small marks show the kilometres of S prime. The second diagram repeats the axes and "
       "adds the flash F at x equal to 1.2 and c t equal to 3. A dashed line through F parallel to the x prime "
       "axis meets the c t prime axis at 2.85. A dashed line through F parallel to the c t prime axis meets the x "
       "prime axis behind the origin at minus 0.75.")


def frame(c, xs=(-1, 1, 2, 3)):
    c.view(-1.75, 3.6, -1.1, 4.55)
    light(c, (-1.0, -1.0), (3.3, 3.3))
    axes_st(c, -1.4, 3.0, -0.9, 3.9)
    ticks_st(c, xs=xs, ys=(1, 2, 3))
    axes_moving(c, B, -0.9, 4.0, -1.4, 3.1, tmarks=(1, 2, 3), xmarks=(-1, 1, 2))


@figure("r1-05-axes", size=(FULL, 3.0), panels=2, alt=ALT)
def axes_fig(a, b):
    frame(a)
    a.angle((0.0, 0.0), (B, 1.0), (0.0, 1.0), label=r"\theta", r=24.0, color="accent")
    a.angle((0.0, 0.0), (1.0, 0.0), (1.0, B), label=r"\theta", r=24.0, color="accent")
    a.caption = "the axes of $S'$ at $0.6c$"
    frame(b, xs=(1, 2, 3))
    b.path([(X_FL, CT_FL), (B * K_T, K_T)], color="ink", width=style.CTRL, dash="dashed")
    b.path([(X_FL, CT_FL), (K_X, B * K_X)], color="ink", width=style.CTRL, dash="dashed")
    b.point((X_FL, CT_FL), color="ink", r=2.4)
    b.label((X_FL, CT_FL), "F", pos="left", gap=4)
    b.point((B * K_T, K_T), color="accent", r=1.8)
    b.label((B * K_T, K_T), "2.85", pos="right", color="accent", gap=3)
    b.point((K_X, B * K_X), color="accent", r=1.8)
    b.label((K_X, B * K_X), "-0.75", pos="above left", color="accent", gap=3)
    b.caption = "the flash"
