"""Q2, Chapter 9, fig:spn-ex-bars. The chances along three axes for three beams. No state gives the third set.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import bar, mean, near, spin  # noqa: E402

BEAMS = {"A": (0.8, 0.9, 0.5), "B": (0.8, 0.5, 0.9), "C": (0.9, 0.5, 0.9)}
for name, state in (("A", spin(90, math.degrees(math.atan2(0.8, 0.6)))), ("B", spin(math.degrees(math.atan2(0.6, 0.8))))):
    assert all(near((1 + m) / 2, p, 9) for m, p in zip(mean(state), BEAMS[name]))
assert near(sum((2 * p - 1) ** 2 for p in BEAMS["C"]), 1.28, 9)
ALT = ("Three pictures with three bars each, for magnets along x, y and z. Beam A: 0.8, 0.9 and 0.5. Beam B: 0.8, 0.5 and "
       "0.9. Beam C: 0.9, 0.5 and 0.9.")


@figure("q2-09-ex-bars", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def ex_bars(*panels):
    for c, (name, chances) in zip(panels, BEAMS.items()):
        g = ph.Frame(c, (0, 3), (0, 1.25), box=(0, 0, 2.9, 2.6))
        g.axes("", "P_+", "", "", xticks=[], yticks=[0, 0.5, 1], over=(0.12, 0.1), grid=False)
        for i, (p, axis) in enumerate(zip(chances, "xyz")):
            x, y = g(i + 0.5, 0)
            bar(c, x, y, g(0, p)[1] - y, 0.55)
            c.label(g(i + 0.5, p), f"{p:.1f}", pos="above", size="footnotesize", gap=3)
            c.label(g(i + 0.5, 0), axis, pos="below", gap=4)
        c.caption = f"beam {name}"
