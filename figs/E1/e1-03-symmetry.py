"""E1, Chapter 3, fig:gau-symmetry. Two symmetry arguments, drawn. (a) A sphere of charge and a point P. Suppose the
field at P had a part across the radius. Turn the sphere by 180 degrees about the line OP: the charge is the same, but
the turned field points the other way. So the field at P lies along OP. (b) A long straight line of charge and a
point P. Suppose the field at P had a part along the line. Reflect the picture in the plane through P across the line:
the charge is the same, but the part along the line changes sign. So the field at P points straight away from the
line. The candidate fields are dashed and grey, the true field is in the accent."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

ALT = ("(a) A charged sphere and a point P above it. A grey dashed arrow at P leans to the right, and a second one, "
       "the same arrow after a half turn about the line from the centre to P, leans to the left. The true field, in "
       "colour, points straight up along the radius. (b) A long vertical line of charge and a point P beside it. A "
       "grey dashed arrow leans up and its mirror image in the horizontal plane through P leans down. The true field "
       "points straight away from the line.")


@figure("e1-03-symmetry", size=(FULL, 2.5), panels=2, alt=ALT)
def symmetry(a, b):
    a.circle((0, 0), 1.0, color="accent", width=style.VECTOR, fill=tint("accent", 0.8))
    a.point((0, 0), color="ink", r=1.4)
    a.label((0, 0), "O", pos="below left")
    p = np.array([0.0, 1.9])
    a.path([(0, 0), (0, 3.1)], color="muted", width=style.CTRL, dash="dash dot")
    t = math.radians(30)
    for s in (1, -1):
        a.arrow(p, p + 0.9 * np.array([s * math.sin(t), math.cos(t)]), color="muted", width=style.VECTOR,
                dash="dashed")
    a.label(p + 0.9 * np.array([math.sin(t), math.cos(t)]), r"\mathbf{E}?", pos="right", color="mutedtext")
    a.label(p + 0.9 * np.array([-math.sin(t), math.cos(t)]), r"\mathbf{E}'?", pos="left", color="mutedtext")
    th = np.linspace(-0.35 * math.pi, 1.25 * math.pi, 60)
    ell = np.stack([0.32 * np.cos(th), 2.95 + 0.09 * np.sin(th)], axis=1)
    a.path(ell, color="ink", width=style.CTRL, arrow="->")
    a.text((0.4, 3.05), "half turn", pos="right", color="mutedtext")
    a.arrow(p, p + np.array([0.0, 0.75]), color="accent", width=style.CURVE)
    a.point(p, label="P", pos="left", color="ink")
    a.caption = "a sphere of charge"

    b.path([(0, -1.4), (0, 1.9)], color="accent", width=2.4)
    for y in (-1.25, -0.65, -0.05, 0.55, 1.15, 1.75):
        b.label((0, y), "+", pos="left", color="accent", gap=3)
    p = np.array([1.5, 0.25])
    b.path([(-0.5, p[1]), (3.3, p[1])], color="muted", width=style.CTRL, dash="dash dot")
    b.text((3.3, p[1]), "mirror", pos="below left", color="mutedtext")
    t = math.radians(35)
    for s in (1, -1):
        b.arrow(p, p + 0.95 * np.array([math.cos(t), s * math.sin(t)]), color="muted", width=style.VECTOR,
                dash="dashed")
    b.label(p + 0.95 * np.array([math.cos(t), math.sin(t)]), r"\mathbf{E}?", pos="above right", color="mutedtext")
    b.label(p + 0.95 * np.array([math.cos(t), -math.sin(t)]), r"\mathbf{E}'?", pos="below right",
            color="mutedtext")
    b.arrow(p, p + np.array([0.9, 0.0]), color="accent", width=style.CURVE)
    b.point(p, label="P", pos="above left", color="ink")
    b.caption = "a long line of charge"
