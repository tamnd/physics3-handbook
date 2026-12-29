"""Q2, Chapter 10, fig:idp-ex-mystery. Ten elements in a row without their names, for the exercise idp-mystery.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import ions, near  # noqa: E402

E = [e for z, _, e in ions(54) if 29 <= z <= 38]
assert E[7] == max(E) and E[8] == min(E) and near(E[1] - E[2], 3.4, 0.05)
ALT = ("Ten points with the numbers 1 to 10. The energies in electronvolts are 7.7, 9.4, 6.0, 7.9, 9.8, 9.75, 11.8, 14.0, 4.2 and "
       "5.7.")


@figure("q2-10-ex-mystery", size=(0.9 * FULL, 2.7), alt=ALT)
def mystery(c):
    g = ph.Frame(c, (0.5, 10.5), (0, 15), box=(0, 0, 7.6, 3.6))
    g.axes(r"\text{element}", "E", "", "eV", xticks=range(1, 11), yticks=range(0, 16, 3), over=(0.15, 0.35))
    c.path([g(k, e) for k, e in enumerate(E, 1)], color="muted", width=style.CTRL)
    for k, e in enumerate(E, 1):
        g.point(k, e, color="accent", r=2.4)
