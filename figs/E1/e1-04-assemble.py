"""E1, Chapter 4, fig:pot-assemble. Three charges brought in from far away, one at a time (ex:pot-assemble).

q1 = q2 = +2.0 nC and q3 = -2.0 nC on the corners of an equilateral triangle with the side a = 10 cm. The work to
bring each charge is its charge times the potential of the charges already there: W1 = 0, W2 = k q1 q2/a = +0.36 uJ,
W3 = k q3 (q1 + q2)/a = -0.72 uJ. The sum is U = -0.36 uJ, the sum over the three pairs of eq:pot-system-energy.
"""

import math

import numpy as np
from _e1_04 import K

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

q, a = 2.0e-9, 0.10
W1, W2, W3 = 0.0, K * q * q / a, K * (-q) * (2 * q) / a
U = sum(K * qi * qj / a for qi, qj in ((q, q), (q, -q), (q, -q)))
assert abs(W1 + W2 + W3 - U) < 1e-20 and round(W2 * 1e6, 2) == 0.36 and round(U * 1e6, 2) == -0.36

P1, P2, P3 = (0.0, 0.0), (1.4, 0.0), (0.7, 1.4 * math.sqrt(3) / 2)
ALT = ("Three panels show the same triangle of charges being built. In the first, a positive charge q1 is carried "
       "from far away to a corner; nothing else is there, so the work is zero. In the second, a positive charge q2 "
       "comes in to the second corner, pushed against the repulsion of q1; the work is plus 0.36 microjoules. In the "
       "third, a negative charge q3 comes in to the top corner, pulled by both; the work is minus 0.72 microjoules. "
       "The total energy of the set is minus 0.36 microjoules.")


@figure("e1-04-assemble", size=(FULL, 2.0), panels=3, alt=ALT)
def assemble(a1, a2, a3):
    steps = ((a1, [(q, P1)], (q, P1), (-0.6, 1.0), r"W_1 = 0"),
             (a2, [(q, P1), (q, P2)], (q, P2), (2.0, 1.0), r"W_2 = +0.36\ \mu\mathrm{J}"),
             (a3, [(q, P1), (q, P2), (-q, P3)], (-q, P3), (1.75, 1.75), r"W_3 = -0.72\ \mu\mathrm{J}"))
    for c, present, (qn, pn), far, w in steps:
        c.view(-0.8, 2.2, -0.75, 1.85)
        for p, r in ((P1, P2), (P2, P3), (P3, P1)):
            c.path([p, r], color="light", width=style.CONSTR, dash="dotted")
        d = np.subtract(pn, far)
        end = np.add(far, d * (1 - 0.17 / math.hypot(*d)))         # stop short of the circle of the charge
        c.path([far, end], color="accent", width=style.VECTOR, dash="dashed", arrow="->")
        for qi, p in present:
            ph.charge(c, p, qi, r=0.12)
        names = {P1: "q_1", P2: "q_2", P3: "q_3"}
        for _, p in present:
            c.label(p, names[p], pos="below" if p != P3 else "left", gap=6, size="footnotesize")
        c.label((0.7, -0.45), w, pos="below", gap=0)
    a1.caption = r"bring $q_1$"
    a2.caption = r"bring $q_2$"
    a3.caption = r"bring $q_3$"
