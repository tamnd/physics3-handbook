"""E1, Chapter 13, fig:emw-charge-push. The push of a wave on a charge that its electric field drives.

The wave moves to the right, along z. In the drawing z is to the right and x is up, so y = z cross x points out of
the page. (a) E along +x, so the charge q > 0 moves with v along +x, and B_y > 0 points out of the page. (b) Half a
period later all three have turned round. In both, q v x B points along +z, the direction of the wave.
"""

import numpy as np

from phb.figlib import FULL, figure, style

from _e1_13 import mark

Z, X, Y = np.array([0, 0, 1.0]), np.array([1.0, 0, 0]), np.array([0, 1.0, 0])
assert np.allclose(np.cross(Z, X), Y)                     # out of the page is +y
for s in (1, -1):
    assert np.allclose(np.cross(s * X, s * Y), Z)           # q v x B along +z in (a) and in (b)

ALT = ("Two panels. In each, a wavy line runs to the right, labelled wave, with an arrow pointing right. A dot "
       "labelled q sits in the middle. In the first panel, an arrow E points up from the charge, a shorter arrow v "
       "points up beside it, a dot in a circle shows B out of the page, and an arrow q v cross B points to the right. "
       "In the second panel E and v point down and B, a cross in a circle, points into the page, and the arrow q v "
       "cross B still points to the right.")


def panel(c, s):
    c.view(-1.9, 2.3, -1.35, 1.35)
    zs = np.linspace(-1.8, 1.8, 200)
    c.curve(np.stack([zs, 0.55 * s * np.cos(2 * np.pi * zs / 3.6)], axis=1), color="muted", width=style.CONSTR)
    c.arrow((1.5, -1.15), (2.15, -1.15), color="ink", width=style.CTRL)
    c.text((1.5, -1.15), "wave", pos="left", size="small")
    c.point((0, 0), "q", pos="below left" if s > 0 else "above left", r=2.4)
    c.arrow((0, 0), (0, 1.1 * s), color="ink", width=style.VECTOR, label="\\mathbf{E}", pos="left")
    c.arrow((0.18, 0), (0.18, 0.6 * s), color="ink", width=style.CTRL, label="\\mathbf{v}", pos="right")
    mark(c, (-0.9, 0.75 * s), s, r=0.13)
    c.label((-0.9, 0.75 * s), "\\mathbf{B}", pos="left", color="accent", gap=6)
    c.arrow((0, 0), (1.3, 0), color="ink", width=style.CURVE, label="q\\mathbf{v}\\times\\mathbf{B}",
            pos="above" if s > 0 else "below")


@figure("e1-13-charge-push", size=(FULL, 1.9), panels=2, alt=ALT)
def charge_push(a, b):
    panel(a, 1)
    a.caption = "at one moment"
    panel(b, -1)
    b.caption = "half a period later"
