"""Q2, Chapter 6, fig:cmt-three-wells. The common states of the energy and the mirror for three wells in a row.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import act, comm  # noqa: E402

H, M = [[0, -1, 0], [-1, 0, -1], [0, -1, 0]], [[0, 0, 1], [0, 1, 0], [1, 0, 0]]
R = math.sqrt(2)
S = [((0.5, R / 2, 0.5), -R, 1), ((1 / R, 0, -1 / R), 0, -1), ((0.5, -R / 2, 0.5), R, 1)]
assert comm(H, M) == [[0] * 3] * 3
assert all(abs(p - e * q) < 1e-12 for s, e, _ in S for p, q in zip(act(H, s), s))
assert all(abs(p - m * q) < 1e-12 for s, _, m in S for p, q in zip(act(M, s), s))
ALT = ("Three pictures with bars over three wells. a: three bars upwards, the middle one the tallest. The energy is minus "
       "root 2 and M is plus 1. b: the left bar goes up, the right one goes down with the same length, and the middle is "
       "empty. The energy is 0 and M is minus 1. c: the outer bars go up and the middle one down. The energy is root 2 "
       "and M is plus 1.")


@figure("q2-06-three-wells", size=(FULL, 2.0), panels=3, share=True, alt=ALT)
def wells(*canvases):
    names = (r"-\sqrt2", "0", r"+\sqrt2")
    for c, (s, _, m), e in zip(canvases, S, names):
        c.segment((-0.6, 0), (2.6, 0), color="ink", width=style.AXIS)
        for i, a in enumerate(s):
            c.label((i, -1.0), str(i + 1), pos="below", size="footnotesize", gap=3)
            if a:
                c.region([(i - 0.27, 0), (i + 0.27, 0), (i + 0.27, a), (i - 0.27, a)], color="accent" if a > 0 else "muted",
                         k=0.45, edge="ink")
        c.label((1, 1.35), f"E = {e}", pos="center", size="footnotesize")
        c.label((1, 1.0), f"M = {'+' if m > 0 else '-'}1", pos="center", size="footnotesize")
        c.view(-0.8, 2.8, -1.4, 1.6)
    for c, w in zip(canvases, ("one hill", "a node in the middle", "two nodes")):
        c.caption = w
