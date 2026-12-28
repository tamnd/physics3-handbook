"""Q1, Chapter 10, fig:stg-filter-angle. The fraction of atoms from a filter +z that pass a second filter turned by
theta, P+ = cos^2(theta/2) (eq:stg-tilted), from 0 to 180 degrees, against the law of Malus for polarized light,
cos^2 theta (dashed). The dot marks one half at 90 degrees. The program checks the values at 60, 90 and 180 degrees.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A plot of the fraction that passes, from 0 to 1, against the angle between two filters from 0 to 180 degrees. "
       "A solid curve labelled atoms, cos squared of theta over 2, falls smoothly from 1 at 0 degrees through 0.5 at "
       "90 degrees to 0 at 180 degrees. A dashed curve labelled light, cos squared theta, falls from 1 to 0 at 90 "
       "degrees and rises back to 1 at 180 degrees. A dot marks 0.5 on the solid curve at 90 degrees.")


def atoms(t):
    return math.cos(math.radians(t) / 2) ** 2


def light(t):
    return math.cos(math.radians(t)) ** 2


assert round(atoms(60), 4) == 0.75 and round(atoms(90), 4) == 0.5 and round(atoms(180), 12) == 0
assert round(light(90), 12) == 0 and round(light(180), 12) == 1


@figure("q1-10-filter-angle", size=(FULL * 0.8, 2.4), alt=ALT)
def filter_angle(c):
    g = ph.Frame(c, (0, 180), (0, 1), box=(0, 0, 5.0, 2.6))
    g.axes(r"\theta\;(^\circ)", "P", xticks=[0, 45, 90, 135, 180], yticks=[0, 0.25, 0.5, 0.75, 1], grid=False)
    g.curve(light, 0, 180, color="muted", width=style.VECTOR, dash="dashed")
    g.curve(atoms, 0, 180, color="accent", width=style.CURVE)
    g.point(90, 0.5, color="ink", r=2.2)
    c.text(g(70, 0.97), "atoms", pos="right", size="footnotesize", gap=2, color="accent")
    c.label(g(70, 0.86), r"\cos^2(\theta/2)", pos="right", size="footnotesize", gap=2, color="accent")
    c.label(g(42, light(42)), r"\cos^2\theta", pos="below left", size="footnotesize", gap=3)
    c.text(g(39, 0.39), "light", pos="left", size="footnotesize", gap=2)
