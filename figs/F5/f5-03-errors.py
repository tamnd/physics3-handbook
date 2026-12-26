"""F5, Chapter 3, fig:rts-errors. The error against the number of evaluations for three methods on Kepler's equation.

f(E) = E - e sin E - M for Encke on 1 January 2027 (f of _f5_03), with the root of _f5_03. Hollow dots: Bisect on
[-pi, 0] with tol 1e-12, the midpoint of the bracket after k halvings, at k evaluations. Filled dots: Newton from
-pi, the guess after n steps, at 2n evaluations (f and f'). Crosses: Secant from -pi and 0, the new point of step k,
at k evaluations. The evaluations at the starting points are not counted. The last guesses of Newton (step 7) and of the
secant method (step 10) are within two units in the last place of the root, the limit of float64, and are left out.
"""

import math

from _f5_03 import BIS, BIS_X, NEWTON, ROOT, SECANT, ULP

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BIS_E = [abs(BIS[k][2] - ROOT) for k in range(1, len(BIS))] + [abs(BIS_X - ROOT)]
NEW_E = [abs(x - ROOT) for x in NEWTON[1:]]
SEC_E = [abs(x - ROOT) for x in SECANT]
assert len(BIS_E) == 42 and NEW_E[-1] <= ULP and SEC_E[-1] <= ULP and min(BIS_E) > 1e-14


def lg(x):
    return math.log10(x)


ALT = ("A graph of the size of the error on a logarithmic scale, from 10 to the -16 to 1, against the number of "
       "evaluations, from 0 to 44. Hollow dots, labelled bisection, fall along a sloping line, with ups and downs, "
       "from between 0.05 and 0.4 at the first evaluations to about 10 to the -13 at 42. Filled dots, labelled "
       "Newton, at 2, 4, 6, 8, 10 and 12 evaluations, fall slowly and then steeply, to about 10 to the -14 at 12. "
       "Crosses, labelled secant, at 1 to 9 evaluations, fall slowly and then steeply, to about 10 to the -15 at 9.")


def cross(c, g, x, y, s=0.09):
    p = g(x, y)
    c.segment((p[0] - s, p[1] - s), (p[0] + s, p[1] + s), color="accent", width=style.VECTOR)
    c.segment((p[0] - s, p[1] + s), (p[0] + s, p[1] - s), color="accent", width=style.VECTOR)


@figure("f5-03-errors", size=(FULL, 2.5), aspect="auto", alt=ALT)
def errors(c):
    g = ph.Frame(c, (-1, 45), (-16.5, 0.8), box=(0, 0, 3.8, 2.0))
    g.axes("\\text{evaluations}", "|\\text{error}|", "", "", xticks=[0, 10, 20, 30, 40],
           yticks=[-16, -12, -8, -4, 0], yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"],
           grid=False, xat=-16.5, yat=-1)
    for k, e in enumerate(BIS_E, start=1):
        g.point(k, lg(e), r=1.5, hollow=True)
    for n, e in enumerate(NEW_E, start=1):
        if e > ULP:
            g.point(2 * n, lg(e), r=1.8)
    for k, e in enumerate(SEC_E, start=1):
        if e > ULP:
            cross(c, g, k, lg(e))
    c.text(g(30, lg(BIS_E[29])), "bisection", pos="above right")
    c.text(g(12, lg(NEW_E[5])), "Newton", pos="right")
    c.text(g(6, lg(SEC_E[5])), "secant", pos="left", color="accent")
