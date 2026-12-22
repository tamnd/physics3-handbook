"""T1, Chapter 2, fig:gas-boyle-data. Boyle's 25 readings of 1662, from _t1_02.

(a) The pressure D of the trapped air in inches of mercury against its length A in quarter inches, with the
hyperbola D = 1407 / A. (b) The same pressure against 1/A, with the line through the origin of slope 1407, the
least-squares fit (asserted in _t1_02).
"""

from _t1_02 import A, D, SLOPE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K = round(SLOPE)

ALT = ("Two graphs of Boyle's 25 readings of 1662. (a) The pressure of the trapped air in inches of mercury, from "
       "29 to 118, against the length of the air in quarter inches, from 12 to 48: the points fall along a "
       "hyperbola. (b) The same pressures against one over the length: the points lie close to a straight line "
       "through the origin.")


@figure("t1-02-boyle-data", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def boyle_data(a, b):
    f = ph.Frame(a, (0, 50), (0, 125), box=(0, 0, 2.2, 1.9))
    f.axes("l", "p", "", "in\\ Hg", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 25, 50, 75, 100, 125], over=0.15)
    f.curve(lambda x: K / x, 11.5, 49.5, color="muted", width=style.VECTOR)
    for x, y in zip(A, D):
        f.point(x, y, color="accent", r=1.9)
    a.caption = "against the length"

    g = ph.Frame(b, (0, 0.09), (0, 125), box=(0, 0, 2.2, 1.9))
    g.axes("1/l", "p", "", "in\\ Hg", xticks=[0, 0.03, 0.06, 0.09], yticks=[0, 25, 50, 75, 100, 125], over=0.15)
    g.curve(lambda x: K * x, 0.0, 0.088, color="muted", width=style.VECTOR)
    for x, y in zip(A, D):
        g.point(1 / x, y, color="accent", r=1.9)
    b.caption = "against one over the length"
