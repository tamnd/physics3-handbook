"""S14, Chapter 5, fig:tdm-predict. The prediction of the chapter: two balls at the edge of a table; at the same
instant one drops from rest and the other is pushed off sideways. Which lands first? A drawing, not to scale; the
dashed paths are sketched, not worked out.
"""

from _s14_05a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

R = 0.08
TOP = 1.3

ALT = ("A table seen from the side, its right edge near the middle. One ball sits on the table at the edge, is "
       "marked pushed, and has an open arrow to the right; a dashed curve goes right and down from it to the floor. "
       "A second ball, marked dropped, is a little higher and a little beyond the edge; a dashed line goes straight down "
       "from it to the floor. On the right stands a question: which lands first?")


@figure("s14-05-predict", size=(4.6, 2.0), alt=ALT)
def predict(c):
    ph.ground(c, -1.6, 3.2, 0.0)
    c.path([(-1.4, TOP), (0.3, TOP), (0.3, TOP - 0.08), (-1.4, TOP - 0.08)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!35")
    for x in (-1.25, 0.15):
        c.path([(x - 0.04, TOP - 0.08), (x + 0.04, TOP - 0.08), (x + 0.04, 0.0), (x - 0.04, 0.0)], color="ink",
               width=style.CTRL, closed=True, fill="muted!35")
    xd, xp = 0.42, 0.22
    c.circle((xd, TOP + 0.3), R, color="ink", width=style.CTRL, fill="ink!70")
    c.path([(xd, TOP + 0.3 - R), (xd, 0.02)], color="muted", width=style.CONSTR, dash="dashed")
    c.text((xd - R - 0.05, TOP + 0.3), "dropped", pos="left")
    c.circle((xp, TOP + R), R, color="ink", width=style.CTRL, fill="accent!60")
    open_arrow(c, (xp + R + 0.04, TOP + R), (xp + R + 0.5, TOP + R), w=0.03, head=0.12)
    c.text((xp - R - 0.05, TOP + R), "pushed", pos="left")
    pts = [(0.3 + 1.3 * s, TOP + R - (TOP + R) * s * s) for s in [k / 30 for k in range(31)]]
    c.path(pts, color="muted", width=style.CONSTR, dash="dashed")
    c.text((2.55, 0.85), "which lands first?", pos="center")
