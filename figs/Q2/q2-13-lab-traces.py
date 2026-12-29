"""Q2, Chapter 13, fig:tdp-lab-traces. The swings of the two pendulums of the lab for equal and for unequal threads.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13b import near, share, swings  # noqa: E402

END = 60
assert near(share(0), 1, 9) and near(share(0.03), 0.44, 2)
ALT = ("Two graphs of the places of two pendulums against the time from 0 to 60 seconds, each with a black trace for pendulum 1 above and a red one for pendulum 2 below. "
       "Picture a: the black swing shrinks to nothing at 29 seconds and is large again at 57, and the red one does the opposite. "
       "Picture b: the black swing shrinks to three quarters at 20 seconds and is large again at 40. The red swing grows to two thirds and dies away twice as often.")


@figure("q2-13-lab-traces", size=(FULL, 3.4), panels=2, cols=1, share=False, alt=ALT)
def traces(a, b):
    for c, dl in ((a, 0), (b, 0.03)):
        f = ph.Frame(c, (0, END), (-3.4, 1.2), box=(0, 0, 10, 2.7))
        f.axes("t", "", "s", "", xticks=(0, 10, 20, 30, 40, 50, 60), yticks=(-2.2, 0), yticklabels=("2", "1"), over=(0.25, 0.1))
        data = [(0.1 * k, swings(dl, 0.1 * k)) for k in range(10 * END + 1)]
        c.path([f(t, x) for t, (x, _) in data], color="ink", width=style.AXIS)
        c.path([f(t, -2.2 + y) for t, (_, y) in data], color="accent", width=style.AXIS)
    a.caption, b.caption = "equal lengths", r"pendulum 2 longer by $3\,\mathrm{cm}$"
