"""F1, Chapter 11, fig:phe-exr-stairs. A person of 60 kg runs up a stair of 20 steps, each 17 cm high, in 6 s, for
exr:phe-stairs. Drawn to scale: 20 steps of 17 cm high and 28 cm deep.
"""

from phb.figlib import figure, style, tint

from _f1_11 import STAIR_H, STAIR_N

S = 0.5                                            # inches for each metre
DEPTH = 0.28                                       # m, the depth of a step
X0, Y0 = 0.9, 0.2

ALT = ("A stair of 20 steps seen from the side, in light grey, rising from the lower left to the upper right. A "
       "dot at the foot of the stair is marked 60 kg, and a dot at the top is marked after 6 s. A dashed straight "
       "arrow runs from the lower dot to the upper one, along the slope and just above the steps. A double arrow "
       "at the right, from the floor to the level of "
       "the top step, is marked 20 times 17 cm.")


@figure("f1-11-exr-stairs", size=(5.0, 2.3), alt=ALT)
def exr_stairs(c):
    pts = [(X0, Y0)]
    for i in range(STAIR_N):
        x, y = X0 + S * DEPTH * i, Y0 + S * STAIR_H * (i + 1)
        pts += [(x, y), (x + S * DEPTH, y)]
    x1, y1 = pts[-1]
    pts += [(x1, Y0)]
    c.polygon(pts, fill=tint("ink", 0.85), color="ink", width=0.7)
    c.path([(0.2, Y0), (x1 + 0.85, Y0)], color="ink", width=0.8)
    slope = STAIR_H / DEPTH                        # the slope of the line through the edges of the steps
    a = (X0 - 0.2, Y0 + 0.13)
    b = (x1 - 0.1, a[1] + slope * (x1 - 0.1 - a[0]))   # on the line through a parallel to the slope
    c.point(a, r=2.2)
    c.point(b, r=2.2)
    c.text(a, "60 kg", pos="left", gap=5)
    c.text(b, "after 6 s", pos="right", gap=5)
    c.path([a, b], color="muted", width=0.8, dash="dashed", arrow="->")
    xr = x1 + 0.6
    c.arrow((xr, Y0), (xr, y1), both=True, width=style.CTRL)
    c.label((xr, (Y0 + y1) / 2), r"20 \times 17\ \mathrm{cm}", pos="right", gap=3)
