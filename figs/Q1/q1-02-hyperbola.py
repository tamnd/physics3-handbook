"""Q1, Chapter 2, fig:fst-hyperbola. E against pc for an electron, E = sqrt((pc)^2 + (m c^2)^2), and for light,
E = pc. The point is the electron of ex:fst-five-mev; the tangent at pc = 0.6 MeV has the slope dE/d(pc) = v/c.

The program checks the numbers of the alt text: the curve starts at 0.511 MeV, and the point is at pc 5.49 MeV and
E 5.51 MeV.
"""

import math

from _q1_02 import MEC2

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

K5 = 5.0
E5 = K5 + MEC2
PC5 = math.sqrt(E5 ** 2 - MEC2 ** 2)
assert f"{MEC2:.3f}" == "0.511" and f"{PC5:.2f}" == "5.49" and f"{E5:.2f}" == "5.51"
PT = 0.6                               # MeV, where the tangent touches
ET = math.hypot(PT, MEC2)
SLOPE = PT / ET                        # v/c there


def energy(pc: float) -> float:
    return math.hypot(pc, MEC2)


ALT = ("A plot of the energy E against p c, both in MeV from 0 to 6. A solid curve for an electron starts at 0.511 "
       "MeV on the vertical axis, curves upward, and approaches a dashed straight line E equal to p c through the "
       "origin, labelled light. A point on the curve marks the electron of 5 MeV kinetic energy at p c 5.49 MeV and"
       " E 5.51 MeV. A short tangent near the start of the curve is labelled d E over d p equal to v.")


@figure("q1-02-hyperbola", size=(WIDE, 2.6), alt=ALT)
def hyperbola(c):
    g = ph.Frame(c, (0, 6), (0, 6), box=(0, 0, 3.8, 3.2))
    g.axes(r"pc", r"E", "MeV", "MeV", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 1, 2, 3, 4, 5, 6], grid=False)
    g.curve(lambda x: x, 0, 6, color="muted", width=style.VECTOR, dash="dashed")
    c.text(g(6, 6), "light", pos="right", size="footnotesize", color="muted")
    g.curve(energy, 0, 6, color="accent", n=300)
    c.text(g(3.0, energy(3.0)), "electron", pos="above left", size="footnotesize", color="accent")
    c.label(g(0, MEC2), r"0.511", pos="left", size="footnotesize", color="accent")
    g.point(0, MEC2, color="accent", r=2.0)
    g.point(PC5, E5, color="ink", r=2.6)
    c.label(g(PC5, E5), r"K = 5\ \mathrm{MeV}", pos="below right", size="footnotesize")
    d = 0.4
    c.segment(g(PT - d, ET - d * SLOPE), g(PT + d, ET + d * SLOPE), color="ink", width=style.VECTOR)
    c.label(g(PT + d, ET + d * SLOPE), r"\mathrm{d}E/\mathrm{d}p = v", pos="below right", size="footnotesize")
