"""Q2, Chapter 8, fig:hyd-shells. The radial probability densities of the first six states on one scale.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import NAME, STATES, near, reduced  # noqa: E402

END, TOP = 24, 0.56
for k in (1, 2, 3):
    u = reduced(k, k - 1)
    assert near(max((u(i / 100) ** 2, i / 100) for i in range(2400))[1], k * k, 2)
ALT = ("Six small graphs of the density against the distance from 0 to 24 a, all with the same scale and dashed lines at 1, 4 and 9. 1s is a tall narrow "
       "hill with its top 0.54 exactly at 1. 2s has a tiny bump at 0.8 and a hill at 5.2. 2p has one hill with its top at 4. 3s has two tiny bumps and a low wide hill at 13. "
       "3p has a tiny bump at 3 and a wide hill at 12. 3d has one wide hill with its top at 9.")


@figure("q2-08-shells", size=(FULL, 3.5), panels=6, share=False, cols=3, alt=ALT)
def shells(*panels):
    for i, (p, (n, l)) in enumerate(zip(panels, STATES)):
        p.view(-0.75, 4.35, -0.75, 3.3)
        u = reduced(n, l)
        g = ph.Frame(p, (0, END), (0, TOP), box=(0, 0, 3.8, 2.7))
        g.axes("r/a", r"a\,\lvert u\rvert^2" if i in (0, 3) else "", "", "", xticks=[0, 10, 20], yticks=[0.2, 0.4], over=(0.25, 0.25), grid=False)
        for x in (1, 4, 9):
            p.segment(g(x, 0), g(x, TOP), color="muted", width=style.CTRL, dash="dashed")
        p.path([g(j / 20, u(j / 20) ** 2) for j in range(20 * END + 1)], color="accent", width=style.CURVE)
        p.caption = NAME[n, l]
