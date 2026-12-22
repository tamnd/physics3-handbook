"""F1, Chapter 3, fig:dim-homogeneity. Two equations with the dimension of each term written under it. In
v^2 = u^2 + 2as each term has L^2 T^-2, and the equation is homogeneous. In the wrong formula of the pendulum,
T = 2 pi sqrt(g/L), the left side is T and the right side T^-1; the term that does not match is in the accent.
"""

from phb.figlib import FULL, figure

ALT = ("Two rows. In the upper row the equation v squared equals u squared plus 2 a s, with an arrow down from each "
       "of the three terms to its dimension, L squared T to the minus 2, the same under each, and the word "
       "homogeneous at the right. In the lower row the equation T equals 2 pi times the square root of g over L, with "
       "an arrow from T down to T and an arrow from the root down to T to the minus 1. The root, its arrow and its "
       "dimension are in the accent, a not-equal sign stands between the two dimensions, and the words not "
       "homogeneous are at the right.")

DIM = r"\mathsf{L}^{2}\mathsf{T}^{-2}"


def term(c, x, y, tex, dim, color="ink"):
    c.label((x, y), tex, pos="center", gap=0, color=color)
    c.arrow((x, y - 0.14), (x, y - 0.42), color=color, width=0.6)
    c.label((x, y - 0.42), dim, pos="below", gap=2, color=color)


@figure("f1-03-homogeneity", size=(FULL, 2.1), alt=ALT)
def homogeneity(c):
    y = 1.6
    term(c, 0.6, y, "v^{2}", DIM)
    c.label((1.15, y), "=", pos="center", gap=0)
    term(c, 1.7, y, "u^{2}", DIM)
    c.label((2.25, y), "+", pos="center", gap=0)
    term(c, 2.8, y, "2as", DIM)
    c.text((4.0, y - 0.3), "homogeneous", pos="center")
    y = 0.55
    term(c, 0.6, y, "T", r"\mathsf{T}")
    c.label((1.15, y), "=", pos="center", gap=0)
    term(c, 1.9, y, r"2\pi\sqrt{g/L}", r"\mathsf{T}^{-1}", color="accent")
    c.label((1.25, y - 0.62), r"\neq", pos="center", gap=0, color="accent")
    c.text((4.0, y - 0.3), "not homogeneous", pos="center", color="accent")
