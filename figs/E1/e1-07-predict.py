"""E1, Chapter 7, fig:mag-predict. The question before the chapter.

A proton moves to the right toward a region of uniform field B into the page (crosses). A second proton enters at
the same point P with twice the speed. The figure asks for the paths; it does not draw them. The answer is in
section 7.2: both move on circles, the faster one on a circle of twice the radius, and both take the same time for a
turn.
"""

from phb.figlib import WIDE, figure, style
from _e1_07 import charge, crosses

ALT = ("A region of crosses, a magnetic field into the page, fills the right part of the drawing. A proton on the left "
       "moves to the right toward the edge of the region, with the velocity v. A second, longer dashed arrow from the "
       "same point is labelled 2v: a second proton with twice the speed. The entry point is marked P.")


@figure("e1-07-predict", size=(WIDE * 0.8, 1.9), alt=ALT)
def predict(c):
    crosses(c, 0.25, 3.25, -1.25, 1.25, step=0.5)
    c.path([(0, -1.5), (0, 1.5)], color="muted", width=style.CTRL, dash="dashed")
    c.label((3.4, 1.25), r"\mathbf{B}", pos="right", color="accent")
    charge(c, (-1.4, 0), 1)
    c.arrow((-1.22, 0.0), (-0.55, 0.0), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    c.arrow((-1.22, -0.32), (0.12, -0.32), color="ink", width=style.VECTOR, dash="dashed", label=r"2\mathbf{v}",
            pos="below")
    c.point((0, 0), "P", pos="above right", r=1.6)
    c.text((-1.4, 0.16), "proton", pos="above", size="small")
