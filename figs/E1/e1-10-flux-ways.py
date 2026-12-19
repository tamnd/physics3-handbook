"""E1, Chapter 10, fig:far-flux-ways. Three ways to change the flux Phi_B = B A cos(theta) through a loop; not to
scale.

(a) B changes: a fixed square loop seen from above in a field out of the page (dots); the small graph below shows the
field growing with the time, as when the current in a nearby coil grows. (b) A changes: a U-shaped wire with a bar
that slides to the right at the speed v in a field into the page (crosses); the tinted area grows. (c) theta changes:
a loop seen edge-on (a thin ellipse) turns at the angular speed omega about an axis out of the page, in a uniform
horizontal field; theta, between the normal n and B, changes.
"""

import math

import numpy as np
from _e1_10 import b_grid

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = 1.2                        # (a) the side of the loop
XB, YT, XR = 1.1, 1.2, 2.1     # (b) the place of the bar, the upper rail, the right end of the rails
THETA = 45.0                   # (c) the angle between n and B
RL = 0.7                       # (c) the radius of the loop
assert 0 < XB < XR and 0 < THETA < 90

ALT = ("Three panels. (a) A square loop seen from above in a field out of the page, with a small graph of B rising "
       "against t. (b) A U-shaped wire with a bar that slides to the right with velocity v, in a field into the "
       "page; the tinted area inside grows. (c) A loop seen edge-on turns with angular speed omega in a horizontal "
       "field B, so the angle theta between its normal n and B changes.")


@figure("e1-10-flux-ways", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def flux_ways(a, b, c):
    # (a) the field grows
    b_grid(a, -0.2, S + 0.2, -0.2, S + 0.2, 0.4, sign=+1)
    a.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=style.CURVE)
    a.label((S + 0.2, S + 0.2), r"\mathbf{B}", pos="right", color="accent", gap=6)
    f = ph.Frame(a, (0, 1), (0, 1), box=(0.05, -1.5, S - 0.05, -0.75))
    f.axes("t", "B", xticks=(), yticks=())
    f.curve(lambda t: 0.15 + 0.7 * t, 0, 1, color="accent")
    a.caption = "B changes"

    # (b) the area grows
    b.region([(0, 0), (XB, 0), (XB, YT), (0, YT)], color="muted", k=0.85)

    def skip(x, y):
        return abs(x - XB) < 0.2 or (abs(y - 0.5 * YT) < 0.2 and x > XB)

    b_grid(b, -0.2, XR + 0.2, -0.2, YT + 0.2, 0.4, sign=-1, skip=skip)
    ph.wire(b, [(XR, YT), (0, YT), (0, 0), (XR, 0)])
    b.segment((XB, -0.12), (XB, YT + 0.12), color="ink", width=2.4)
    b.arrow((XB + 0.08, 0.5 * YT), (XB + 0.7, 0.5 * YT), color="ink", label=r"\mathbf{v}", pos="above")
    b.label((XR + 0.2, YT + 0.2), r"\mathbf{B}", pos="right", color="accent", gap=6)
    b.caption = "A changes"

    # (c) the angle changes
    th = math.radians(THETA)
    n = np.array([math.cos(th), math.sin(th)])
    e = np.array([-n[1], n[0]])                       # along the loop, seen edge-on
    t = np.linspace(0, 2 * math.pi, 121)
    c.path([RL * math.cos(s) * e + 0.09 * math.sin(s) * n for s in t], color="ink", width=style.CURVE)
    for y in (-0.8, 0.0, 0.8):
        c.arrow((-1.1, y), (1.15, y), color="accent", width=style.VECTOR,
                label=r"\mathbf{B}" if y > 0 else None, pos="right")
    c.arrow((0, 0), 0.62 * n, color="ink", label=r"\hat{\mathbf{n}}", pos="above right")
    c.angle((0, 0), (1, 0), n, label=r"\theta", r=20)
    c.point((0, 0), color="ink", r=1.6)
    c.arc((0, 0), 0.85, 140, 178, color="ink", width=style.VECTOR, arrow="->")
    c.label((0.85 * math.cos(math.radians(160)), 0.85 * math.sin(math.radians(160))), r"\omega", pos="left")
    c.caption = "the angle changes"
