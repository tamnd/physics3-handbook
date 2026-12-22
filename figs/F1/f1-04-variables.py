"""F1, Chapter 4, fig:dan-variables. The period of a pendulum and the four quantities on its list, each drawn as its
column of the exponents of L, M and T with colbars() of Chapter 3: the period T (0, 0, 1) on the left, apart; then
the length L (1, 0, 0), the mass m (0, 1, 0), the acceleration g (1, 0, -2) and the amplitude theta0 (0, 0, 0).
"""

from phb.figlib import FULL, figure, style

from _f1_03 import colbars

LIST = [("L", (1, 0, 0)), ("m", (0, 1, 0)), ("g", (1, 0, -2)), (r"\theta_0", (0, 0, 0))]

ALT = ("Five small groups of three bars on one base line. Under each bar is the letter L, M or T, and under each "
       "group the symbol of the quantity. Each bar rises or falls by its exponent, with the number on it. On the "
       "left, apart from the others and marked wanted, is T with 0, 0, 1. A vertical line separates it from four "
       "groups marked the list: L with 1, 0, 0; m with 0, 1, 0; g with 1, 0, minus 2; and theta zero with 0, 0, 0.")


@figure("f1-04-variables", size=(FULL, 1.9), alt=ALT)
def variables(c):
    y = 0.75
    colbars(c, 0.45, y, (0, 0, 1), "T", math_name=True)
    c.text((0.45, 1.45), "wanted", pos="center")
    c.path([(1.05, 0.0), (1.05, 1.55)], color="muted", width=style.CTRL)
    for i, (name, col) in enumerate(LIST):
        colbars(c, 1.75 + i * 1.0, y, col, name, math_name=True)
    c.text((3.25, 1.45), "the list", pos="center")
