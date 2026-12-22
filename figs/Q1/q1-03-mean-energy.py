"""Q1, Chapter 3, fig:bbr-mean-energy. The mean energy of one mode in units of k_B T against y = h nu/(k_B T):
Planck's y/(e^y - 1) and the classical value 1.

The program checks the numbers of the text and the caption: 0.582 at y = 1 and 0.0339 at y = 5.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def planck(y: float) -> float:
    return 1.0 if y == 0 else y / math.expm1(y)


assert f"{planck(1):.3f}" == "0.582" and f"{planck(5):.4f}" == "0.0339"

ALT = ("A plot of the mean energy over k T, from 0 to 1.2, against h nu over k T from 0 to 8. A dashed horizontal "
       "line at 1 is labelled classical. A curve labelled Planck starts at 1 at the left and falls: it passes a dot "
       "at 0.58 at h nu over k T = 1 and a dot at 0.034 at 5, and is close to 0 at 8.")


@figure("q1-03-mean-energy", size=(WIDE, 2.4), alt=ALT)
def mean_energy(c):
    g = ph.Frame(c, (0, 8), (0, 1.2), box=(0, 0, 6.0, 3.2))
    g.axes(r"h\nu/k_\mathrm{B}T", r"\bar{\varepsilon}/k_\mathrm{B}T", "", "", xticks=[0, 2, 4, 6, 8],
           yticks=[0, 0.5, 1])
    g.curve(lambda y: 1.0, 0, 8, color="muted", width=style.VECTOR, dash="dashed")
    c.text(g(7.9, 1.0), "classical", pos="above left", size="footnotesize", color="muted")
    g.curve(planck, 0, 8, color="series1", width=style.VECTOR)
    c.text(g(2.2, 0.42), "Planck", pos="right", size="footnotesize", color="series1")
    for y in (1, 5):
        g.point(y, planck(y), color="ink", r=2.0)
    c.text(g(1, planck(1)), "0.58", pos="above right", size="footnotesize")
    c.text(g(5, planck(5)), "0.034", pos="above", size="footnotesize")
