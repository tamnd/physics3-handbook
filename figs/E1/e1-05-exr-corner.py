"""E1, Chapter 5, fig:cap-exr-corner (exr:cap-corner). Two grounded metal half-planes meet at a right angle, along
the positive x and y axes. A charge q sits at (a, a). The three images are drawn dashed: -q at (-a, a), -q at
(a, -a) and +q at (-a, -a)."""

from phb.figlib import HALF, figure, tint

ALT = ("Two metal walls meet at a right angle at the origin, one along the positive x axis and one along the "
       "positive y axis. A positive charge q sits at the distance a from each wall. Three dashed image charges sit "
       "at the mirror places: minus q to the left of the vertical wall, minus q below the horizontal wall, and plus q "
       "in the opposite corner.")


@figure("e1-05-exr-corner", size=(HALF, 2.2), alt=ALT)
def exr_corner(c):
    c.view(-1.9, 1.9, -1.9, 1.9)
    c.region([(0, 0), (1.7, 0), (1.7, -0.15), (-0.15, -0.15), (-0.15, 1.7), (0, 1.7)], color="muted", k=0.7)
    c.path([(1.7, 0), (0, 0), (0, 1.7)], color="ink", width=1.4)
    for (x, y), s in (((-1, 1), -1), ((1, -1), -1), ((-1, -1), 1)):
        c.circle((x, y), 0.13, color="muted", width=0.8, dash="dashed")
        c.label((x, y), "+" if s > 0 else "-", pos="center", gap=0, color="mutedtext", size="footnotesize",
                tick=True)
        c.label((x, y - 0.15), "+q" if s > 0 else "-q", pos="below", color="mutedtext")
    c.circle((1, 1), 0.13, color="accent", width=1.0, fill=tint("accent", 0.8))
    c.label((1, 1), "+", pos="center", gap=0, color="accent", size="footnotesize", tick=True)
    c.label((1, 1.15), "q", pos="above", color="accent")
    c.helper((1, 1), (1, 0))
    c.helper((1, 1), (0, 1))
    c.label((1, 0.5), "a", pos="right")
    c.label((0.5, 1), "a", pos="above")
    c.label((0, 0), "O", pos="below left")
