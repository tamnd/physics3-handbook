"""F2, Chapter 9, fig:lsq-projection. The least-squares fit as an orthogonal projection (sec:lsq-least-squares).

A sketch, not to scale, in inches. A grey parallelogram is the plane of the model, seen at a slant, spanned by the
arrows 1 and x from its corner O. The arrow y of the data runs from O to a point T above the plane. The foot F of the
perpendicular from T is a dot in the plane, labelled A 1 + B x; the dashed arrow d = y - A 1 - B x runs from F up to
the tip of y, and a small square marks its right angle with the plane. No numbers. The asserts check the layout: the
foot lies inside the parallelogram and d is upright, at a right angle to the edge of the plane through 1.
"""

import numpy as np

from phb.figlib import figure, style, tint

O = np.array([0.0, 0.0])
E1 = np.array([2.4, 0.0])                            # the front edge of the plane, along 1
EX = np.array([1.2, 0.75])                            # the side edge, along x, at a slant
FOOT = O + 0.32 * E1 + 0.45 * EX
TIP = FOOT + np.array([0.0, 1.55])
assert np.dot(TIP - FOOT, E1) == 0 and 0 < 0.32 < 1 and 0 < 0.45 < 1

ALT = ("A sketch, not to scale. A grey parallelogram, the plane of the model, is seen at a slant. From its lower left "
       "corner two arrows run along its edges: 1 along the front edge to the right, and x along the slanted side "
       "edge. A long arrow y runs from the same corner up and to the right, to a point above the plane. A dot in the "
       "plane below that point is labelled A 1 + B x. A dashed arrow d runs straight up from the dot to the tip of y, "
       "and a small square at the dot marks the right angle between d and the plane.")


@figure("f2-09-projection", size=(3.7, 2.4), alt=ALT)
def projection(c):
    c.polygon([O, O + E1, O + E1 + EX, O + EX], color="muted", width=style.CTRL, fill=tint("muted", 0.75))
    c.arrow(O, O + 0.42 * E1, color="ink", width=style.VECTOR)
    c.label(O + 0.42 * E1, r"\mathbf{1}", pos="below", gap=3)
    c.arrow(O, O + 0.6 * EX, color="ink", width=style.VECTOR)
    c.label(O + 0.6 * EX, r"\mathbf{x}", pos="above left", gap=3)
    c.arrow(O, TIP, color="accent", width=style.VECTOR)
    c.label(O + 0.6 * (TIP - O), r"\mathbf{y}", pos="above left", gap=3, color="accent")
    c.arrow(FOOT, TIP, color="ink", width=style.VECTOR, dash="dashed")
    c.label(FOOT + 0.75 * (TIP - FOOT), r"\mathbf{d}", pos="right", gap=4)
    c.right_angle(FOOT, TIP, FOOT + E1, s=6.0)
    c.point(FOOT, color="ink", r=1.8)
    c.label(FOOT, r"A\mathbf{1} + B\mathbf{x}", pos="below", gap=5)
