"""M1, Chapter 12, fig:same-period. A circle and a long thin ellipse with the same a have the same period.

Units with a = 1 and GM = 1, so the period of both orbits is T = 2 pi. (a) A circle (e = 0) and an ellipse with
e = 0.8 around the same focus F, with a dot at each twelfth of the period on each, from Kepler's equation; both start at
the right at t = 0 and come back there at t = T. The two orbits cross at the ends of the minor axis of the ellipse,
where r = a. (b) The area swept from the focus against the time, in units of pi a^2: the law of areas makes each a
straight line of slope h/2. The ellipse has the smaller area pi a b and the smaller h, both by the factor
sqrt(1 - e^2) = 0.6, so it ends at the same time T = 2 pi a b / h. The program checks h = sqrt(GM p), that the swept
area at each dot is the fraction of the period times pi a b, and that 2 pi a b / h is the same for both orbits.
"""

import math

import numpy as np
from _m1_12 import ellipse, position

from phb.figlib import FULL, figure, style

A, E = 1.0, 0.8
B = A * math.sqrt(1 - E * E)
GM = 1.0


def h(e):
    return math.sqrt(GM * A * (1 - e * e))     # h = sqrt(GM p)


def period(e):
    return 2 * math.pi * A * A * math.sqrt(1 - e * e) / h(e)


def area(poly):
    x, y = np.asarray(poly).T
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


assert abs(B - 0.6) < 1e-12 and abs(h(E) / h(0) - 0.6) < 1e-12
assert abs(period(0) - period(E)) < 1e-12 and abs(period(E) - 2 * math.pi * math.sqrt(A ** 3 / GM)) < 1e-12
for k in (1, 3, 5, 6, 9):
    sw = [[0.0, 0.0]] + [list(position(A, E, f)) for f in np.linspace(0, k / 12, 400)]
    assert abs(area(sw) / (k / 12 * math.pi * A * B) - 1) < 1e-4
DOTS_E = np.array([position(A, E, k / 12) for k in range(12)])
DOTS_C = np.array([(math.cos(2 * math.pi * k / 12), math.sin(2 * math.pi * k / 12)) for k in range(12)])
assert np.allclose(np.linalg.norm(DOTS_C, axis=1), A)

ALT = ("Two panels. Left: a circle and a long thin ellipse around the same focus F, with the same semi-major axis a. "
       "Twelve dots on each mark equal steps of time; on the ellipse they are far apart near F and crowded at the far "
       "end. Right: the area swept from F against the time; two straight lines from zero, the one of the circle "
       "steeper and reaching pi a squared, the one of the ellipse reaching pi a b, both at the same time T.")


@figure("m1-12-same-period", size=(FULL, 2.3), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def same_period(pa, pb):
    pa.view(-1.95, 1.3, -1.2, 1.2)
    pa.circle((0, 0), A, color="ink", width=style.VECTOR)
    pa.path(ellipse(A, E), color="accent", width=style.CURVE)
    pa.segment((-1.9, 0), (1.15, 0), color="muted", width=style.CONSTR)
    for p in DOTS_C:
        pa.point(p, r=1.7)
    for p in DOTS_E:
        pa.point(p, r=1.7, color="accent")
    pa.point((0, 0), r=2.6)
    pa.label((0, 0), "F", pos="below right", size="footnotesize")
    pa.label((0.72, 0.72), "e = 0", pos="above right", size="footnotesize")
    pa.label((-1.55, 0.42), "e = 0.8", pos="above left", size="footnotesize", color="accent")
    pa.caption = "the same $a$"

    pb.view(-0.3, 1.35, -0.28, 1.3)
    pb.axes(0, 1, 0, 1, xlabel="t", ylabel=r"\text{area}", xticks=(0.5, 1), yticks=(0.6, 1),
            xticklabels=["T/2", "T"], yticklabels=[r"\pi a b", r"\pi a^2"], over=0.15)
    pb.segment((0, 0), (1, 1), color="ink", width=style.VECTOR)
    pb.segment((0, 0), (1, B), color="accent", width=style.CURVE)
    pb.segment((1, 0), (1, 1), color="muted", width=style.CTRL, dash="dashed")
    pb.segment((0, 1), (1, 1), color="muted", width=style.CTRL, dash="dashed")
    pb.segment((0, B), (1, B), color="muted", width=style.CTRL, dash="dashed")
    pb.point((1, 1), r=1.8)
    pb.point((1, B), r=1.8, color="accent")
    pb.label((0.45, 0.45), "e = 0", pos="above left", size="footnotesize")
    pb.label((0.55, 0.55 * B), "e = 0.8", pos="below right", size="footnotesize", color="accent")
    pb.caption = "the area swept"
