"""E1, Chapter 4, fig:pot-exr-square. Four equal charges on the corners of a square, and the centre O
(exr:pot-square)."""

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

S = 1.0
CORNERS = [(0, 0), (S, 0), (S, S), (0, S)]

ALT = ("A square with a positive charge plus q on each of its four corners, the side marked a, and the centre of the "
       "square marked O.")


@figure("e1-04-exr-square", size=(HALF, 2.0), alt=ALT)
def square(c):
    c.path(CORNERS, color="muted", width=style.CONSTR, closed=True, dash="dashed")
    for p in CORNERS:
        ph.charge(c, p, 1.0, r=0.09)
    for p, pos in zip(CORNERS, ("below left", "below right", "above right", "above left"), strict=True):
        c.label(p, "+q", pos=pos, gap=6, color="accent")
    c.point((S / 2, S / 2), color="ink", r=2.0)
    c.label((S / 2, S / 2), "O", pos="right", gap=4)
    ph.dimension(c, (0, -0.32), (S, -0.32), "a")
