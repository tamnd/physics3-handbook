"""F3, Chapter 7, fig:lsi-gravity-paths. Gravity on a straight path and on a stepped path, seen from the side.

Both paths go from A at the foot to B, a height Delta h higher and a distance 2.4 Delta h further on. (a) The straight
ramp: the weight m g points down and makes the same angle with each element, so each element gives -m g dh. (b) A
path of six steps, each a level piece and a rise of Delta h/3 or a level piece: on the level pieces the weight is at a
right angle to the path and does no work; on each rise it does -m g times the rise. The rises add to Delta h on both
paths (asserted), so W = -m g Delta h on both.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DH, RUN = 1.0, 2.4
A, B = np.array([0.0, 0.0]), np.array([RUN, DH])
STEPS = [A]
for k in range(3):
    STEPS.append(STEPS[-1] + (RUN / 3, 0.0))
    STEPS.append(STEPS[-1] + (0.0, DH / 3))
STEPS = np.array(STEPS)
assert np.allclose(STEPS[-1], B) and abs(sum(max(q[1] - p[1], 0) for p, q in zip(STEPS[:-1], STEPS[1:])) - DH) < 1e-12

ALT = ("Two side views of a path from a point A at the lower left to a point B higher up at the right. (a) A straight "
       "ramp from A to B, with short arrows of the weight m g pointing straight down from points on the ramp. A "
       "brace at the right marks the height Delta h. (b) A path of three level pieces and three rises, like stairs, "
       "from A to B. The weight arrows point down on each piece; the level pieces are marked zero work and the rises "
       "add up to Delta h.")


@figure("f3-07-gravity-paths", size=(FULL, 1.9), panels=2, alt=ALT)
def gravity_paths(a, b):
    for c, pts, cap in ((a, np.array([A, B]), "a straight ramp"), (b, STEPS, "a stepped path")):
        c.view(-0.3, RUN + 0.6, -0.55, DH + 0.3)
        c.path([(-0.2, 0), (RUN + 0.3, 0)], color="muted", width=style.CONSTR)
        c.path(pts, color="accent", width=style.CURVE)
        c.point(A, "A", pos="below left")
        c.point(B, "B", pos="above left")
        c.brace((RUN + 0.15, DH), (RUN + 0.15, 0.0), r"\Delta h")
        c.caption = cap
    for t in (0.25, 0.6):
        p = A + t * (B - A)
        ph.force(a, p, (0, -0.45), color="ink", width=style.VECTOR)
    a.label(A + 0.6 * (B - A) + (0, -0.45), r"m\mathbf{g}", pos="right", gap=2)
    for k in range(3):
        p = (STEPS[2 * k] + STEPS[2 * k + 1]) / 2
        ph.force(b, p, (0, -0.4), color="ink", width=style.VECTOR)
        b.label(p, r"0", pos="above", size="footnotesize", gap=3)
    b.label((RUN / 6, -0.3), r"m\mathbf{g}", pos="right", gap=3)
