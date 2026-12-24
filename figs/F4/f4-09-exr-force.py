"""F4, Chapter 9, fig:lgd-exr-force. The pull of a metal ball on a nearby charge, exr:lgd-image-force.

The ball a = 5 cm, the charge q = 1 nC at the distance d from its centre, d from 5.5 to 100 cm, on log scales. A
grounded ball pulls with F = k q^2 a d/(d^2 - a^2)^2 (accent); an insulated neutral ball, which adds the charge
+q a/d at the centre, with F = k q^2 a (d/(d^2 - a^2)^2 - 1/d^3) (dashed). At d = 10 cm they are 7.99e-7 N and
3.50e-7 N (asserted). The thin lines are the far forms k q^2 a/d^3 and 2 k q^2 a^3/d^5; at d = 1 m each is within
1 % of its curve (asserted). Labels 1/d^3 (above) and 1/d^5 (below) mark the thin lines at d = 60 cm.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

K = 8.9875517874e9
Q, A = 1e-9, 0.05
KQ2 = K * Q * Q


def grounded(d):
    return KQ2 * A * d / (d * d - A * A) ** 2


def neutral(d):
    return KQ2 * A * (d / (d * d - A * A) ** 2 - 1 / d ** 3)


def far3(d):
    return KQ2 * A / d ** 3


def far5(d):
    return 2 * KQ2 * A ** 3 / d ** 5


assert abs(grounded(0.1) / 7.99e-7 - 1) < 1e-3 and abs(neutral(0.1) / 3.50e-7 - 1) < 2e-3
assert abs(grounded(1.0) / far3(1.0) - 1) < 0.01 and abs(neutral(1.0) / far5(1.0) - 1) < 0.01
D = np.geomspace(0.055, 1.0, 600)
LG = np.log10

ALT = ("Log scales: the distance of the charge from the centre of the ball, from 5 to 100 centimetres, across, and "
       "the force from 10 to the minus 12 to 10 to the minus 4 newtons up. The highlighted force of the grounded "
       "ball and the dashed force of the neutral ball both shoot up near 5 centimetres. Further out they become "
       "straight lines: the grounded one follows a thin line of slope minus 3, the neutral one falls faster along "
       "a thin line of slope minus 5, so at 1 metre it is about 200 times weaker.")


@figure("f4-09-exr-force", size=(WIDE, 2.4), alt=ALT)
def exr_force(c):
    f = ph.Frame(c, (LG(5), 2), (-12, -4), box=(0, 0, 3.0, 1.8))
    f.axes("d", "F", "cm", "N", xticks=[LG(t) for t in (5, 10, 20, 50, 100)], yticks=[-12, -10, -8, -6, -4],
           xticklabels=["5", "10", "20", "50", "100"],
           yticklabels=["10^{-12}", "10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}"], grid=False)
    X = LG(D * 100)
    f.curve((X, LG(far3(D))), color="muted", width=style.CONSTR)
    f.curve((X, LG(far5(D))), color="muted", width=style.CONSTR)
    f.curve((X, LG(neutral(D))), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((X, LG(grounded(D))), color="accent", width=style.CURVE)
    c.label(f(LG(60), LG(far3(0.6))), "1/d^3", pos="above right", size="small", gap=3)
    c.label(f(LG(60), LG(far5(0.6))), "1/d^5", pos="below left", size="small", gap=3)
