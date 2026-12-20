"""E1, Chapter 12, fig:mxw-no-monopole. Gauss's law for B (eq:mxw-int-no-monopole). (a) A long straight wire seen
end on, with the current out of the page: its lines of B are closed circles (anticlockwise, the right-hand rule). A
closed surface S, drawn as its section, beside the wire: each circle that enters S also leaves it, so the flux out of
S is zero, wherever S is. (b) What a magnetic charge would look like: lines of B that start at one point and leave
every closed surface round it (dashed, because no such charge has been found; rem:mxw-monopole)."""

import math

import numpy as np
from _e1_12 import blob, loop_arrow, odot

from phb.figlib import FULL, figure, style

ALT = ("Two panels. (a) A wire seen end on, with its current coming out of the page, is surrounded by four "
       "circular lines of B that go anticlockwise. A dashed closed surface to the right of the wire is crossed by "
       "three of the circles; each circle enters the surface on one side and leaves it on the other. (b) A point "
       "marked as a magnetic charge sends dashed straight lines of B out in all directions, through a dashed "
       "closed surface round it. A note says that no magnetic charge has been found.")


@figure("e1-12-no-monopole", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def no_monopole(a, b):
    for p in (a, b):
        p.view(-1.6, 1.6, -1.15, 1.15)

    odot(a, (-0.55, 0), r=0.08)
    a.label((-0.55, -0.08), "I", pos="below")
    for k, r in enumerate((0.3, 0.55, 0.8, 1.05)):
        a.circle((-0.55, 0), r, color="accent", width=style.VECTOR)
        loop_arrow(a, (-0.55, 0), r, 90 + 25 * k, cw=False, color="accent")
        loop_arrow(a, (-0.55, 0), r, 270 + 25 * k, cw=False, color="accent")
    s = blob((0.35, 0.05), 0.42, wobble=0.12, n=3, turn=0.4)
    a.path(s, color="mutedtext", width=style.VECTOR, dash="dashed", closed=True)
    a.label(s[30], "S", pos="above right", color="mutedtext")
    a.label((-1.25, 0.95), r"\mathbf{B}", pos="center", color="accent")
    a.caption = "closed lines: zero flux"

    for k in range(10):
        t = 2 * math.pi * (k + 0.5) / 10
        u = np.array([math.cos(t), math.sin(t)])
        b.path([0.12 * u, 1.05 * u], color="accent", width=style.VECTOR, dash="dashed")
        b.arrow(0.62 * u, 0.7 * u, color="accent")
    b.point((0, 0), color="accent", hollow=True, r=2.6)
    b.circle((0, 0), 0.45, color="mutedtext", width=style.VECTOR, dash="dashed")
    b.label((0.32, -0.32), "S", pos="below right", color="mutedtext")
    b.text((-1.15, 1.0), "never found", color="mutedtext", size="footnotesize")
    b.caption = "a magnetic charge"
