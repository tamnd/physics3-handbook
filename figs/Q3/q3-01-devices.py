"""Q3, Chapter 1, fig:sym-devices. Two magnets in a row seen along the beam, both turned, and only the second one turned.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import bar, chance, near, polar, spin  # noqa: E402

SETS = [(90, 30, "as it was"), (50, -10, "both turned"), (90, -10, "one turned")]
SHARE = [chance(spin(a), spin(b)) for a, b, _ in SETS]
assert near(SHARE[0], 0.75, 9) and near(SHARE[1], 0.75, 9) and near(SHARE[2], 0.413, 3)
ALT = ("Three pictures. Each has a circle with two arrows from its centre, marked 1 and 2, and a bar beside it on a scale from 0 to 1. Picture a: "
       "arrow 1 points up, arrow 2 lies 60 degrees to the right of it, and the bar is 0.75 high. Picture b: both arrows are turned by 40 "
       "degrees to the right, and the bar is 0.75 high again. Picture c: arrow 1 points up as in a, and arrow 2 is turned as in b. "
       "The angle is 100 degrees, and the bar is 0.41 high.")


@figure("q3-01-devices", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def devices(*cs):
    for c, (a, b, words), h in zip(cs, SETS, SHARE, strict=True):
        c.circle((0, 0), 1.0, color="muted", width=style.AXIS)
        for t, old, name, color in ((a, 90, "1", "ink"), (b, 30, "2", "accent")):
            if t != old:
                c.segment((0, 0), polar(0.95, old), color="muted", width=style.AXIS, dash="dashed")
            c.arrow((0, 0), polar(0.95, t), color=color, width=style.CURVE)
            c.label(polar(1.22, t), name, pos="center", color=color, size="footnotesize")
        c.path([polar(0.3, b + i * (a - b) / 20) for i in range(21)], color="ink", width=style.AXIS)
        c.label(polar(0.36, (a + b) / 2), rf"{a - b}°", pos="right", size="footnotesize", gap=2)
        c.segment((2.0, -0.95), (2.7, -0.95), color="ink", width=style.AXIS)
        c.region([(2.1, -0.95), (2.6, -0.95), (2.6, 0.95), (2.1, 0.95)], color="light", k=0.4, edge="muted")
        bar(c, 2.35, -0.95, 1.9 * h)
        c.label((2.35, 0.95), f"{h:.2f}", pos="above", size="footnotesize", gap=3)
        c.view(-1.3, 2.9, -1.3, 1.45)
        c.caption = words
