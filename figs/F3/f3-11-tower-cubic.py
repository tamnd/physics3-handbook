"""F3, Chapter 11, fig:eig-tower-cubic. The characteristic cubic of the tower, @eq:eig-tower-cubic.

p(lambda) = det(K/k - lambda I) up to sign = lambda^3 - 5 lambda^2 + 6 lambda - 1 (asserted against numpy at four
points), with the roots 0.198, 1.555 and 3.247 (accent dots, asserted against the eigenvalues of K/k). The values
p(0) = -1, p(1) = 1, p(2) = -1 and p(4) = 7 (small dots, asserted) bracket the roots. Drawn for lambda from -0.2 to 4.1,
with p from -3 to 9.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

KM = np.array([[2.0, -1.0, 0.0], [-1.0, 2.0, -1.0], [0.0, -1.0, 1.0]])


def p(x):
    return x ** 3 - 5 * x ** 2 + 6 * x - 1


for x in (0.0, 0.5, 2.0, 3.3):
    assert abs(p(x) + np.linalg.det(KM - x * np.eye(3))) < 1e-9
ROOTS = np.linalg.eigvalsh(KM)
assert np.allclose(np.round(ROOTS, 3), (0.198, 1.555, 3.247)) and np.all(np.abs(p(ROOTS)) < 1e-9)
assert (p(0), p(1), p(2), p(4)) == (-1, 1, -1, 7)
assert p(-0.2) > -3 and p(4.1) < 9

ALT = ("A graph of the cubic p of lambda for lambda from about 0 to 4. It starts below zero at minus 1, rises "
       "through zero at 0.198 to a top of about 1.1 at 0.79, falls back through zero at 1.555 to a bottom near "
       "minus 1.6 at 2.55, and rises through zero at 3.247 to 7 at lambda equal to 4. Accent dots mark the three "
       "roots, and small dots the values at 0, 1, 2 and 4.")


@figure("f3-11-tower-cubic", size=(4.2, 2.5), alt=ALT)
def tower_cubic(c):
    f = ph.Frame(c, (-0.2, 4.1), (-3, 9), box=(0, 0, 5.2, 3.1))
    f.axes(r"\lambda", r"p(\lambda)", xticks=[0, 1, 2, 3, 4], yticks=[-2, 0, 2, 4, 6, 8], over=0.3, xat=-3, yat=-0.2)
    c.path([f(-0.2, 0), f(4.1, 0)], color="muted", width=style.CONSTR)
    f.curve(p, -0.2, 4.1, color="ink", width=style.CURVE)
    for r in ROOTS:
        f.point(r, 0, color="accent", r=2.4)
    c.label(f(ROOTS[0], 0), f"{ROOTS[0]:.3f}", pos="below right", color="accent", gap=3)
    c.label(f(ROOTS[1], 0), f"{ROOTS[1]:.3f}", pos="above right", color="accent", gap=3)
    c.label(f(ROOTS[2], 0), f"{ROOTS[2]:.3f}", pos="below right", color="accent", gap=3)
    for x in (0, 1, 2, 4):
        f.point(x, p(x), r=1.6)
