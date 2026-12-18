"""E1, Chapter 2, fig:efl-test-charge. The field is the force per unit test charge. A source charge +Q; at the point P
the field E points away from Q. (a) A positive test charge q0 feels F = q0 E along E. (b) A negative test charge
feels F against E. The lines of Q are drawn faint for orientation."""

import numpy as np

from _e1_02 import charge, test_charge

from phb.figlib import WIDE, figure

ALT = ("Two panels with a positive source charge Q on the left and a point P to its upper right. In both panels an "
       "arrow E at P points away from Q. In the first panel a positive test charge at P feels a force F along E; in "
       "the second a negative test charge feels a force F of the same size in the opposite direction.")

Q = np.array([0.0, 0.0])
P = np.array([2.6, 1.5])
U = (P - Q) / np.linalg.norm(P - Q)


@figure("e1-02-test-charge", size=(WIDE, 1.9), panels=2, alt=ALT)
def test(a, b):
    for c, sign in ((a, 1), (b, -1)):
        c.view(-0.8, 4.4, -1.0, 2.9)
        for k in range(12):
            t = 2 * np.pi * (k + 0.5) / 12
            d = np.array([np.cos(t), np.sin(t)])
            c.segment(Q + 0.35 * d, Q + 5 * d, color="light", width=0.5)
        charge(c, Q, 1, r=0.24, label="Q", pos="below left")
        c.arrow(P, P + 1.1 * U, color="ink", label=r"\mathbf{E}", pos="above left")
        c.arrow(P, P + sign * 0.8 * U, color="accent", width=1.2,
                label=r"\mathbf{F} = q_0\mathbf{E}", pos="below right" if sign > 0 else "below left")
        test_charge(c, P, r=0.12)
        c.label(P, r"q_0 > 0" if sign > 0 else r"q_0 < 0", pos="above left", gap=6)
