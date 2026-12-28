"""Q2, Chapter 5, fig:brk-third. The two steps through a middle film at 30 degrees, and eq:brk-third, the part of the light
that passes the middle film and the last one.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket, third  # noqa: E402

ALT = ("Picture a: three arrows of length 1 start at one point, along 0, 30 and 90 degrees. The one at 30 "
       "degrees is red. A dashed line leads from the tip of the first arrow to its foot on the line of the "
       "second, and another dashed line from the tip of the second to its foot on the line of the third. The two "
       "shadows are labelled cosine 30 and cosine 60 degrees. Picture b: a curve against the angle of the middle "
       "film from 0 to 90 degrees. It starts at zero, rises to 0.25 at 45 degrees and falls back to zero. Dots "
       "mark 0.10 at 20 degrees and 0.25 at 45 degrees.")
S = 2.7


@figure("q2-05-third", size=(FULL, 2.3), panels=2, alt=ALT)
def third_film(a, b):
    k = math.cos(math.radians(30))
    m = tuple(S * v for v in ket(30))
    foot, last = (k * m[0], k * m[1]), (0, 0.5 * S)
    a.segment((S, 0), foot, color="muted", dash="dashed", width=style.VECTOR)
    a.segment(m, last, color="muted", dash="dashed", width=style.VECTOR)
    a.arrow((0, 0), (S, 0), color="ink", width=style.VECTOR)
    a.arrow((0, 0), (0, S), color="ink", width=style.VECTOR)
    a.arrow((0, 0), m, color="accent", width=style.CURVE)
    a.point(foot)
    a.point(last)
    a.label((S, 0), r"0^\circ", pos="right", size="footnotesize")
    a.label(m, r"30^\circ", pos="right", size="footnotesize")
    a.label((0, S), r"90^\circ", pos="above", size="footnotesize")
    a.label((0.27 * S, 0.36 * S), r"\cos 30^\circ", pos="center", size="footnotesize")
    a.label((0, 0.25 * S), r"\cos 60^\circ", pos="left", size="footnotesize", gap=4)
    g = ph.Frame(b, (0, 90), (0, 0.3), box=(0, 0, 4.4, 3.0))
    g.axes(r"\theta", "P", "deg", "", xticks=[0, 20, 45, 70, 90], yticks=[0, 0.1, 0.2, 0.25], over=(0.12, 0.1))
    g.curve(third, n=180, color="accent")
    for t in (20, 45):
        b.segment(g(t, 0), g(t, third(t)), color="muted", width=style.CTRL, dash="dashed")
        b.segment(g(0, third(t)), g(t, third(t)), color="muted", width=style.CTRL, dash="dashed")
        g.point(t, third(t))
    a.caption, b.caption = "two steps", "all angles of the middle film"
