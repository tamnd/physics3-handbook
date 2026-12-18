"""E1, Chapter 2, fig:efl-exr-rod-axis (exr:efl-rod-axis). A rod of length L with the charge Q spread evenly along it,
and the point P on the line of the rod at the distance a beyond its end."""

from phb.figlib import WIDE, figure

ALT = ("A horizontal rod of length L carries the charge Q. A point P lies on the same line, to the right of the rod, "
       "at a distance a from its right end.")


@figure("e1-02-exr-rod-axis", size=(WIDE, 0.9), alt=ALT)
def rodaxis(c):
    c.view(-0.3, 6.6, -0.9, 0.7)
    c.segment((-0.2, 0), (6.4, 0), color="muted", width=0.4, dash="dashed")
    c.path([(0, 0), (4, 0)], color="accent", width=3.2)
    c.label((2, 0), "Q", pos="above", gap=5)
    c.point((5.5, 0), label="P", pos="above")
    c.brace((4, -0.15), (0, -0.15), label="L")
    c.brace((5.5, -0.15), (4, -0.15), label="a")
