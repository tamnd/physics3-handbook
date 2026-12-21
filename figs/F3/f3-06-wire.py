"""F3, Chapter 6, fig:dvc-wire. The magnetic field of a wire of radius a with a current out of the page.

B = mu0 I r/(2 pi a^2) inside and mu0 I/(2 pi r) outside, along the circles, counterclockwise for a current out of
the page. The curl is mu0 J = mu0 I/(pi a^2) inside and zero outside (asserted by central differences at r = 0.5 a
and 2 a, units mu0 I/(2 pi a) = 1 and a = 1, where mu0 J = 2). (a) The field lines are circles, at 0.71 a inside and at
1.43 a, 1.89 a and 2.36 a outside (a is 1.4 units of the drawing); the current out of the page is the small
circle with a dot, with arrows; a paddle wheel inside the wire turns counterclockwise, one outside does
not turn. (b) The size against r. (c) The curl against r.
"""

import math

import numpy as np
from _f3_06 import curl2, paddle, turn

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph


def size(r):
    return r if r < 1 else 1.0 / r


def field(x, y):
    r = math.hypot(x, y)
    return size(r) / r * np.array([-y, x])


assert abs(curl2(field, 0.3, 0.4) - 2.0) < 1e-6 and abs(curl2(field, 1.2, 1.6)) < 1e-6

ALT = ("(a) A wire seen end on as a shaded disc of radius a, with the sign of a current coming out of the page, a "
       "small circle with a dot. Field lines are circles round its centre, one inside the wire and three outside, "
       "with arrows going counterclockwise. A small paddle wheel at the centre of the wire has a curved arrow of "
       "turning counterclockwise; a wheel outside has none. (b) A graph of the size B of the field against the "
       "distance r, from 0 to 4 a: a straight line up to its largest value at a, then a curve falling as one over r."
       " (c) A graph of the curl against r: a flat line at mu zero J from zero to a, and zero beyond a.")


@figure("f3-06-wire", size=(FULL, 1.8), panels=3, ratios=(1.0, 1.1, 1.1), share=False, alt=ALT)
def wire(a, b, c):
    a.view(-3.4, 3.4, -3.4, 3.4)
    A = 1.4                                    # the radius of the wire in the drawing
    a.circle((0, 0), A, color="ink", width=style.VECTOR, fill=tint("accent", 0.85))
    a.circle((-0.62, 0.62), 0.16, color="ink", width=style.AXIS, fill="white")
    a.point((-0.62, 0.62), r=1.1)
    for r in (1.0, 2.0, 2.65, 3.3):
        a.circle((0, 0), r, color="ink", width=style.CTRL)
        for t0 in (90.0, 270.0) if r > A else (225.0,):
            t = np.radians(np.linspace(t0 - 4, t0 + 4, 6))
            a.path(np.stack([r * np.cos(t), r * np.sin(t)], 1), color="ink", width=style.VECTOR, arrow="->")
    paddle(a, (0.0, 0.0), 0.36, angle=20.0)
    turn(a, (0.0, 0.0), 0.62, 1, a0=-60, span=120)
    paddle(a, (2.33 * math.cos(math.radians(-40)), 2.33 * math.sin(math.radians(-40))), 0.3, angle=20.0)
    a.caption = "the field"

    f = ph.Frame(b, (0, 4), (0, 1.15), box=(0, 0, 2.0, 1.3))
    f.axes("r", "B", "", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 1], xticklabels=["0", "a", "2a", "3a", "4a"],
           yticklabels=["0", "\\mu_0 I/(2\\pi a)"], grid=False)
    b.segment(f(1, 0), f(1, 1.15), color="muted", width=style.CTRL, dash="dotted")
    f.curve(size, 0, 4, n=400)
    b.caption = "the size"

    h = ph.Frame(c, (0, 4), (0, 2.3), box=(0, 0, 2.0, 1.3))
    h.axes("r", "(\\nabla\\times\\mathbf{B})_z", "", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 2],
           xticklabels=["0", "a", "2a", "3a", "4a"], yticklabels=["0", "\\mu_0 J"], grid=False)
    c.segment(h(1, 0), h(1, 2.3), color="muted", width=style.CTRL, dash="dotted")
    c.path([h(0, 2), h(1, 2)], color="accent", width=style.CURVE)
    c.path([h(1, 0), h(4, 0)], color="accent", width=style.CURVE)
    c.point(h(1, 2), r=1.6, color="accent")
    c.point(h(1, 0), r=1.6, color="accent", hollow=True)
    c.caption = "the curl"
