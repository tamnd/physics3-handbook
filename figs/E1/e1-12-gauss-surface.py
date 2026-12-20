"""E1, Chapter 12, fig:mxw-gauss-surface. Gauss's law (eq:mxw-int-gauss) on a closed surface S of any shape, drawn as
its section. (a) A positive charge inside: every field line crosses S once, outward, along the outward normal side,
so the flux is Q/eps0. (b) The same charge outside S: each line that crosses S goes in once and out once, so the flux
out of S is zero. Short grey arrows are the outward normals dA."""

import numpy as np
from _e1_12 import blob, outward_normal

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A positive charge sits inside a closed surface of an irregular, rounded shape, drawn "
       "dashed. Straight field lines of E leave the charge in all directions, and each one crosses the surface "
       "once, outward. Short arrows on the surface mark its outward normals dA. (b) The same charge sits to the "
       "left of a smaller closed surface. Some of its field lines pass through the surface: each one enters on "
       "the left side and leaves on the right side.")

BOX = (-1.6, 1.6, -1.15, 1.15)


def normals(c, pts, idx, length=0.22):
    for i in idx:
        n = outward_normal(pts, i)
        c.arrow(pts[i], pts[i] + length * n, color="mutedtext", width=style.CTRL)


@figure("e1-12-gauss-surface", size=(FULL, 2.4), panels=2, cols=2, alt=ALT)
def gauss_surface(a, b):
    a.view(*BOX)
    ph.field_lines(a, [(1, (0, 0))], n=12, box=BOX, start=0.2)
    s = blob((0, 0), 0.72, wobble=0.14, n=3, turn=0.6)
    a.path(s, color="mutedtext", width=style.VECTOR, dash="dashed", closed=True)
    normals(a, s, (15, 75, 135))
    a.label(s[45], "S", pos="above left", color="mutedtext")
    a.label(s[15] + 0.22 * outward_normal(s, 15), r"\mathrm{d}\mathbf{A}", pos="right", color="mutedtext")
    a.label((1.05, 0.95), r"\mathbf{E}", pos="center")
    a.caption = "charge inside: flux out"

    b.view(*BOX)
    ph.field_lines(b, [(1, (-1.05, 0))], n=12, box=BOX, start=0.2)
    s = blob((0.55, 0), 0.5, wobble=0.12, n=3, turn=0.6)
    b.path(s, color="mutedtext", width=style.VECTOR, dash="dashed", closed=True)
    normals(b, s, (0, 90))
    b.label(s[45], "S", pos="above", color="mutedtext")
    b.text((0.0, -0.62), "in", color="ink", size="footnotesize")
    b.text((1.15, -0.62), "out", color="ink", size="footnotesize")
    b.caption = "charge outside: zero flux"
