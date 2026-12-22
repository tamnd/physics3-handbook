"""Q1, Chapter 3, fig:bbr-levels. The levels 0, h nu, 2 h nu, ... of one oscillator with the Boltzmann probability of
each level as the length of a bar, for h nu = k_B T (left) and h nu = 3 k_B T (right), and the mean energy of each
case as a dashed line. The moving figure oscillator-levels draws the same with a slider for h nu/(k_B T).

The program checks the numbers of the alt text: the probabilities 0.632, 0.233, 0.086, 0.031 of the first levels at
y = 1 and 0.950, 0.047, 0.002 at y = 3, and the mean energies 0.582 h nu and 0.052 h nu.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

NMAX = 5


def prob(n: int, y: float) -> float:
    """The probability of the level n at h nu/(k_B T) = y: (1 - e^-y) e^-ny."""
    return -math.expm1(-y) * math.exp(-n * y)


def mean(y: float) -> float:
    """The mean energy in units of h nu: 1/(e^y - 1)."""
    return 1 / math.expm1(y)


assert [f"{prob(n, 1):.3f}" for n in range(4)] == ["0.632", "0.233", "0.086", "0.031"]
assert [f"{prob(n, 3):.3f}" for n in range(3)] == ["0.950", "0.047", "0.002"]
assert f"{mean(1):.3f}" == "0.582" and f"{mean(3):.3f}" == "0.052"

ALT = ("Two panels side by side. In each, six horizontal levels are stacked at equal steps, labelled 0, h nu, 2 h nu "
       "up to 5 h nu, and a bar hangs below the left end of each level; its length is the probability of the level on "
       "an axis from 0 to 1. Left panel, h nu = k T: the bars are 0.63, 0.23, 0.09, 0.03 and shorter, and a dashed "
       "line for the mean energy lies at 0.58 h nu, a little above half the first step. Right panel, h nu = 3 k T: "
       "the bottom bar is 0.95 long, the next 0.05, the others are too short to see, and the dashed mean energy "
       "line is at 0.05 h nu, close above the lowest level.")


def panel(c, x0: float, y: float, title: str):
    g = ph.Frame(c, (0, 1), (-0.5, NMAX + 0.6), box=(x0, 0, x0 + 3.6, 3.2))
    g.axes("P", "E", "", "", xticks=[0, 0.5, 1], yticks=list(range(NMAX + 1)),
           yticklabels=["0", r"h\nu"] + [rf"{n}h\nu" for n in range(2, NMAX + 1)], grid=False)
    for n in range(NMAX + 1):
        c.segment(g(0, n), g(1, n), color="muted", width=style.CTRL)
        p = prob(n, y)
        if p > 0.004:
            c.region([g(0, n), g(p, n), g(p, n - 0.28), g(0, n - 0.28)], color="series1", k=0.3)
    c.segment(g(0, mean(y)), g(1, mean(y)), color="series2", width=style.VECTOR, dash="dashed")
    c.text(g(0.98, mean(y)), r"$\bar{\varepsilon}$", pos="above left", size="footnotesize", color="series2")
    c.text(g(0.5, NMAX + 0.6), title, pos="above", size="footnotesize")


@figure("q1-03-levels", size=(WIDE, 2.6), alt=ALT)
def levels(c):
    panel(c, 0, 1.0, r"$h\nu = k_\mathrm{B}T$")
    panel(c, 5.0, 3.0, r"$h\nu = 3k_\mathrm{B}T$")
