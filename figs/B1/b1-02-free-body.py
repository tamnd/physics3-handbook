"""B1, Chapter 2, fig:jmp-free-body. The forces on a jumper during the push. (a) The person, crouched, with the
ground reaction force F_N up at the feet and the weight mg down at the centre of mass. (b) The free-body diagram of
the body as one point at the centre of mass: F_N = 2.0 mg, the value of the example of Section 1, so the net
force is mg up. The forces have the colours of their kinds (normal and weight); the person is drawn, not to
scale."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

RATIO = 2.0                    # F_N / (m g) in the push of the example
W = 0.55                       # the length of the weight arrow in the drawing
NET = (RATIO - 1) * W
assert abs(NET - W) < 1e-12


def person(c, x, y, h=1.6):
    """A stick person in the crouch of the push, facing left, drawn, not to scale. Gives back the centre of mass."""
    s = lambda p: np.array((x + h * p[0], y + h * p[1]))  # noqa: E731
    c.path([s((-0.13, 0)), s((0.10, 0)), s((0.03, 0.02)), s((-0.21, 0.36)), s((0.05, 0.60)), s((-0.11, 0.98))],
           color="ink", width=1.1)
    c.path([s((-0.10, 0.95)), s((-0.22, 0.80)), s((-0.30, 0.70))], color="ink", width=1.1)
    c.circle(s((-0.16, 1.08)), 0.07 * h, color="ink", width=1.0, fill="white")
    return s((-0.04, 0.58))


ALT = ("Two drawings. On the left, a crouched stick figure, facing left, stands on the floor. "
       "An arrow labelled F N points up from the heel, twice as long as the arrow m g that points down from "
       "the centre of mass, marked near the hip. "
       "On the right, the same forces act on one point: F N up, twice as long as m g down, and a dashed arrow for "
       "the net force points up with the length of m g.")


@figure("b1-02-free-body", size=(3.1, 2.1), alt=ALT)
def free_body(c):
    ph.ground(c, -0.8, 0.7, 0.0)
    cm = person(c, 0.0, 0.0)
    ph.cm_mark(c, cm, r=0.07)
    ph.force(c, (0.16, 0.0), (0, RATIO * W), r"F_\mathrm{N}", kind="normal", pos="right")
    ph.force(c, cm, (0, -W), "m g", kind="weight", pos="left")
    c.label((-0.05, -0.25), "(a)", pos="below", math=False)
    p = np.array((2.6, 0.9))
    ph.particle(c, p)
    ph.force(c, p, (0, RATIO * W), r"F_\mathrm{N}", kind="normal", pos="right")
    ph.force(c, p, (0, -W), "m g", kind="weight", pos="right")
    c.arrow(p + (-0.25, 0), p + (-0.25, NET), color="muted", width=0.8, dash="dashed",
            label=r"F_\mathrm{net}", pos="left")
    c.label((2.6, -0.25), "(b)", pos="below", math=False)
