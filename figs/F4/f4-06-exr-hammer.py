"""F4, Chapter 6, fig:pde-exr-hammer. A string struck by a flat hammer, and the window of d'Alembert's integral.

(a) A string at rest along x, with the start velocity u1 = v0 on |x| < a (upward arrows, accent) and 0 elsewhere.
(b) The plane of x and t, in units with c = 1 and a = 0.6: a point (x, t) = (0.9, 1.0) and the two lines back from it
to x - ct = -0.1 and x + ct = 1.9 on the axis t = 0 (dashed); the hammer's stretch -a < x < a on that axis (accent,
thick). By d'Alembert, u(x, t) is (1/2c) times the integral of u1 over the window, so only the overlap
-0.1 < s < 0.6 (asserted) counts.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, PX, PT = 0.6, 0.9, 1.0
LO, HI = PX - PT, PX + PT
OV = (max(LO, -A), min(HI, A))
assert abs(OV[0] + 0.1) < 1e-12 and abs(OV[1] - 0.6) < 1e-12

ALT = ("(a) A straight string along a horizontal axis. A row of upward arrows labelled v0 on a short stretch in the "
       "middle, from minus a to a, shows the start velocity. Elsewhere the string is still. (b) Position across and "
       "time upwards. Two dashed lines run down from a point labelled (x, t) to the axis. They reach x minus ct on the "
       "left and x plus ct on the right. A thick stretch of the axis from minus a to a marks the hammer, and part of "
       "it lies between the two feet.")


@figure("f4-06-exr-hammer", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def hammer(a, b):
    a.view(-2.0, 2.0, -0.45, 1.1)
    a.path([(-1.9, 0.0), (1.9, 0.0)], color="ink", width=style.CURVE)
    for x in np.linspace(-A, A, 5):
        a.arrow((x, 0.0), (x, 0.65), color="accent", width=style.VECTOR)
    a.label((A, 0.65), "v_0", pos="right", size="small", gap=3)
    a.label((-A, 0.0), "-a", pos="below", size="small", gap=4)
    a.label((A, 0.0), "a", pos="below", size="small", gap=4)
    a.caption = "the blow of the hammer"

    f = ph.Frame(b, (-2.0, 2.2), (0, 1.3), box=(0, 0, 2.3, 1.2))
    b.path([f(-2.0, 0), f(2.3, 0)], color="ink", width=style.AXIS, arrow="->")
    b.path([f(-2.0, 0), f(-2.0, 1.4)], color="ink", width=style.AXIS, arrow="->")
    b.label(f(2.3, 0), "x", pos="right", size="small", gap=2)
    b.label(f(-2.0, 1.4), "t", pos="right", size="small", gap=3)
    b.path([f(-A, 0), f(A, 0)], color="accent", width=3 * style.CURVE)
    for e in (LO, HI):
        b.path([f(PX, PT), f(e, 0)], color="ink", width=style.CTRL, dash="dashed")
    f.point(PX, PT, r=2.0)
    b.label(f(PX, PT), "(x, t)", pos="above", size="small", gap=3)
    b.label(f(LO, 0), "x - ct", pos="below", size="small", gap=3)
    b.label(f(HI, 0), "x + ct", pos="below", size="small", gap=3)
    b.label(f(-A, 0), "-a", pos="above left", size="small", gap=3)
    b.label(f(A, 0), "a", pos="above right", size="small", gap=3)
    b.caption = "the window of the integral"
