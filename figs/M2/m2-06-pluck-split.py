"""M2, Chapter 6, fig:weq-pluck-split. A plucked string let go from rest splits into two half-size copies.

d'Alembert's solution of _m2_06.pluck: the triangle of height h and half-width w becomes the sum of two triangles of
height h/2 that move apart at v (dashed, grey). Rows at vt = 0, w/2, w and 2w (ex:weq-pluck: v = 10 m/s and w = 0.5 m
give t = 0, 0.025 s, 0.05 s and 0.1 s). At vt = w/2 the string is a trapezoid with a flat top at h/2; from vt = w on
the two halves are apart.
"""

import numpy as np

from _m2_06 import pluck, tri

from phb.figlib import FULL, figure, style

ALT = ("Four rows for four times, growing downward. Top: a string pulled into a triangle of height h and half-width "
       "w. Second row: the string has a flat top at half the height, and two dashed triangles of half height, one "
       "moved left and one moved right, add up to it. Third row: the two half-height triangles just touch at the "
       "middle. Bottom: the two triangles are apart and move away from each other, with the string flat between "
       "them.")

H, B, ROW = 0.7, 1.0, 0.95
TIMES = ((0, "vt = 0"), (0.5, "vt = w/2"), (1.0, "vt = w"), (2.0, "vt = 2w"))

assert abs(float(pluck(0.0, 0.5, H, B)) - H / 2) < 1e-12        # the flat top at vt = w/2
assert abs(float(pluck(0.2, 0.5, H, B)) - H / 2) < 1e-12


@figure("m2-06-pluck-split", size=(FULL, 3.0), alt=ALT)
def pluck_split(c):
    xs = np.linspace(-3.2, 3.2, 641)
    for i, (vt, name) in enumerate(TIMES):
        y0 = -i * ROW
        c.segment((-3.2, y0), (3.2, y0), color="muted", width=style.CONSTR)
        if vt > 0:
            for s in (-1, 1):
                c.path([(x, y0 + float(tri(x - s * vt, H / 2, B))) for x in xs], color="muted", width=style.CTRL,
                       dash="dashed")
        c.path([(x, y0 + float(pluck(x, vt, H, B))) for x in xs], color="ink", width=1.5)
        c.label((-3.3, y0 + 0.2), name, pos="left")
        if vt >= 1.0:
            for s in (-1, 1):
                c.arrow((s * vt, y0 + H / 2 + 0.1), (s * (vt + 0.6), y0 + H / 2 + 0.1), color="ink")
    c.segment((0, 0), (0, H), color="muted", width=style.CONSTR, dash="dotted")
    c.label((0, H), "h", pos="above")
    c.arrow((0, -0.12), (B, -0.12), color="muted", both=True)
    c.label((B / 2, -0.12), "w", pos="below", gap=1.5)
    c.label((0.55, -ROW + H / 2), "h/2", pos="above right", gap=1.5)
