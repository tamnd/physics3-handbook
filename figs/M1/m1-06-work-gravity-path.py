"""M1, Chapter 6, fig:work-gravity-path. Two paths from A to B in a vertical plane. On each short piece dr the weight
does the work -m g dy; the sum is -m g (y_B - y_A) on both paths. Static state of the moving figure work-gravity-path.
"""

import math

from _m1_06 import force

from phb.figlib import FULL, figure, style

A, B = (0.0, 3.0), (6.0, 0.5)


def wavy(s):
    x = A[0] + (B[0] - A[0]) * s
    y = A[1] + (B[1] - A[1]) * s + 1.3 * math.sin(2 * math.pi * s) * math.sin(math.pi * s)
    return (x, y)


ALT = ("Two paths from a high point A to a lower point B. One is straight. The other rises, falls below the straight "
       "path and climbs back to B. On the second path a short piece d r is drawn with its parts d x and d y, and the "
       "weight m g points down. A brace on the right shows the drop of height from A to B.")


@figure("m1-06-work-gravity-path", size=(FULL, 2.3), alt=ALT)
def paths(c):
    c.segment(A, B, color="ink", width=style.CURVE)
    pts = [wavy(i / 300) for i in range(301)]
    c.curve(pts)
    c.point(A, "A", pos="left")
    c.point(B, "B", pos="right")
    p, q = wavy(0.40), wavy(0.47)
    c.arrow(p, q, color="ink", width=style.VECTOR)
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), r"\mathrm{d}\mathbf{r}", pos="left", gap=4)
    c.segment(p, (q[0], p[1]), color="muted", width=style.CTRL, dash="dashed")
    c.segment((q[0], p[1]), q, color="muted", width=style.CTRL, dash="dashed")
    c.label(((p[0] + q[0]) / 2, p[1]), r"\mathrm{d}x", pos="above", size="footnotesize")
    c.label((q[0], (p[1] + q[1]) / 2), r"\mathrm{d}y", pos="right", size="footnotesize")
    force(c, wavy(0.9), (0, -0.75), r"\mathbf{F}_g", pos="left")
    c.helper((B[0] + 0.9, A[1]), (A[0] + 0.2, A[1]))
    c.helper((B[0] + 0.9, B[1]), (B[0] + 0.2, B[1]))
    c.brace((B[0] + 0.9, A[1]), (B[0] + 0.9, B[1]), r"y_A - y_B")
    c.label(wavy(0.26), r"\text{path 2}", pos="above", size="footnotesize")
    c.label(((A[0] + B[0]) * 0.55, A[1] + (B[1] - A[1]) * 0.55), r"\text{path 1}", pos="above right",
            size="footnotesize")
