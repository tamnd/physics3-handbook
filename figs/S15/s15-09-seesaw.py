"""S15, Chapter 9, fig:trq-seesaw (ex:trq-seesaw), the still of the moving figure trq-seesaw. A uniform board 5.0 m
long turns about a pivot at its middle. A child of 40 kg sits 1.8 m to the left of the pivot and a child of 30 kg
2.4 m to the right (_s15_09b.SS_R1, SS_R2), so the board is level. The weight of each child is drawn straight down
from the centre of the child; the axis mark sits at the top of the pivot.
"""

from _s15_08a import sitter
from _s15_09b import SS_L, SS_R1, SS_R2, axis_mark, bar, wedge

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

YB = 0.62                      # the top of the board
T = 0.06                       # the thickness of the board
H1, H2 = 1.45, 1.3              # the standing heights of the children, m
FW = 0.72                      # the length of a weight arrow (not to scale)
YD = -0.36                     # the line of the distances

ALT = ("A seesaw: a long level board on a triangle pivot that stands on the ground. A small circle with a dot marks "
       "the top of the pivot. A child marked 40 kg sits on the left half facing right, and a slightly smaller child "
       "marked 30 kg sits further out on the right half facing left. From the middle of each child an arrow points "
       "straight down past the board, marked F sub g1 on the left and F sub g2 on the right. Below the ground, the "
       "distance from the left child to the pivot is marked 1.8 m, and from the pivot to the right child 2.4 m.")


@figure("s15-09-seesaw", size=(4.7, 2.3), alt=ALT)
def seesaw(c):
    ph.ground(c, -SS_L / 2 - 0.3, SS_L / 2 + 0.3, 0.0)
    wedge(c, (0.0, YB - T), w=0.5, h=YB - T)
    bar(c, -SS_L / 2, SS_L / 2, YB, t=T)
    x1, x2 = -SS_R1, SS_R2
    g1 = sitter(c, (x1, YB), H1, facing=1)
    g2 = sitter(c, (x2, YB), H2, facing=-1)
    axis_mark(c, (0.0, YB - T / 2), r=0.05)
    ph.force(c, tuple(g1), (0.0, -FW), r"F_{g1}", kind="weight", pos="left")
    ph.force(c, tuple(g2), (0.0, -FW), r"F_{g2}", kind="weight", pos="right")
    c.label((x1, YB + 0.62 * H1), r"40\,\mathrm{kg}", pos="above", gap=4)
    c.label((x2, YB + 0.62 * H2), r"30\,\mathrm{kg}", pos="above", gap=4)
    for x, g in ((x1, g1), (x2, g2)):
        c.segment((x, g[1] - FW - 0.08), (x, YD - 0.06), dash="dashed", color="muted", width=style.CONSTR)
    c.segment((0.0, 0.0), (0.0, YD - 0.06), dash="dashed", color="muted", width=style.CONSTR)
    ph.dimension(c, (x1, YD), (0.0, YD), r"1.8\,\mathrm{m}", offset=-0.001, ext=False)
    ph.dimension(c, (0.0, YD), (x2, YD), r"2.4\,\mathrm{m}", offset=-0.001, ext=False)
