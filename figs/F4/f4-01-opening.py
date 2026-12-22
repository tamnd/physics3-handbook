"""F4, Chapter 1, fig:anf-opening. Two plane fields that come from one kind of function.

(a) The flow of an ideal fluid into a right-angled corner between a floor (y = 0) and a wall (x = 0): the streamlines
are the curves 2xy = const, the imaginary part of the complex potential z^2, for the values 0.12 to 2.88 in equal
steps; the velocity (2x, -2y) comes down along the wall and leaves along the floor (arrows), and it is zero at the
corner (dot). (b) The field at the edge of a thin charged plate along the negative x axis: with w = sqrt(z) on the
principal branch, the equipotentials are Re w = 0.4, 0.8 and 1.2 (dashed) and the field lines Im w = 0, +-0.3, +-0.6,
+-0.9 and +-1.2 (with arrows away from the plate). Both families are parabolas with their focus at the edge; the
field lines meet the plate at x = -(Im w)^2, closer together near the edge (asserted).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LEVELS = [0.12 + 0.48 * j for j in range(7)]
EQUI = [0.4, 0.8, 1.2]
LINES = [0.0, 0.3, 0.6, 0.9, 1.2]
FEET = [-(d * d) for d in LINES[1:]]
assert np.allclose(np.diff(FEET), [-0.27, -0.45, -0.63])     # the feet of the lines crowd toward the edge

ALT = ("(a) A right-angled corner between a floor along the bottom and a wall on the left. Curved streamlines come "
       "down beside the wall, turn and leave along the floor, each one a hyperbola; arrows show the direction of the "
       "flow, and a dot marks the corner, where the fluid is at rest. (b) A thin plate lies along the left half of "
       "the horizontal axis and ends at the origin. Dashed parabolas wrap round the edge of the plate: the "
       "equipotentials. Solid parabolas with arrows leave both faces of the plate and bend to the right: the field "
       "lines. They start closer together near the edge.")


@figure("f4-01-opening", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def opening(a, b):
    a.view(-0.45, 2.3, -0.45, 2.45)
    ph.ground(a, 0.0, 2.2, 0.0)
    ph.wall(a, 0.0, 0.0, 2.2, side="left")
    for k, lev in enumerate(LEVELS):
        x = np.geomspace(lev / 2 / 2.2, 2.2, 300)
        pts = np.stack([x, lev / 2 / x], axis=1)
        col = "accent" if k == 2 else "ink"
        a.path(pts, color=col, width=style.CURVE if k == 2 else style.VECTOR)
        xm = np.sqrt(lev / 2)
        a.arrow((xm - 0.03, lev / 2 / (xm - 0.03)), (xm + 0.03, lev / 2 / (xm + 0.03)), color=col,
                width=style.VECTOR)
    a.point((0.0, 0.0), r=2.0)
    a.text((1.9, -0.17), "floor", pos="below")
    a.text((-0.17, 2.2), "wall", pos="above")
    a.caption = "a flow into a corner"

    b.view(-2.3, 1.9, -1.75, 1.75)
    b.segment((-2.3, 0.0), (0.0, 0.0), color="accent", width=2.2)
    t = np.linspace(-3.0, 3.0, 400)
    for cc in EQUI:
        w = cc + 1j * t
        z = w * w
        b.path(np.stack([z.real, z.imag], 1), color="muted", width=style.CTRL, dash="dashed")
    for d in LINES:
        for s in ((1, -1) if d else (1,)):
            w = np.linspace(0.0, 2.0, 300) + 1j * s * d
            z = w * w
            pts = np.stack([z.real, z.imag], 1)
            b.path(pts, color="ink", width=style.VECTOR)
            w0 = 0.55 + 1j * s * d
            z0, z1 = w0 * w0, (w0 + 0.06) * (w0 + 0.06)
            b.arrow((z0.real, z0.imag), (z1.real, z1.imag), color="ink", width=style.VECTOR)
    b.point((0.0, 0.0), r=2.0, color="accent")
    b.text((-1.95, 0.0), "plate", pos="above")
    b.caption = "a field at the edge of a plate"
