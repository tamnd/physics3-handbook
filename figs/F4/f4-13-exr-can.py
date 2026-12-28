"""F4, Chapter 13, fig:var-exr-can. Three paths of an ant on a can, and the side of the can laid flat.

The can of exr:var-can-helix: radius 3.3 cm, height 11.5 cm, drawn in centimetres in an oblique view where a circle
of the rim shows as an ellipse of half heights 0.3 r. A is on the bottom rim at the angle -pi/2 - 0.7 (front, a little
to the left), B on the top rim opposite it. (a) The helix (accent) half round the can to the right, rising evenly; up
the side and across the lid through its centre; half round the bottom rim to the left and up the back. Parts behind
the can are dashed. Lengths 15.5, 18.1 and 21.9 cm.
(b) The side cut along the line through A and laid flat: a rectangle 2 pi r = 20.7 cm by 11.5 cm with A at both
bottom corners and B at the top middle; the helix is the straight line from A to B, sqrt((pi r)^2 + h^2) = 15.5 cm.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

RC, HC, SQ = 3.3, 11.5, 0.3
PA = -math.pi / 2 - 0.7
L_HELIX = math.hypot(math.pi * RC, HC)
L_LID = HC + 2 * RC
L_RIM = math.pi * RC + HC
assert [round(v, 1) for v in (L_HELIX, L_LID, L_RIM)] == [15.5, 18.1, 21.9]

ALT = ("(a) A can drawn in a slanted view, with A on the front of the bottom rim, a little to the left, and B on the "
       "top rim opposite A. Three paths join them: a helix that winds half round the can to the right, rising evenly; "
       "a path straight up the side and across the lid; and a path half round the bottom rim and straight up the "
       "back. (b) The side of the can cut open along the line through A and laid flat as a rectangle, pi r wide from "
       "A to the point below B and h high. A appears at both bottom corners and B at the top middle; the helix is the "
       "straight line from A to B.")


def rim(psi, z):
    psi = np.atleast_1d(np.asarray(psi, float))
    return np.stack([RC * np.cos(psi), SQ * RC * np.sin(psi) + z], axis=1)


def visible(c, pts, front, **kw):
    """Draw pts solid where front is true and dashed where it is not."""
    k = 0
    while k < len(pts) - 1:
        j = k
        while j < len(pts) - 1 and front[j] == front[k]:
            j += 1
        c.path(pts[k:j + 1], dash="solid" if front[k] else "dashed", **kw)
        k = j


@figure("f4-13-exr-can", size=(WIDE, 2.3), panels=2, ratios=(1.0, 2.1), share=False, alt=ALT)
def can(a, b):
    ps = np.linspace(0, 2 * math.pi, 241)
    side = np.concatenate([rim(np.linspace(math.pi, 2 * math.pi, 121), 0), rim(np.linspace(0, math.pi, 121), HC)])
    a.path(side, color=None, fill=tint("ink", 0.92))
    a.path(rim(ps, HC), color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.85))
    front = np.linspace(math.pi, 2 * math.pi, 121)
    a.path(rim(front, 0), color="ink", width=style.CTRL)
    a.path(rim(np.linspace(0, math.pi, 121), 0), color="ink", width=style.CONSTR, dash="dashed")
    a.path([(-RC, 0), (-RC, HC)], color="ink", width=style.CTRL)
    a.path([(RC, 0), (RC, HC)], color="ink", width=style.CTRL)
    s = np.linspace(0, 1, 201)
    psi = PA + math.pi * s
    helix = rim(psi, HC * s)
    visible(a, helix, np.sin(psi) <= 0, color="accent", width=style.CURVE)
    A, B = rim(PA, 0)[0], rim(PA + math.pi, HC)[0]
    a.path([A, rim(PA, HC)[0], B], color="ink", width=style.VECTOR)
    back = rim(PA + math.pi, 0)[0]
    psi2 = np.linspace(PA, PA - math.pi, 121)
    visible(a, rim(psi2, 0), np.sin(psi2) <= 1e-9, color="ink", width=style.VECTOR)
    a.path([back, B], color="ink", width=style.VECTOR, dash="dashed")
    a.point(A, "A", pos="below", r=2.2)
    a.point(B, "B", pos="above", r=2.2)
    a.caption = "three paths"

    w = 2 * math.pi * RC
    b.path([(0, 0), (w, 0), (w, HC), (0, HC)], color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.92))
    b.path([(w / 2, 0), (w / 2, HC)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([(0, 0), (w / 2, HC)], color="accent", width=style.CURVE)
    b.point((0, 0), "A", pos="left", r=2.2)
    b.point((w, 0), "A", pos="below", r=2.2)
    b.point((w / 2, HC), "B", pos="above", r=2.2)
    ph.dimension(b, (0, 0), (w / 2, 0), "\\pi r", offset=-1.6)
    ph.dimension(b, (w, 0), (w, HC), "h", offset=-1.2)
    b.caption = "the side laid flat"
