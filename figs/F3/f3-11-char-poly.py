"""F3, Chapter 11, fig:eig-char-poly. The characteristic polynomials of the sheet and of a turn by 30 degrees.

The sheet A = [[2, 1], [1, 2]] has p(lambda) = lambda^2 - 4 lambda + 3 (accent), with roots 1 and 3 (dots, asserted
from numpy). The turn by 30 degrees has p(lambda) = lambda^2 - 2 cos 30 lambda + 1 = lambda^2 - 1.732 lambda + 1
(dashed), whose lowest value is 0.25 at lambda = 0.866 (asserted), so it has no real root. Each curve is drawn where
it is below 5.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

C30 = math.cos(math.radians(30))
SHEET = np.array([[2.0, 1.0], [1.0, 2.0]])
TURN = np.array([[C30, -0.5], [0.5, C30]])


def p_sheet(x):
    return x * x - 4 * x + 3


def p_turn(x):
    return x * x - 2 * C30 * x + 1


assert np.allclose(np.sort(np.linalg.eigvals(SHEET).real), (1, 3))
assert np.all(np.abs(np.linalg.eigvals(TURN).imag) > 0.49)
for x in (0.0, 1.0, 2.5):
    assert abs(p_sheet(x) - np.linalg.det(SHEET - x * np.eye(2))) < 1e-12
    assert abs(p_turn(x) - np.linalg.det(TURN - x * np.eye(2))) < 1e-12
assert round(2 * C30, 3) == 1.732 and round(C30, 3) == 0.866 and abs(p_turn(C30) - 0.25) < 1e-12
TOP_S = 2 + math.sqrt(6)                      # p_sheet = 5
TOP_T = (2 * C30 + math.sqrt(4 * C30 ** 2 + 16)) / 2   # p_turn = 5
assert abs(p_sheet(TOP_S) - 5) < 1e-12 and abs(p_turn(TOP_T) - 5) < 1e-12

ALT = ("A graph of two parabolas against lambda from 0 to 4.5. The accent parabola of the sheet starts at 3, dips "
       "below zero between 1 and 3, where dots mark its two crossings, with its lowest value minus 1 at 2, and rises "
       "again. The dashed parabola of the turn by 30 degrees starts at 1, has its lowest value 0.25 at 0.866 and "
       "never reaches zero.")


@figure("f3-11-char-poly", size=(4.2, 2.4), alt=ALT)
def char_poly(c):
    f = ph.Frame(c, (0, 4.5), (-1.5, 5), box=(0, 0, 5.2, 3.0))
    f.axes(r"\lambda", r"p(\lambda)", xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 1, 2, 3, 4, 5], over=0.3, xat=-1.5)
    c.path([f(0, 0), f(4.5, 0)], color="muted", width=style.CONSTR)
    f.curve(p_sheet, 0, TOP_S, color="accent", width=style.CURVE)
    f.curve(p_turn, 0, TOP_T, color="ink", width=style.VECTOR, dash="dashed")
    for r in (1, 3):
        f.point(r, 0, color="accent", r=2.4)
    f.point(C30, 0.25, r=1.8)
    c.path([f(C30 - 0.03, 0.2), f(0.55, -0.55)], color="muted", width=style.CONSTR)
    c.label(f(0.55, -0.55), "0.25", pos="below left", gap=1)
    c.label(f(3.7, p_sheet(3.7)), r"\mathsf{A}", pos="right", color="accent", gap=4)
    c.text(f(2.6, p_turn(2.6)), "turn", pos="left", gap=5)
