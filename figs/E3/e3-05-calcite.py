"""E3, Chapter 5, fig:pol-calcite. A plate of calcite over a dot.
(a) A side view in the principal plane, to scale for the angles: the plate of thickness 3.5 units lies on the page,
the dot under it. The optic axis (dashed) is at 45 degrees to the normal of the plate. Light from the dot that
leaves along the normal has its wave vector at theta = 45 degrees to the axis. The ordinary ray o goes straight up;
the extraordinary ray e walks off by rho = 6.23 degrees (RHO of _e3_05, labelled 6.2 in the caption) away from the
optic axis, since the ray is farther from the axis than k (eq:pol-walk-off), and leaves the top face along the
normal again, shifted by 3.5 tan(rho) = 0.38 units. E of the o ray is out of the page (circled dots), E of the e ray
in the page at a right angle to the ray (short lines).
(b) Two top views through a polarizer sheet (sheet of _e3_05) with the principal plane dashed (horizontal): the o
image at the place of the dot, the e image shifted along the principal plane to the side of (a). With the axis of
the polarizer at a right angle to the principal plane only the o image shows; with the axis in the principal plane
only the e image shows. The missing image is a faint empty circle.
"""

import math

import numpy as np

from _e3_04 import leader
from _e3_05 import RHO, W, out_of_page, sheet, unit
from phb.figlib import figure, style

D, X0, X1 = 3.5, -1.5, 1.9
SHIFT = D * math.tan(math.radians(RHO))
assert round(SHIFT, 2) == 0.38 and round(RHO, 1) == 6.2
E_DIR = unit(90.0 + RHO)                     # the e ray, turned away from the axis, which leans to the right
AXIS = unit(45.0)
assert np.dot(E_DIR, AXIS) < np.dot((0, 1), AXIS)       # the e ray is farther from the axis than the normal
TOP = 4.7
RB, SB = 1.0, 0.36                          # the radius of a sheet in (b) and the shift of the e image there

ALT = ("Two panels. (a) A side view of a thick plate of calcite lying on a page, with a dot on the page under it. A "
       "dashed line in the plate leans 45 degrees to the right: the optic axis. From the dot the ordinary ray o goes "
       "straight up through the plate. The extraordinary ray e leans a little to the left, by the angle rho, inside "
       "the plate and leaves the top straight up again, a little to the left of o. Small circles with dots on the o "
       "ray show its field out of the page; short lines across the e ray show its field in the page. (b) Two round "
       "polarizer sheets seen from above, each with a dashed horizontal line, the principal plane. On the first the "
       "axis lines are vertical and only the o image shows, with a faint empty circle where the e image would be. On "
       "the second the axis lines are horizontal and only the e image shows, with a faint empty circle at the place "
       "of the o image.")


def _cross(c, p, d, h=0.14):
    n = np.array([-d[1], d[0]])
    c.segment(p - h * n, p + h * n, color="accent", width=style.VECTOR)


@figure("e3-05-calcite", size=(W(1.0), 2.5), panels=2, ratios=(1.05, 1.0), share=False, alt=ALT)
def calcite(a, b):
    # (a) the plate, the page, the dot
    a.segment((X0 - 0.4, 0), (X1 + 0.4, 0), color="ink", width=style.AXIS)
    a.polygon([(X0, 0), (X1, 0), (X1, D), (X0, D)], color="ink", width=style.VECTOR, fill="muted!12")
    a.segment((0.45, 0.45), (X1, X1), color="muted", width=style.CTRL, dash="dashed")
    a.text((X1, X1), "optic axis", pos="right", gap=3.0)
    # the rays
    top_e = E_DIR * (D / E_DIR[1])
    assert abs(top_e[0] + SHIFT) < 1e-12
    a.segment((0, 0), (0, D), color="ink", width=style.VECTOR)
    a.arrow((0, D), (0, TOP), color="ink", width=style.VECTOR)
    a.segment((0, 0), top_e, color="accent", width=style.VECTOR)
    a.arrow(top_e, (top_e[0], TOP), color="accent", width=style.VECTOR)
    a.label((0, TOP), "o", pos="above right", gap=1.5)
    a.label((top_e[0], TOP), "e", pos="above left", color="accent", gap=1.5)
    a.point((0, 0), r=2.6, color="ink")
    # the fields: out of the page on o, in the page on e
    for y in (1.0, 2.2, 4.0):
        out_of_page(a, (0, y))
    for y in (2.75, 3.3):
        _cross(a, E_DIR * (y / E_DIR[1]), E_DIR)
    _cross(a, np.array([top_e[0], 4.3]), np.array([0.0, 1.0]))
    # rho at the dot
    a.arc((0, 0), 1.6, 90.0, 90.0 + RHO, color="ink", width=style.CTRL)
    a.label(1.6 * unit(90.0 + RHO), r"\rho", pos="left", gap=3.0)
    a.caption = "side view"

    # (b) two top views
    for k, (axis_deg, seen) in enumerate(((90.0, "o"), (0.0, "e"))):
        c0 = np.array([2.7 * k, 0.0])
        sheet(b, c0, RB, axis_deg)
        b.segment(c0 + (-0.56 * RB, 0), c0 + (0.56 * RB, 0), color="muted", width=style.CTRL, dash="dashed")
        po, pe = c0 + (0.16 * RB, 0), c0 + (0.16 * RB - SB * RB, 0)
        for name, p in (("o", po), ("e", pe)):
            if name == seen:
                b.point(p, r=3.2, color="ink")
            else:
                b.point(p, r=3.2, color="muted!45", hollow=True)
            b.label(p, name, pos="above", gap=4.5, color="ink" if name == seen else "muted")
    leader(b, (-0.56 * RB, 0), (-0.85 * RB, -1.42 * RB), "principal plane", pos="below")
    b.caption = "from above, through a polarizer"
