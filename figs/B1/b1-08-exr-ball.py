"""B1, Chapter 8, fig:srf-exr-ball, exr:srf-falling-ball. A steel ball of radius r falls at its terminal speed v_t
through a tall jar of glycerin. Its weight points down; the buoyancy and the drag point up and balance it, as for
eq:srf-terminal. Two marks on the jar, 10.0 cm apart, time its fall. Not to scale: the ball is drawn far larger
than 1.0 mm, and the arrows are a sketch (the weight is 6.2 times the buoyancy for steel in glycerin)."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A tall jar of shaded glycerin, labelled glycerin, with a ball in its upper part. From the ball a long "
       "arrow labelled weight points down, and two arrows labelled buoyancy and drag point up; the drag arrow is "
       "longer. A thinner arrow beside the ball, labelled v_t, points down. A double arrow from the centre of the "
       "ball to its left edge is labelled r. Two marks on the right wall of the jar, below the ball, are joined by "
       "a double arrow outside the jar labelled 10.0 cm.")

assert round((7850 - 1261) / 1261 + 1, 1) == 6.2     # weight over buoyancy for steel in glycerin
W, TOP, LEVEL = 1.9, 7.0, 6.5          # half the width of the jar, its top, the level of the glycerin
B = (0.0, 4.6)                         # the centre of the ball
RB = 0.5
M1, M2 = 3.2, 0.8                      # the two marks


@figure("b1-08-exr-ball", size=(3.4, 3.0), alt=ALT)
def exr_ball(c):
    c.region([(-W, 0), (W, 0), (W, LEVEL), (-W, LEVEL)], color="accent", k=0.85)
    c.segment((-W, LEVEL), (W, LEVEL), color="accent", width=0.6)
    c.path([(-W, TOP), (-W, 0), (W, 0), (W, TOP)], color="ink", width=1.4)
    for y in (M1, M2):
        c.segment((W - 0.25, y), (W + 0.25, y), color="ink", width=1.2)
    ph.dimension(c, (W + 0.7, M1), (W + 0.7, M2), None, ext=False)
    c.text((W + 0.7, (M1 + M2) / 2), "10.0 cm", pos="right")
    c.text((-0.7, 1.4), "glycerin", pos="center")
    ph.ball(c, B, RB)
    ph.dimension(c, B, (B[0] - RB, B[1]), None, ext=False)
    c.label((B[0] - RB, B[1]), "r", pos="left")
    top = (RB ** 2 - 0.2 ** 2) ** 0.5             # the height over the centre of the starts of the upward arrows
    c.arrow((0, B[1] - RB), (0, B[1] - RB - 1.35), color="accent", width=1.5)
    c.text((0, B[1] - RB - 1.35), "weight", pos="below")
    c.arrow((-0.2, B[1] + top), (-0.2, B[1] + top + 0.4), color="accent", width=1.5)
    c.text((-0.2, B[1] + top + 0.4), "buoyancy", pos="left")
    c.arrow((0.2, B[1] + top), (0.2, B[1] + top + 1.05), color="accent", width=1.5)
    c.text((0.2, B[1] + top + 1.05), "drag", pos="right")
    c.arrow((0.9, B[1] + 0.45), (0.9, B[1] - 0.45), color="ink", width=0.8)
    c.label((0.9, B[1]), r"v_\mathrm{t}", pos="right")
    c.view(-2.2, 4.1, -0.2, TOP + 0.2)
