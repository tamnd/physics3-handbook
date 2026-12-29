"""Q2, Chapter 9, fig:spn-six. The six states of the three axes as pairs of hands.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import STATES, clock, ket  # noqa: E402

ALT = ("Six pairs of clocks in two rows, for plus and minus z, x and y. Plus z has a long hand to the right on the first "
       "clock and nothing on the second, minus z the other way round. In the other four pairs both hands have the same shorter "
       "length and the first one points to the right. The second one points to the right for plus x, to the left for minus x, "
       "up for plus y and down for minus y.")


@figure("q2-09-six", size=(FULL, 2.6), alt=ALT)
def six(c):
    for i, axis in enumerate("zxy"):
        for j, sign in enumerate("+-"):
            x, y, s = 4.1 * i, -2.3 * j, STATES[sign + axis]
            clock(c, (x, y), s[0], 0.72)
            clock(c, (x + 1.65, y), s[1], 0.72)
            c.label((x + 0.825, y - 0.72), ket(sign + axis), pos="below", gap=3)
    c.view(-0.9, 10.75, -3.65, 0.85)
