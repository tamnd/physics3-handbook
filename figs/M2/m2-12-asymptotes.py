"""M2, Chapter 12, fig:itf-asymptotes. The two quiet lines on the side of S1 for the speakers of the first worked
example (d = 1.00 m, lambda = 0.5044 m), in metres, seen from above. Each is the branch of a hyperbola with the foci
S1 and S2, r2 - r1 = Delta, for Delta = lambda/2 and 3 lambda/2 (accent), and each has an asymptote through the
centre O at sin(theta) = Delta/d: 14.6 and 49.2 degrees (dashed grey). On the line x = 3.00 m of the second worked
example the exact quiet points (dots, from eq:itf-hyperbola) are at y = 0.792 m and 3.492 m, and the far-away rule
gives x tan(theta) = 0.782 m and 3.471 m (rings): 1 cm and 2 cm apart, less than the size of the dots."""

import math

import numpy as np

from phb.figlib import TEXT_WIDTH, figure, style
from phb.figlib import physics as ph

from _m2_12d import D_EX, LAM_EX, clip, hyperbola

ALT = ("A view from above, with axes x and y in metres. Two sources S1 and S2 sit one metre apart on the axis y, "
       "with the centre O between them. Two red curves start near S1 and bend out to the right: the quiet lines "
       "for a path difference of half a wavelength and of three halves. Each curve comes close to a dashed grey "
       "straight line through O, at 14.6 and 49.2 degrees from the axis x. A vertical line at x equal to 3 metres "
       "crosses each curve at a dot, with a ring for the far-away rule almost on top of it.")

X0, X1, Y0, Y1 = -0.2, 3.3, -0.65, 3.75
XL = 3.0


@figure("m2-12-asymptotes", size=(0.66 * TEXT_WIDTH, 3.55), alt=ALT)
def asymptotes(c):
    c.view(X0 - 0.6, X1 + 0.9, Y0 - 0.2, Y1 + 0.4)
    c.path([(X0, 0), (X1, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, Y0), (0, Y1)], color="ink", width=style.AXIS, arrow="->")
    c.label((X1, 0), "x\\;(\\mathrm{m})", pos="right", gap=4)
    c.label((0, Y1), "y\\;(\\mathrm{m})", pos="right", gap=4)
    for t in (1, 2, 3):
        c.tick((t, 0), (0, 1))
        c.label((t, 0), str(t), pos="below", size="footnotesize", tick=True, gap=2.6)
        c.tick((0, t), (1, 0))
        c.label((0, t), str(t), pos="left", size="footnotesize", tick=True, gap=2.6)
    box = (0, X1, Y0, Y1)
    c.path([(XL, 0), (XL, Y1)], color="ink", width=style.CTRL)
    c.label((XL, Y1), "x = 3\\ \\mathrm{m}", pos="above", gap=3)
    marks = []
    for m, lab, at in ((0, "\\Delta = \\lambda/2", 2.4), (1, "\\Delta = 3\\lambda/2", 1.6)):
        D = (m + 0.5) * LAM_EX
        th = math.asin(D / D_EX)
        a, b2 = D / 2, (D_EX / 2) ** 2 - (D / 2) ** 2
        R = min((Y1 - 0.05) / math.sin(th), (X1 - 0.05) / math.cos(th))
        c.path([(0, 0), (R * math.cos(th), R * math.sin(th))], color="muted", width=style.CTRL, dash="dashed")
        for pts in clip(hyperbola(D, D_EX, 0, X1), box):
            c.path(pts, color="accent", width=style.CURVE)
        y_ex = a * math.sqrt(1 + XL * XL / b2)
        y_far = XL * math.tan(th)
        marks.append((y_ex, y_far))
        c.point((XL, y_far), hollow=True, r=3.4)
        c.point((XL, y_ex), color="accent", r=2.0)
        ya = a * math.sqrt(1 + at * at / b2)
        c.label((at, ya), lab, pos="above left" if m == 0 else "left", color="accent", gap=3)
        c.angle((0, 0), (1, 0), (math.cos(th), math.sin(th)), r=28 + 29 * m)
        c.label((0, 0), f"{math.degrees(th):.1f}^\\circ", pos=math.degrees(th) / 2, gap=34 + 30 * m)
    assert abs(marks[0][0] - 0.792) < 5e-4 and abs(marks[0][1] - 0.782) < 5e-4
    assert abs(marks[1][0] - 3.492) < 5e-4 and abs(marks[1][1] - 3.471) < 5e-4
    c.point((0, D_EX / 2), "S_1", pos="left", r=2.4)
    c.point((0, -D_EX / 2), "S_2", pos="left", r=2.4)
    c.label((0, 0), "O", pos="below left", gap=3)
