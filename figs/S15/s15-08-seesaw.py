"""S15, Chapter 8, fig:cmo-seesaw (ex:cmo-seesaw). Children of 30 kg and 40 kg sit 3.5 m apart on a light board,
the origin O at the lighter child and the positive direction toward the heavier child. Their centre of mass is
2.0 m from O and 1.5 m from the heavier child (_s15_08a.SS_X), and the pivot stands under it. A dashed line joins
the centres of the two children, and the sign of the centre of mass sits on it.
"""

from _s15_06a import positive
from _s15_08a import SS_D, SS_X, sitter

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

YB = 0.62                      # the top of the board
T = 0.06                       # the thickness of the board
H1, H2 = 1.3, 1.45              # the standing heights of the children, m

ALT = ("A seesaw: a long board on a triangle pivot that stands on the ground. A child marked 30 kg sits on the left "
       "end facing right, and a slightly larger child marked 40 kg sits on the right end facing left. A dashed line "
       "joins the middles of the two children, and the sign of a centre of mass, a circle in four quarters, sits on "
       "it straight above the pivot. Below the ground, the distance from the left child, marked O, to the pivot is "
       "marked 2.0 m, and from the pivot to the right child 1.5 m. A thin arrow, marked positive, points to the "
       "right.")


@figure("s15-08-seesaw", size=(4.7, 2.4), alt=ALT)
def seesaw(c):
    ph.ground(c, -0.5, SS_D + 0.5, 0.0)
    c.polygon([(SS_X, YB - T), (SS_X - 0.25, 0.0), (SS_X + 0.25, 0.0)], fill="light", color="ink",
              width=style.VECTOR)
    c.polygon([(-0.35, YB - T), (SS_D + 0.35, YB - T), (SS_D + 0.35, YB), (-0.35, YB)], fill="light", color="ink",
              width=style.VECTOR)
    g1 = sitter(c, (0.0, YB), H1, facing=1)
    g2 = sitter(c, (SS_D, YB), H2, facing=-1)
    c.path([tuple(g1), tuple(g2)], color="muted", width=style.CTRL, dash="dashed")
    c.point(tuple(g1), r=1.6)
    c.point(tuple(g2), r=1.6)
    ycm = g1[1] + (g2[1] - g1[1]) * SS_X / SS_D
    ph.cm_mark(c, (SS_X, ycm), r=0.07)
    c.label((0.0, YB + 0.62 * H1), r"30\,\mathrm{kg}", pos="above", gap=4)
    c.label((SS_D, YB + 0.62 * H2), r"40\,\mathrm{kg}", pos="above", gap=4)
    for x in (0.0, SS_D):
        c.segment((x, YB - T), (x, -0.42), dash="dashed", color="muted", width=style.CONSTR)
    c.segment((SS_X, 0.0), (SS_X, -0.42), dash="dashed", color="muted", width=style.CONSTR)
    ph.dimension(c, (0.0, -0.38), (SS_X, -0.38), r"2.0\,\mathrm{m}", offset=-0.001, ext=False)
    ph.dimension(c, (SS_X, -0.38), (SS_D, -0.38), r"1.5\,\mathrm{m}", offset=-0.001, ext=False)
    c.label((0.0, -0.42), "O", pos="left", math=False, gap=3)
    positive(c, (SS_X - 0.3, YB + 0.62), 0.6)
