"""Q1, Chapter 6, fig:rth-sphere-field. The field of a uniform ball of charge against the distance from its centre,
eq:rth-ball-field, in units of the surface field E(R) and of the radius R."""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A plot of the field E over its value at the surface, from 0 to 1.1, against the distance r over R, from 0 "
       "to 3. A straight line rises from the origin to the value 1 at r over R equal to 1, then a curve falls from 1 "
       "to about 0.11 at r over R equal to 3. A dotted vertical line at r over R equal to 1 is labelled surface. The "
       "rising part is labelled inside, proportional to r, and the falling part is labelled outside, proportional to "
       "1 over r squared.")


def field(x: float) -> float:
    return x if x <= 1 else 1 / x ** 2


assert f"{field(3):.2f}" == "0.11"


@figure("q1-06-sphere-field", size=(WIDE, 2.3), alt=ALT)
def sphere_field(c):
    g = ph.Frame(c, (0, 3), (0, 1.1), box=(0, 0, 5.0, 2.6))
    g.axes("r/R", "E/E(R)", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0])
    g.curve(field, 0, 3, n=301)
    c.segment(g(1, 0), g(1, 1.1), color="ink", width=style.CTRL, dash="dotted")
    c.text(g(1, 1.1), "surface", pos="above", gap=2)
    c.text(g(0.2, 0.07), r"inside, $\propto r$", pos="right", gap=3)
    c.text(g(1.7, 1 / 1.7 ** 2), r"outside, $\propto 1/r^2$", pos="above right", gap=3)
