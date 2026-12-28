"""F6, Chapter 1, fig:prb-four-leptons. The efficiency of four leptons against the efficiency of one.

If each of four leptons is found with the probability eps, independently, all four are found with eps^4. The curve
eps^4 against the line eps, for eps from 0.8 to 1, with the point eps = 0.95, eps^4 = 0.81.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert round(0.95 ** 4, 2) == 0.81 and round(0.9 ** 4, 2) == 0.66 and round(0.98 ** 4, 2) == 0.92

ALT = ("A graph of the efficiency for the whole event, from 0.4 to 1, against the efficiency for one lepton, from 0.8 "
       "to 1. A dashed straight line, labelled one lepton, runs from 0.8 to 1. A curve, labelled four leptons, lies "
       "below it, from 0.41 at 0.8 up to 1 at 1. A dot on the curve at 0.95 reads 0.81.")


@figure("f6-01-four-leptons", size=(FULL, 2.3), aspect="auto", alt=ALT)
def four(c):
    f = ph.Frame(c, (0.8, 1.0), (0.4, 1.0), box=(0, 0, 4.4, 1.8))
    f.axes("\\varepsilon", "\\text{efficiency of the event}", "", "", xticks=[0.8, 0.85, 0.9, 0.95, 1.0],
           yticks=[0.4, 0.6, 0.8, 1.0], grid=False, over=0.1)
    f.curve(lambda e: e, color="ink", width=style.CTRL, dash="dashed")
    c.text(f(0.86, 0.86), "one lepton", pos="above left")
    f.curve(lambda e: e ** 4, color="accent")
    c.text(f(0.88, 0.88 ** 4), "four leptons", pos="below right", color="accent")
    c.segment(f(0.95, 0.4), f(0.95, 0.95 ** 4), color="ink", width=style.CONSTR, dash="dotted")
    f.point(0.95, 0.95 ** 4, r=2.0, color="accent")
    c.label(f(0.95, 0.95 ** 4), "0.81", pos="above left", color="accent")
