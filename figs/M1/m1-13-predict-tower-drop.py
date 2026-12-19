"""M1, Chapter 13, fig:predict-tower-drop. A stone dropped from a tower: where does it land?"""

from phb.figlib import HALF, figure, style, tint

from _m1_13 import ball, ground

ALT = ("A tall tower on level ground, with west on the left and east on the right. A stone is let go from rest at "
       "the top. Three marks on the ground at the foot of the tower ask where it lands: a little to the west, "
       "straight below, or a little to the east.")


@figure("m1-13-predict-tower-drop", size=(HALF, 2.6), alt=ALT)
def predict(c):
    ground(c, -1.6, 1.8, 0.0)
    c.path([(-0.55, 0), (-0.4, 4.0), (0.0, 4.0), (0.0, 0)], color="ink", closed=True, fill=tint("muted", 0.85))
    ball(c, (0.18, 4.0), 0.1)
    c.helper((0.18, 3.85), (0.18, 0.05))
    for x, lab in ((-0.25, "?"), (0.18, "?"), (0.61, "?")):
        c.tick((x, 0.0), (1, 0), length=5, color="accent", width=style.VECTOR)
        c.label((x, 0.0), lab, pos="below", gap=4, color="accent", math=False)
    c.text((-1.3, 0.35), "west", pos="center", color="mutedtext")
    c.text((1.4, 0.35), "east", pos="center", color="mutedtext")
    c.label((0.55, 2.0), "h = 100\\ \\mathrm{m}", pos="right")
