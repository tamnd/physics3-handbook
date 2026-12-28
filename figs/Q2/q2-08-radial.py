"""Q2, Chapter 8, fig:hyd-radial. The first six functions R of the distance, each with its own height.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import NAME, STATES, radial  # noqa: E402

END = 20
ALT = ("Six small graphs of R against the distance from 0 to 20 a. 1s falls from its top at the proton to almost zero at 5. 2s falls from its top through zero at 2, has "
       "a shallow trough at 4 and comes back to zero. 2p starts at zero, has its top at 2 and falls slowly. 3s falls through zero at 1.9, has a trough at 3.5, goes "
       "through zero again at 7.1 and has a low wide hill. 3p starts at zero, has a top at 1.8, crosses zero at 6 and has a wide trough. 3d starts flat, has its top at 6 and falls slowly.")


@figure("q2-08-radial", size=(FULL, 3.5), panels=6, share=False, cols=3, alt=ALT)
def radials(*panels):
    for p, (n, l) in zip(panels, STATES):
        p.view(-0.45, 4.35, -0.55, 3.3)
        f = radial(n, l)
        top = max(abs(f(i / 50)) for i in range(50 * END))
        low = min(f(i / 50) for i in range(50 * END)) / top
        g = ph.Frame(p, (0, END), (-0.45, 1.05), box=(0, 0, 3.8, 2.8))
        assert low > -0.45
        g.axes("r/a", "R", "", "", xticks=[5, 10, 15, 20], yticks=[], over=(0.25, 0.25), grid=False)
        p.segment(g(0, 0), g(END, 0), color="muted", width=style.CTRL)
        p.path([g(i / 20, f(i / 20) / top) for i in range(20 * END + 1)], color="accent", width=style.CURVE)
        p.caption = NAME[n, l]
