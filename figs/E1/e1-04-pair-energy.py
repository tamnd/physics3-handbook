"""E1, Chapter 4, fig:pot-pair-energy. U = k q1 q2 / r for like and unlike charges.

The energy is in units of k|q1 q2|/r0 and the distance in units of r0: like charges give U = 1/x, unlike charges
U = -1/x. The curves are cut at |U| = 4.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of potential energy U against distance r. The curve for like charges is above the axis; it is high at "
       "small r and falls toward zero. The dashed curve for unlike charges is its mirror image below the axis; it is "
       "deep at small r and rises toward zero.")


@figure("e1-04-pair-energy", size=(WIDE, 2.6), alt=ALT)
def pair_energy(c):
    f = ph.Frame(c, (0, 4), (-4, 4), box=(0, 0, 4.6, 3.2))
    f.axes("r/r_0", r"U\;/\;(k|q_1q_2|/r_0)", xticks=[1, 2, 3, 4], yticks=[-4, -2, 0, 2, 4])
    c.path([f(0, 0), f(4, 0)], color="ink", width=style.CONSTR)          # U = 0, the pair far apart
    f.curve(lambda x: 1 / x, 0.25, 4, color="accent", label=r"q_1q_2 > 0", at=0.18, pos="above right")
    f.curve(lambda x: -1 / x, 0.25, 4, color="ink", dash="dashed", label=r"q_1q_2 < 0", at=0.18, pos="below right")
    assert abs(f(1, 1)[1] - f(1, -1)[1] - 2 * 0.4) < 1e-9
