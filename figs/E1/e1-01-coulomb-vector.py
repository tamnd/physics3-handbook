"""E1, Chapter 1, fig:chg-coulomb-vector. The vector form of Coulomb's law (the moving figure coulomb-drag).

Charge 2 at r2 = (0.5, 1.7) and charge 1 at r1 = (3.5, 1.1) from an origin O. The vector r12 = r1 - r2 runs from
charge 2 to charge 1; it is drawn beside the line of the charges so that the forces stay clear, and the unit vector
r-hat-12 continues it at charge 1. (a) Like charges: F12 points along r-hat-12, away from charge 2, and F21 the other
way. (b) Unlike charges (q1 negative): F12 points towards charge 2 and F21 towards charge 1. In each panel the two
forces have the same length, F21 = -F12.
"""

import math

from _e1_01 import charge

from phb.figlib import FULL, figure, style

FORCE = "series3"   # the force arrows: a series colour, since the charges use series colours too

R1, R2 = (3.5, 1.1), (0.5, 1.7)
R12 = (R1[0] - R2[0], R1[1] - R2[1])
DIST = math.hypot(*R12)
U = (R12[0] / DIST, R12[1] / DIST)            # r-hat-12
N = (-U[1], U[0])                              # the normal to the line, to the left of r12
LF = 0.9                                       # the length of each force arrow
RC = 0.17                                      # the radius of a charge


def at(p, s, n=0.0):
    """The point p moved by s along r-hat-12 and by n along the normal."""
    return (p[0] + s * U[0] + n * N[0], p[1] + s * U[1] + n * N[1])


def panel(c, like):
    o = (0, 0)
    c.point(o, "O", pos="below left")
    c.arrow(o, at(R1, -RC), color="muted", width=style.CTRL)
    c.arrow(o, at(R2, -RC * 0.7, -RC * 0.7), color="muted", width=style.CTRL)
    c.label((R1[0] * 0.55, R1[1] * 0.55), "\\mathbf{r}_1", pos="below right", color="muted", size="footnotesize")
    c.label((R2[0] * 0.5, R2[1] * 0.5), "\\mathbf{r}_2", pos="left", color="muted", size="footnotesize")
    # r12 and r-hat-12, beside the line of the charges
    off = 0.45
    c.arrow(at(R2, 0, off), at(R1, 0, off), color="ink", width=style.VECTOR)
    c.helper(at(R2, 0, RC), at(R2, 0, off + 0.08))
    c.helper(at(R1, 0, RC), at(R1, 0, off + 0.08))
    c.label(at(R2, DIST / 2, off), "\\mathbf{r}_{12}", pos="above", size="footnotesize")
    c.arrow(at(R1, 0, off), at(R1, 0.55, off), color="ink", width=style.CURVE)
    c.label(at(R1, 0.55, off), "\\hat{\\mathbf{r}}_{12}", pos="above right", size="footnotesize")
    charge(c, R1, RC, 1 if like else -1)
    charge(c, R2, RC, 1)
    c.label(at(R1, 0, -RC), "q_1", pos="below", size="footnotesize")
    c.label(at(R2, -RC * 0.7, RC * 0.7), "q_2", pos="above left", size="footnotesize")
    s = 1 if like else -1      # +1: F12 along r-hat-12
    c.arrow(at(R1, s * RC), at(R1, s * (RC + LF)), color=FORCE, width=style.CURVE, label="\\mathbf{F}_{12}",
            pos="below" if like else "below left")
    c.arrow(at(R2, -s * RC), at(R2, -s * (RC + LF)), color=FORCE, width=style.CURVE, label="\\mathbf{F}_{21}",
            pos="below" if like else "below")
    c.path([(-0.45, -0.3), (4.75, 2.9)], color=None)    # the same frame in both panels


assert 2 * (RC + LF) < DIST          # in (b) the two arrows do not meet


ALT = ("Two panels with two charges and their position vectors from an origin. The vector r12 runs from charge 2 to "
       "charge 1, and the unit vector r-hat-12 lies along it at charge 1. In panel a, both charges are positive: F12 "
       "on charge 1 points away from charge 2, along r-hat-12, and F21 on charge 2 points the opposite way. In panel "
       "b, the charges have opposite signs: F12 points towards charge 2 and F21 towards charge 1. In each panel the "
       "two force arrows have the same length.")


@figure("e1-01-coulomb-vector", size=(FULL, 2.2), panels=2, alt=ALT)
def coulomb_vector(a, b):
    panel(a, True)
    a.caption = "like charges"
    panel(b, False)
    b.caption = "unlike charges"
