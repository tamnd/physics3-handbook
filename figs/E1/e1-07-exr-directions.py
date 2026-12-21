"""E1, Chapter 7, fig:mag-exr-directions. Four charges for exr:mag-directions.

(a) proton, v up, B into the page. (b) electron, v right, B out of the page. (c) proton, v left, B right.
(d) electron, v into the page, B up. The figure gives no answers; the solutions find them.
"""

from phb.figlib import FULL, figure, style
from _e1_07 import charge, crosses, dots, into

ALT = ("Four panels. In the first, a proton moves toward the top of the page in a field into the page, shown by "
       "crosses. In the second, an electron moves to the right in a field out of the page, shown by dots. In the "
       "third, a proton moves to the left, and arrows of the field point to the right. In the fourth, an electron "
       "moves into the page, shown by a cross in a circle beside it, and arrows of the field point toward the top "
       "of the page.")


def frame(c):
    c.view(-1.0, 1.0, -1.0, 1.0)


@figure("e1-07-exr-directions", size=(FULL * 0.93, 1.65), panels=4, share=True, alt=ALT)
def directions(a, b, c, d):
    for k in (a, b, c, d):
        frame(k)
    skip = lambda x, y: (abs(x) < 0.3 and abs(y) < 0.75) or (abs(x - 0.4) < 0.1 and abs(y - 0.4) < 0.1)
    crosses(a, -0.8, 0.8, -0.8, 0.8, step=0.4, size=0.05, skip=skip)
    charge(a, (0, -0.2), 1)
    a.arrow((0, -0.03), (0, 0.6), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="right")
    a.caption = "proton"
    dots(b, -0.8, 0.8, -0.8, 0.8, step=0.4, r=0.9, skip=lambda x, y: abs(y) < 0.3 and abs(x) < 0.8)
    charge(b, (-0.2, 0), -1)
    b.arrow((-0.03, 0), (0.6, 0), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    b.caption = "electron"
    for y in (-0.7, 0.7):
        c.arrow((-0.85, y), (0.85, y), color="accent", width=style.CTRL)
    c.label((0.85, 0.7), r"\mathbf{B}", pos="right", color="accent")
    charge(c, (0.2, 0), 1)
    c.arrow((0.03, 0), (-0.6, 0), color="ink", width=style.VECTOR, label=r"\mathbf{v}", pos="above")
    c.caption = "proton"
    for x in (-0.7, 0.7):
        d.arrow((x, -0.85), (x, 0.85), color="accent", width=style.CTRL)
    d.label((0.7, 0.85), r"\mathbf{B}", pos="right", color="accent")
    charge(d, (0, 0), -1)
    into(d, (0.0, -0.45), r=0.08, color="ink")
    d.label((0.1, -0.45), r"\mathbf{v}", pos="right")
    d.caption = "electron"
