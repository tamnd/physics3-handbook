"""Q2, Chapter 4, fig:qho-ladder. The rungs 0 to 4 with the factors of eq:qho-roots, and the step from n = 1 to n =
2: xi psi_1, the derivative of psi_1 and their difference.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import state  # noqa: E402

def slope(x):
    return (state(1, x + 1e-5) - state(1, x - 1e-5)) / 2e-5


assert all(abs(x * state(1, x) - slope(x) - 2 * state(2, x)) < 1e-6 for x in (0.0, 0.7, 2.3))
ALT = ("Panel a: five level lines at equal distances, psi 0 to psi 4 from the bottom up. On the right side an arrow "
       "leads up from each line to the next, with the factors root 1, root 2, root 3 and root 4. On the left side "
       "arrows lead down with the same factors. From psi 0 one more arrow leads down to a grey zero. Panel b: three "
       "curves against x from minus 4 to 4. The dashed one has two hills and touches zero in the middle. The dotted "
       "one is 1.06 high in the middle and has a valley on each side. The solid one, dashed minus dotted, has a "
       "valley of minus 1.06 in the middle, a hill of 1.2 on each side, and two nodes.")


@figure("q2-04-ladder", size=(FULL, 3.0), panels=2, alt=ALT)
def ladder(a, b):
    gap = 0.92
    for n in range(5):
        y = n * gap
        a.segment((0.6, y), (3.8, y), color="ink", width=style.VECTOR)
        a.label((0.5, y), rf"\psi_{n}", pos="left", size="footnotesize")
        if n < 4:
            root = rf"\sqrt{{{n + 1}}}"
            a.arrow((3.0, y + 0.06), (3.0, y + gap - 0.06), color="accent", width=style.VECTOR)
            a.label((3.05, y + gap / 2), root, pos="right", size="footnotesize")
            a.arrow((1.4, y + gap - 0.06), (1.4, y + 0.06), color="ink", width=style.VECTOR)
            a.label((1.35, y + gap / 2), root, pos="left", size="footnotesize")
    a.arrow((1.4, -0.06), (1.4, -0.5), color="muted", width=style.CTRL)
    a.label((1.4, -0.55), "0", pos="below", color="muted", size="footnotesize")
    a.label((1.4, 4 * gap), r"\hat{a}", pos="above")
    a.label((3.0, 4 * gap), r"\hat{a}^\dagger", pos="above")
    g = ph.Frame(b, (-4, 4), (-1.3, 1.4), box=(0, -0.6, 4.4, 4.6))
    g.axes(r"\xi", "", "", "", xticks=[-4, -2, 0, 2, 4], yticks=[-1, 0, 1], over=(0.12, 0.1))
    b.segment(g(-4, 0), g(4, 0), color="muted", width=style.CTRL)
    g.curve(lambda x: x * state(1, x), n=200, color="ink", dash="dashed")
    g.curve(slope, n=200, color="ink", dash="dotted")
    g.curve(lambda x: 2 * state(2, x), n=200, color="accent")
    a.caption, b.caption = "the ladder", "one step up"
